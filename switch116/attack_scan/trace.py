"""trace every text line on the 24 star pages; saves trace.npz, overlays"""
import sys; sys.path[:0]=["switch116"]
from run import Z
import numpy as np, scipy.ndimage as nd, pickle
from scipy.signal import find_peaks
from PIL import Image, ImageDraw
P=Z(); P={k:([list(w) for w in a],list(b)) for k,(a,b) in P.items()}
# f114r: ZL line 34 is a fragment written at the right of its neighbour's row, so 44 rows, not 45
del P['f114r'][0][33]; del P['f114r'][1][33]
TOP={'f115r':122,'f114r':98}
D="switch116/attack_scan/"
pages=[p for p in P if p[:4] in("f103","f104","f105","f106","f107","f108","f111","f112","f113","f114","f115","f116") and p!="f116v"]
def load(p):
    g=np.asarray(Image.open(f"data/raw/beinecke_half/{p}.jpg").convert("L"),float)
    bg=nd.percentile_filter(nd.gaussian_filter(g,1)[::2,::2],70,size=17); bg=nd.zoom(nd.gaussian_filter(bg,4),2,order=1)[:g.shape[0],:g.shape[1]]
    bg=np.pad(bg,((0,g.shape[0]-bg.shape[0]),(0,g.shape[1]-bg.shape[1])),mode="edge")
    c=np.clip((bg-g)/np.maximum(bg,20),0,1); c[bg<90]=0; return g,bg,c     # c = share of light lost
def strip(m,x,w=100): return nd.gaussian_filter1d(m[:,max(0,x-w//2):x+w//2].sum(1),4.5)
def body(m):
    """small-letter ink: drop vertical runs of 15+ px (tall strokes, tails) and page edges"""
    b=m>0.03; t=nd.binary_opening(b,np.ones((15,1))); t=nd.binary_dilation(t,np.ones((1,3))); r=m*~t; r[:70]=0; return r
def seeds(s,n):
    pk,pr=find_peaks(s,prominence=.5,distance=14); q=np.log(np.minimum(pr["prominences"]/np.median(pr["prominences"]),1.5)+.02)
    k=len(pk)
    if k<n: return None
    span=np.median(np.diff(pk)); S=np.full((n,k),-1e9); B=np.zeros((n,k),int); S[0]=q
    dd=pk[None]-pk[:,None]; pen=np.where(dd>0,-4*np.log(np.maximum(dd,1)/span)**2,-1e9)
    for i in range(1,n):
        c=S[i-1][:,None]+pen; B[i]=c.argmax(0); S[i]=c.max(0)+q
    j=int(S[-1].argmax()); sc=S[-1,j]; o=[j]
    for i in range(n-1,0,-1): j=B[i,j]; o.append(j)
    o=o[::-1]; miss=np.setdiff1d(np.arange(o[0],o[-1]),o); return sc-1.0*sum(np.maximum(q[miss]+1.5,0)),pk[o].astype(float)
def trace(m,n):
    mb=body(m); best=None
    for x in range(180,1150,15):
        r=seeds(strip(mb,x,130),n)
        if r and (best is None or r[0]>best[0]): best=(r[0],x,r[1])
    if best is None: return None
    sc,x0,y0=best; T={x0:y0}
    for sg in(1,-1):
        y=y0.copy(); x=x0; sl=np.zeros(n)
        while 100<x+sg*12<1290:
            x+=sg*12; s=strip(mb,x,84); pred=y+sl; sh=np.zeros(n); wt=np.zeros(n)
            for i in range(n):
                a=np.arange(-8,9)+int(round(pred[i])); a=a[(a>0)&(a<len(s))]; v=s[a]; j=int(np.argmax(v*np.exp(-.5*((a-pred[i])/6)**2)))
                if 0<j<len(v)-1 and v[j]>5 and v[j]>=v[j-1] and v[j]>=v[j+1]:
                    den=v[j-1]-2*v[j]+v[j+1]; sh[i]=a[j]+(.5*(v[j-1]-v[j+1])/den if den<0 else 0)-pred[i]; wt[i]=1
            k=np.exp(-.5*((np.arange(n)[:,None]-np.arange(n))/1.5)**2)*wt; nb=(k*sh).sum(1)/np.maximum(k.sum(1),.3)
            mv=np.where(wt>0,.6*sh+.4*nb,nb); y=pred+.6*mv; sl=np.clip(sl+.12*mv,-3,3); T[x]=y.copy()
    xs=np.array(sorted(T)); return (sc,x0,y0,0,0),xs,np.array([T[x] for x in xs])
if __name__=="__main__":
    out={}
    for p in pages:
        g,bg,c=load(p); m=np.clip(c-.08,0,.4); m[:TOP.get(p,0)]=0; n=len(P[p][0]); r=trace(m,n)
        if r is None: print(p,n,"FAIL"); continue
        b,xs,Y=r; out[p]=(xs,Y,b[1]); print(p,"lines",n,"start x",b[1],"score %.2f q %.1f reg %.2f"%(b[0],b[3],b[4]),"min gap anywhere %.1f"%np.diff(Y,axis=1).min())
        im=Image.open(f"data/raw/beinecke_half/{p}.jpg").convert("RGB"); d=ImageDraw.Draw(im)
        for i in range(n): d.line([(int(x),float(y)) for x,y in zip(xs,Y[:,i])],fill=(255,0,0) if i%5==0 else (0,90,255),width=1)
        im.save(D+f"ov_{p}.png")
    pickle.dump(out,open(D+"trace.pkl","wb"))
