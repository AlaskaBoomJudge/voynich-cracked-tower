"""Two rulers of pen hold that share nothing with angle.py beyond the photo and the word boxes.
CHORD: a flat pen cuts every stroke at the same length along its own edge. So: cut the ink in 36 directions, look at how unequal the cut lengths are; most equal = pen edge.
EDGES: from each ink edge walk straight across to the facing edge (width of the stroke), only for level, upright, / and \\ strokes; the four widths give the angle.
Ink = darker than half of the nearest stroke's peak, photo enlarged 3 times."""
import sys,os,math,json,csv,gzip,re,time; import numpy as np; from PIL import Image; from scipy import ndimage as nd; from concurrent.futures import ProcessPoolExecutor
D="data/raw/beinecke_half/"; O="human/attack_sheet_ruler/cache/"; UP=3; TH=np.arange(0,180,5.); NL=40; LE=np.geomspace(1.,24.,NL+1)  # cut lengths in photo px
def grey(a): return a@np.array([.299,.587,.114],np.float32)
def darkness(g):
    bg=nd.zoom(nd.median_filter(nd.percentile_filter(g[::8,::8],80,5),3),(g.shape[0]/len(g[::8]),g.shape[1]/len(g[0,::8])),order=1); bg=bg[:g.shape[0],:g.shape[1]]
    return 1-g/np.maximum(nd.gaussian_filter(bg,10),1)
def cut(d,paint,box):
    """box = word number of each pixel or -1 -> enlarged darkness, ink mask, word map"""
    pk=nd.maximum_filter(d,9); pk=nd.gaussian_filter(np.maximum(pk,.0),2); D3=nd.zoom(d,UP,order=3); P3=nd.zoom(pk,UP,order=1); B3=np.kron(box,np.ones((UP,UP),np.int32)); Q=nd.zoom(paint.astype(np.float32),UP,order=1)>.5
    m=(D3>.5*P3)&(P3>.18)&(B3>=0)&~Q; L,n=nd.label(m); sz=np.bincount(L.ravel()); m&=(sz>=12*UP*UP)[L]; return D3,m,B3,P3
def chords(m,B,nw,cap=120000):
    """walk both ways from a sample of ink points until the ink ends; each cut counted by 1/length, so that every cut (not every point) weighs the same"""
    H=np.zeros((nw,len(TH),NL),np.float32); y,x=np.nonzero(m); k=np.random.default_rng(0).permutation(len(x))[:cap]; y,x=y[k],x[k]; wd=B[y,x]; F=m.ravel(); w=m.shape[1]; h=m.shape[0]
    for j,t in enumerate(TH):
        c,s=math.cos(math.radians(t)),-math.sin(math.radians(t)); L=np.ones(len(x))
        for sg in (1,-1):
            i=np.arange(len(x))
            for r in range(1,int(24*UP)):
                X=np.rint(x[i]+sg*r*c).astype(np.int64); Y=np.rint(y[i]+sg*r*s).astype(np.int64); ok=(X>=0)&(X<w)&(Y>=0)&(Y<h); g=np.zeros(len(i),bool); g[ok]=F[Y[ok]*w+X[ok]]; i=i[g]
                if not len(i): break
                L[i]+=1
        l=np.digitize(L/UP,LE)-1; g=(l>=0)&(l<NL); H[:,j]=np.bincount(wd[g]*NL+l[g],weights=1/L[g],minlength=nw*NL).reshape(nw,NL)
    return H
def edges(D3,m,B,nw,P3,cap=60000):
    """-> per edge point: stroke direction, width between the two half-dark crossings (photo px), word"""
    G=nd.gaussian_filter(D3,1.2); gx,gy=nd.sobel(G,1),nd.sobel(G,0); y,x=np.nonzero(m&~nd.binary_erosion(m)); k=np.random.default_rng(0).permutation(len(x))[:cap]; y,x=y[k].astype(float),x[k].astype(float); yi,xi=y.astype(int),x.astype(int); n=np.hypot(gx[yi,xi],gy[yi,xi])+1e-9; nx,ny=gx[yi,xi]/n,gy[yi,xi]/n
    E=(D3-.5*P3).astype(np.float32); S=np.arange(-3,27.01,.5); V=np.stack([nd.map_coordinates(E,[y+ny*s,x+nx*s],order=1,mode="nearest") for s in S]); z=len(S[S<0]); W=np.full(len(x),np.nan)
    up=(V[:-1]<=0)&(V[1:]>0); up[z+2:]=False; i0=np.where(up.any(0),len(up)-1-up[::-1].argmax(0),-1); j=np.arange(len(x)); f=lambda i:S[i]+.5*(-V[i,j])/(V[i+1,j]-V[i,j]); dn=(V[:-1]>0)&(V[1:]<=0)&(np.arange(len(S)-1)[:,None]>i0); i1=np.where(dn.any(0),dn.argmax(0),-1); ok=(i0>=0)&(i1>=0)
    s1=f(np.maximum(i1,0)); X=np.clip(np.rint(x+nx*s1).astype(int),0,m.shape[1]-1); Y=np.clip(np.rint(y+ny*s1).astype(int),0,m.shape[0]-1); opp=(gx[Y,X]*nx+gy[Y,X]*ny)/(np.hypot(gx[Y,X],gy[Y,X])+1e-9)<-.94; W=s1-f(np.maximum(i0,0)); k=ok&opp&(W>0)
    th=(np.degrees(np.arctan2(-ny[k],nx[k]))+90)%180; return th.astype(np.float32),(W[k]/UP).astype(np.float32),B[yi[k],xi[k]]
def tilt(m):
    y,x=np.nonzero(m[::UP,::UP]); best=(-1,0.); x=x-x.mean()
    for t in np.arange(-5,5.01,.1): q=np.bincount(np.maximum(y+x*math.tan(math.radians(t))+60,0).astype(int)).astype(float); best=max(best,(np.square(np.diff(nd.gaussian_filter1d(q,2))).sum(),t))
    return best[1]
def measure(a,box,nw):
    d=darkness(grey(a)); paint=nd.binary_dilation(((a[...,1]>a[...,0]*.98)|(a[...,2]>a[...,0]*.95))&(d>.12),iterations=2); D3,m,B,P3=cut(d,paint,box); H=chords(m,B,nw); th,W,wd=edges(D3,m,B,nw,P3); return dict(H=H,eth=th,ew=W,ewd=wd,tilt=tilt(m),dk=float(np.median(D3[m])),n=int(m.sum()))
# ---- from counts to angles
LC=np.log((LE[1:]+LE[:-1])/2)
def chord_angle(H,w=None,mode="sd",out=False):
    """H words x directions x lengths"""
    h=(H if w is None else H*np.asarray(w)[:,None,None]).sum(0); h=h/np.maximum(h.sum(1,keepdims=True),1); mu=h@LC
    if mode=="sd": v=np.sqrt(h@LC**2-mu**2)
    else: c=np.cumsum(h,1); f=lambda q:np.array([np.interp(q,c[j],np.log(LE[1:])) for j in range(len(TH))]); v=f(.8)-f(.2)
    z=(v*np.exp(2j*np.radians(TH))).mean(); a=(math.degrees(np.angle(-z))/2)%180; r=2*abs(z)/v.mean(); return (a,r,v) if out else (a,r)
def edge_angle(th,W,tilt=0.,w=None,cen=(0,45,90,135),half=20):
    """level, /, upright, \\ strokes: middle width of each, squared (blur and pen thickness only add a constant) -> angle"""
    t=(th-tilt)%180; q=[]
    for c in cen:
        g=np.abs((t-c+90)%180-90)<=half
        if g.sum()<30: return None
        q.append(np.median(W[g])**2)
    z=sum(v*np.exp(2j*math.radians(c)) for v,c in zip(q,cen)); return (math.degrees(np.angle(-z))/2)%180,abs(z)/sum(q)*2,[math.sqrt(x) for x in q]
def one(p):
    a=np.asarray(Image.open(D+p+".jpg").convert("RGB"),np.float32); q=MP[p]; box=np.full(a.shape[:2],-1,np.int32)
    for i,(w,bx,by,bw,bh) in enumerate(BX[p]): x0=q["x0"]+bx*q["sx"]; y0=q["y0"]+by*q["sy"]; box[max(0,int(y0-3)):int(y0+bh*q["sy"]+4),max(0,int(x0-3)):int(x0+bw*q["sx"]+4)]=i
    r=measure(a,box,len(BX[p])); np.savez_compressed(O+p,**r); return p,r["n"]
BX=json.loads(gzip.decompress(open("interruptions/boxes.json.gz","rb").read())); MP={r["page"]:{k:float(v) for k,v in r.items() if k!="page"} for r in csv.DictReader(open("crossings/maps.csv"))}
if __name__=="__main__":
    P=[p for p in MP if p in BX and os.path.exists(D+p+".jpg")]; t=time.time()
    with ProcessPoolExecutor(3) as e:
        for i,r in enumerate(e.map(one,P)): i%20==0 and print(i,*r,round(time.time()-t),flush=True)
    print("done",len(P),round(time.time()-t))
