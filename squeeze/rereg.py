"""Second registration of the word rectangles on the photos (method of edges/fit/ink.py), started from both the old map and a fresh search."""
from lib import *
from scipy import optimize as op
from multiprocessing import Pool
BL=voy.boxlines()
def go(a):
    p,m=a
    try:
        im=Image.open(photo(p)[0]).convert("RGB"); W=im.size[0]; im=im.resize((1400,round(im.size[1]*1400/W)),Image.LANCZOS) if W!=1400 else im; D=darkness(np.asarray(im).astype(np.float32)[:,:,1]); K=(D>.16).astype(float)
        b=np.array([[r[1],r[2],r[1]+r[3],r[2]+r[4]] for l in BL[p] for r in l],float); hh,ww=K.shape; S=np.pad(K,((1,0),(1,0))).cumsum(0).cumsum(1)
        k4=ni.uniform_filter(K,5)[::4,::4]; k4=k4-k4.mean(); hs,ws=k4.shape; FH,FW=hs*2,ws*2; FK=np.fft.rfft2(k4,(FH,FW)); C=[]
        for s in np.arange(1.55,2.25,.02):
            T=np.zeros((FH,FW))
            for u0,v0,u1,v1 in b*s/4:
                c=(v0+v1)/2; T[max(0,int(c-1.6)+20):int(c+1.6)+21,int(u0)+20:int(u1)+20]=1
            T-=T.sum()/(hs*ws)*(np.arange(FH)[:,None]<hs)*(np.arange(FW)[None]<ws); c=np.fft.irfft2(FK*np.conj(np.fft.rfft2(T)),(FH,FW))/np.sqrt((T**2).sum()); j=np.unravel_index(c.argmax(),c.shape); dy,dx=[(q-n if q>n//2 else q) for q,n in zip(j,(FH,FW))]; C.append((c.max(),s,(dx+20)*4,(dy+20)*4))
        C.sort(reverse=True)
        def val(t):
            sx,ox,sy,oy=t; X0=np.clip(b[:,0]*sx+ox,0,ww-1);X1=np.clip(b[:,2]*sx+ox,0,ww-1);Y=(b[:,1]+b[:,3])/2*sy+oy
            g=lambda a,c:S[np.clip(a,0,hh).astype(int),np.clip(c,0,ww).astype(int)]; box=lambda y0,y1,u,v:g(y1,v)-g(y0,v)-g(y1,u)+g(y0,u)
            return -(box(Y-7,Y+7,X0,X1).sum()-2*box(Y-7,Y+7,X1,X1+3*sx).sum()-.5*box(Y-18,Y-11,X0,X1).sum()-.5*box(Y+11,Y+18,X0,X1).sum())/len(b)
        o=np.array([m["sx"],m["x0"],m["sy"],m["y0"]]); best=[]
        for t in[o]+[np.array([c[1],c[2],c[1],c[3]],float) for c in C[:3]]:
            r=op.minimize(val,t,method="Nelder-Mead",options=dict(initial_simplex=t+np.array([[0,0,0,0],[.02,-6,0,0],[0,6,0,0],[0,0,.02,-8],[0,0,0,6]]),maxiter=600)); best.append((r.fun,r.x))
        best.sort(key=lambda a:a[0]); f,x=best[0]; mv=np.abs(np.array([(b[:,0]*x[0]+x[1])-(b[:,0]*o[0]+o[1]),(b[:,1]*x[2]+x[3])-(b[:,1]*o[2]+o[3])])).max(1); return p,dict(sx=x[0],x0=x[1],sy=x[2],y0=x[3],score=-f),-val(o),mv.tolist()
    except Exception as e: return p,None,repr(e),None
if __name__=="__main__":
    O={}
    with Pool(3) as q:
        for p,m,o,mv in q.imap(go,[(p,m) for p,m in pages().items() if p in BL]):
            if m: O[p]=m; print(p,"score old %.0f new %.0f moved"%(o,m["score"]),np.round(mv),end="; ",flush=True)
            else: print(p,o)
    json.dump(O,open("squeeze/registration.json","w"))
