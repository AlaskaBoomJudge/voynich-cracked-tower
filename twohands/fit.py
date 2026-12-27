"""Fit word boxes to every plant page from ink yes/no only. Whole-page search by template matching: boxes plus, gaps and a margin of one line minus, so a fit one line off loses. Then a small bend, then a snap per word. -> twohands/maps.json"""
import sys,json,csv,gzip; sys.path[:0]=["human/pen"]
from angle import *; from scipy.optimize import minimize; from scipy.fft import rfft2,irfft2
BX=json.loads(gzip.decompress(open("interruptions/boxes.json.gz","rb").read())); OLD=json.load(open("across/attack_ink/fit.json"))
SH=[s for s in json.load(open("oneline/sheets.json")) if s["g"] in("A-plants","B-plants")]; PG=[p for s in SH for p in s["pages"] if p in BX and os.path.exists(D1+p+".jpg")]
def ink(p):
    a=load(D1+p+".jpg"); d,pt,k=dark(a); return textmask(d,pt,k).astype(np.float32)
def core(B): return np.c_[B[:,0]+1,B[:,1]+np.maximum(B[:,3]-19,0),B[:,2]-2,np.minimum(B[:,3],19)]   # lower part of each box = small letters
def template(B,s,r,m=26,g=3):
    x0,y0=B[:,0].min()-m,B[:,1].min()-m; W=int((B[:,0]+B[:,2]-x0+m).max()*s/g)+1; H=int((B[:,1]+B[:,3]-y0+m).max()*s*r/g)+1; t=np.zeros((H,W),np.float32)
    for x,y,w,h in B: t[int((y-y0)*s*r/g):int((y+h-y0)*s*r/g)+1,int((x-x0)*s/g):int((x+w-x0)*s/g)+1]=1
    return t-nd.uniform_filter(np.pad(t,30),(33,61))[30:-30,30:-30],x0,y0          # zero where boxes and gaps balance
def one(p,look=26):
    m=ink(p); B=np.array([b[1:] for b in BX[p]],float); C=core(B); g=3; H,W=m.shape[0]//g,m.shape[1]//g; q=nd.gaussian_filter(m[:H*g,:W*g].reshape(H,g,W,g).mean((1,3)),1); q=np.minimum(q/max(np.percentile(q[q>.02],70),1e-3),1); f=rfft2(q,(H*2,W*2)); c=[]
    for s in np.arange(1.5,2.06,.02):
        for r in (.985,1,1.015,1.03):
            t,x0,y0=template(C,s,r); z=irfft2(f*np.conj(rfft2(t,(H*2,W*2))),(H*2,W*2))[:H,:W]/np.sqrt((t*t).sum())
            for _ in range(2): i=np.unravel_index(z.argmax(),z.shape); c.append((float(z[i]),(i[1]*g-x0*s,s,0,i[0]*g-y0*s*r,0,s*r))); z[max(0,i[0]-5):i[0]+6,max(0,i[1]-8):i[1]+9]=-9
    c=sorted(c,reverse=True); S=nd.gaussian_filter(m,2.5); u,v=np.meshgrid(np.linspace(.05,.95,7),np.linspace(.1,.9,4)); X=(C[:,0,None]+C[:,2,None]*u.ravel()).ravel(); Y=(C[:,1,None]+C[:,3,None]*v.ravel()).ravel(); GX=np.r_[B[:,0]-3,B[:,0]+B[:,2]+3]; GY=np.r_[(C[:,1]+C[:,3]/2),(C[:,1]+C[:,3]/2)]
    hi=np.r_[X[:0],(C[:,0,None]+C[:,2,None]*u[0]).ravel()]; lo=np.repeat(C[:,1]+C[:,3],7)+4
    F=lambda t,x,y: nd.map_coordinates(S,[t[3]+t[4]*x+t[5]*y,t[0]+t[1]*x+t[2]*y],order=1).mean(); sc=lambda t:F(t,X,Y)-.4*F(t,GX,GY)-.35*F(t,hi,lo); w=np.array([10,.02,.02,8,.02,.02]); best=(-9,None); seen=[]
    old=np.array(OLD[p]) if p in OLD else None
    for t in [np.array(z[1]) for z in c[:40]]+([old] if old is not None else []):
        pos=np.array([t[0]+t[1]*300,t[3]+t[5]*300])
        if any(np.hypot(*(pos-e)).max()<9 for e in seen) or len(seen)>=9: continue
        seen.append(pos); r=minimize(lambda z:-sc(z*w+t),np.zeros(6),method="Nelder-Mead",options=dict(initial_simplex=np.vstack([np.zeros(6),np.eye(6)]),maxiter=900,xatol=.01,fatol=1e-6)); best=max(best,(-r.fun,tuple(r.x*w+t)),key=lambda c:c[0])
    t=np.array(best[1]); mv=lambda a: float(np.median(np.hypot(a[0]+a[1]*B[:,0]+a[2]*B[:,1]-t[0]-t[1]*B[:,0]-t[2]*B[:,1],a[3]+a[4]*B[:,0]+a[5]*B[:,1]-t[3]-t[4]*B[:,0]-t[5]*B[:,1])))
    # snap: each word may move up to 9 px, held by its neighbors
    G=np.arange(-9,10); N=len(B); cx,cy=B[:,0]+B[:,2]/2,B[:,1]+B[:,3]/2; Z=np.zeros((N,19,19)); d=np.stack(np.meshgrid(G,G,indexing="ij"))
    for i in range(N):
        a=lambda x,y:(t[3]+t[4]*x+t[5]*y+d[0].ravel()[:,None],t[0]+t[1]*x+t[2]*y+d[1].ravel()[:,None]); k=slice(i*28,i*28+28); f=lambda x,y: nd.map_coordinates(S,a(x,y),order=1).mean(1); Z[i]=(f(X[k],Y[k])-.4*f(GX[[i,i+N]],GY[[i,i+N]])-.35*f(hi[i*7:i*7+7],lo[i*7:i*7+7])).reshape(19,19)*np.sqrt(B[i,2]/40)
    D=np.zeros((N,2)); near=np.exp(-((cx[:,None]-cx)**2/70**2+(cy[:,None]-cy)**2/28**2)/2)
    for i in range(N): z=np.tensordot(near[i],Z,1)/near[i].sum()-.0009*(d**2).sum(0)/4; j=np.unravel_index(z.argmax(),z.shape); D[i]=G[j[1]],G[j[0]]
    return p,dict(map=[float(v) for v in t],snap=D.tolist(),score=round(best[0],4),old=round(sc(old),4) if old is not None else None,moved=round(mv(old),1) if old is not None else None,tries=len(seen))
def place(p,i,M):
    """box i of page p in photo pixels: x0,y0,x1,y1"""
    t=M[p]["map"]; dx,dy=M[p]["snap"][i]; _,x,y,w,h=BX[p][i]; u,v=x+w/2,y+h/2; X,Y=t[0]+t[1]*u+t[2]*v+dx,t[3]+t[4]*u+t[5]*v+dy; return X-t[1]*w/2,Y-t[5]*h/2,X+t[1]*w/2,Y+t[5]*h/2
if __name__=="__main__":
    with ProcessPoolExecutor(6) as ex: M=dict(ex.map(one,PG))
    json.dump(M,open("twohands/maps.json","w"),default=float); L=sorted((v["moved"] or 0,p,v["old"],v["score"]) for p,v in M.items()); print(len(M),"pages; moved more than 12 px from across/attack_ink/fit.json:",[x for x in L if x[0]>12]); print("lowest scores",sorted((v["score"],p) for p,v in M.items())[:14]); print("snap size, median by page, largest",sorted(((round(float(np.median(np.hypot(*np.array(v["snap"]).T))),1),p) for p,v in M.items()),reverse=True)[:12])
