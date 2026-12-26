"""better slant measure; the +-10 line test set against the same test everywhere on ten other pages; star rows; smallest step that could be seen"""
import sys; sys.path[:0]=["switch116/attack_scan"]
from trace import *
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from analyse import stepfit,col,O
M=["left","slope","dark","stroke","body","tall","slant2","adv","gap"]
V={}
for p in O:
    g,bg,c=load(p); v=[]
    for i,r in enumerate(O[p]["R"]):
        x=np.arange(int(r["left"]) if r["left"]==r["left"] else 200,min(int(r["right"]),1270)); y=O[p]["C"][i][x-110]; off=np.arange(-20,7,.5)
        A=nd.map_coordinates(nd.gaussian_filter(c,.8),[y[None]+off[:,None],np.repeat(x[None],len(off),0)],order=1); T=nd.binary_opening(A>.35*r["dark"],np.ones((19,1)))   # uprights 9+ px long
        # slope of uprights: gradient direction weighted by strength, only inside uprights
        T=nd.binary_dilation(T,np.ones((1,5))); gx=nd.sobel(A,1); gy=nd.sobel(A,0)/.5; w=np.hypot(gx,gy)*T; a=np.degrees(np.arctan2(gy*np.sign(gx),abs(gx))); k=abs(a)<35
        v.append((a*w)[k].sum()/w[k].sum() if w[k].sum()>0 else np.nan)
    V[p]=np.array(v)
def get(p,m): return V[p] if m=="slant2" else np.r_[np.diff(col(p,"y")),np.nan] if m=="gap" else col(p,m)
print("measure | f116r above, below, | full-page fit with bend: step, error, t, share of other-page cuts as large | +-10 lines: step, error, t, share | f115r (known look change) best cut, t")
for m in M:
    q=[];q3=[]; y=col("f116r","y"); v=get("f116r",m).copy(); 
    if m=="gap": v[29]=np.nan
    for p in O:
        if p=="f116r": continue
        yy=col(p,"y"); z=get(p,m)
        for c in range(10,len(yy)-9): q.append(abs(stepfit(z,yy,c)[1])); q3.append(abs(stepfit(z,yy,c,1,10)[1]))
    q=np.array(q);q3=np.array(q3); q=q[np.isfinite(q)];q3=q3[np.isfinite(q3)]; s,t=stepfit(v,y,30); s3,t3=stepfit(v,y,30,1,10); y5=col("f115r","y"); z=get("f115r",m); t5=[stepfit(z,y5,c)[1] for c in range(8,38)]; k=int(np.nanargmax(np.abs(t5)))
    own3=[abs(stepfit(v,y,c,1,10)[1]) for c in range(10,41)]
    print(f"{m:7s}| {np.nanmean(v[:30]):.3g}, {np.nanmean(v[30:]):.3g} | {s:+.3g} +-{abs(s/t):.2g} t {t:+.1f} share {np.mean(q>=abs(t)):.2f} | {s3:+.3g} +-{abs(s3/t3):.2g} t {t3:+.1f} share {np.mean(q3>=abs(t3)):.2f}, place {1+sum(a>abs(t3) for a in own3)} of 31 on the page | after {8+k} t {t5[k]:+.1f}")
print("slant by line f116r",np.round(V["f116r"],1).tolist())
C=O["f116r"]["C"]; st=[155,222,312,428,498,570,670,762,845,922]; print("star middles (read by eye, px) fall on lines",[(s,int(np.argmin(abs(C[:,20]-s)))+1) for s in st],"next star rows at usual spacing would be near y",922+85,1007+85)
g,bg,c=load("f116r")
def ink(y0,y1,x0,x1): z=c[y0:y1,x0:x1]; return round(float(np.mean(z>.15)),4)
print("share of dark pixels in the star margin x 70-125: beside lines 1-26",ink(130,950,70,122),"beside 27-30",ink(950,1050,85,135),"beside 31-40",ink(1090,1400,85,150),"beside 41-50",ink(1400,1750,90,155))
