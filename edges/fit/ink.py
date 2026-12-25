"""Right line ends read off the scans (ink), to check the rectangles on scribe 3's star pages. No next-word figure."""
import json,os,sys,numpy as np
from PIL import Image
from scipy import ndimage as ni, optimize as op
from voy import *; import score
o,inf=build("ZL","3","S"); med=inf["med"]; OUT={}
def ink(p):
    a=np.asarray(Image.open(os.path.join(R,"data/raw/beinecke_half/%s.jpg"%p)).convert("RGB")).astype(float)[:,:,1]
    bg=ni.uniform_filter(ni.percentile_filter(a[::4,::4],70,15),5); bg=np.kron(bg,np.ones((4,4)))[:a.shape[0],:a.shape[1]]
    return (a[:bg.shape[0],:bg.shape[1]]<bg-32).astype(float)
pp=[];pb=[]
for x in o:
    p=x["page"]; K=ink(p); S=np.pad(K,((1,0),(1,0))).cumsum(0).cumsum(1); hh,ww=K.shape
    b=np.array([[r[1],r[2],r[1]+r[3],r[2]+r[4]] for d in x["lines"] if d["ok"] for r in d["boxes"]],float)
    k4=ni.uniform_filter(K,5)[::4,::4]; k4=k4-k4.mean(); hs,ws=k4.shape; FH,FW=hs*2,ws*2; FK=np.fft.rfft2(k4,(FH,FW)); best=(-9,)
    for s in np.arange(1.7,2.6,.02):
        T=np.zeros((FH,FW))
        for u0,v0,u1,v1 in b*s/4:
            m=(v0+v1)/2; T[int(m-1.6)+20:int(m+1.6)+21,int(u0)+20:int(u1)+20]=1
        T-=T.sum()/(hs*ws)*(np.arange(FH)[:,None]<hs)*(np.arange(FW)[None]<ws); c=np.fft.irfft2(FK*np.conj(np.fft.rfft2(T)),(FH,FW))/np.sqrt((T**2).sum()); j=np.unravel_index(c.argmax(),c.shape)
        if c.max()>best[0]:
            dy,dx=[(q-n if q>n//2 else q) for q,n in zip(j,(FH,FW))]; best=(c.max(),s,(dx+20)*4,(dy+20)*4)
    t=np.array([best[1],best[2],best[1],best[3]],float)
    def val(t):
        sx,ox,sy,oy=t; X0=np.clip(b[:,0]*sx+ox,0,ww-1);X1=np.clip(b[:,2]*sx+ox,0,ww-1);Y=(b[:,1]+b[:,3])/2*sy+oy
        g=lambda a,c:S[np.clip(a,0,hh).astype(int),np.clip(c,0,ww).astype(int)]
        box=lambda y0,y1,u,v:g(y1,v)-g(y0,v)-g(y1,u)+g(y0,u)
        return -(box(Y-7,Y+7,X0,X1).sum()-2*box(Y-7,Y+7,X1,X1+3*sx).sum()-.5*box(Y-18,Y-11,X0,X1).sum()-.5*box(Y+11,Y+18,X0,X1).sum())/len(b)
    r=op.minimize(val,t,method="Nelder-Mead",options=dict(initial_simplex=t+np.array([[0,0,0,0],[.02,-6,0,0],[0,6,0,0],[0,0,.02,-8],[0,0,0,6]]),maxiter=600)); t=r.x
    for d in x["lines"]:
        d["Rink"]=np.nan
        if not d["ok"]: continue
        l=d["boxes"][-1]; yc=(l[2]+l[4]/2)*t[2]+t[3]; x1=(l[1]+l[3])*t[0]+t[1]; x0=l[1]*t[0]+t[1]
        # small local height shift: densest 16-pixel band
        ys=[int(yc)+k for k in range(-8,9,2)]; band=max(ys,key=lambda y:K[max(0,y-8):y+8,int(max(0,x0)):int(x1)].sum()); seg=K[max(0,band-9):band+9,:].sum(0)
        on=np.where(seg>=2)[0]; on=on[(on>x1-22*2.1)&(on<x1+14*2.1)]
        # walk right from the middle of the word, stop at a clear space of 9 pixels
        if not len(on): continue
        e=on[0]
        for c in on:
            if c-e>9 and c>x1-6: break
            e=c
        d["Rink"]=(e-t[1])/t[0]
    e=np.array([d["Rink"]-d["R"] for d in x["lines"]]); print(p,"fit",np.round(t,3),"score %.1f"%-r.fun,"ink minus rectangle: median %.1f sd %.1f"%(np.nanmedian(e),np.nanstd(e)),flush=True)
    A=dict((i,P) for i,P,N in score.slack(x,med)); y=dict(x,lines=[dict(d,R=d["Rink"],ok=d["ok"] and d["Rink"]==d["Rink"]) for d in x["lines"]]); Bk=dict((i,P) for i,P,N in score.slack(y,med))
    for i in A:
        if i in Bk: pb.append(A[i]); pp.append(Bk[i])
    OUT[p]={d["locus"]:d["Rink"] for d in x["lines"]}
pb=np.array(pb)*med;pp=np.array(pp)*med
from scipy.stats import spearmanr
print("space left, rectangles against ink: n",len(pb),"r %.2f rank r %.2f"%(np.corrcoef(pb,pp)[0,1],spearmanr(pb,pp)[0]),"sd rectangles %.1f ink %.1f difference %.1f"%(pb.std(),pp.std(),(pb-pp).std()))
json.dump(OUT,open("ink_ends.json","w"))
