"""added later: swap on other bases; ink against all pages"""
import sys;sys.path.insert(0,"leaf58/attack")
from lib import *
from a2 import *
from PIL import Image
from scipy.ndimage import uniform_filter
T,O=load("ZL");R=runs(T);fr,bk=fl(T["f58r"]),fl(T["f58v"])
r=[w for n in O if g(n)=="H4" for w in fl(O[n])]+flat(R["H4"]);R["ring"]=[r[i:i+370] for i in range(0,len(r)-300,370)]
R["B2herb+"]=R["B2herb"]+R["B3herb"]
wo=lambda Q,i:flat([b for j,b in enumerate(Q) if j!=i])
for a,b in(("A1","S3"),("A1","B2herb+"),("A1","B2bath"),("A1","ring"),("S3","ring"),("B2herb+","ring"),("B2bath","ring"),("B2herb+","B2bath")):
    A,B=R[a],R[b]; t=Tg([flat(A),flat(B)],LA)
    D=[[dist(x,Tg([wo(A,i),flat(B)],LA),wh) for wh in "pw"] for i,x in enumerate(A)]+[[dist(x,Tg([flat(A),wo(B,i)],LA),wh) for wh in "pw"] for i,x in enumerate(B)]; L=np.percentile(D,90,axis=0)
    z=test(fr,bk,t,L); F=[min(((np.array(judge(te,q,t))/L).max(),q[1]) for q in f) for f,te in((z["fb"],fr),(z["fa"],bk))]
    print("base",a,"+",b,"limits",L.round(3),"| before",[round(float(dist(w,t,k)),3) for w in(fr,bk) for k in "pw"],"| best",z["a"][0],z["front"],";",z["b"][0],z["back"],"passes",z["passes"],"X that work both ways",z["anyX"],"| closest any X gets to the limit (1 = at it): front %.2f %s, back %.2f %s"%(*F[0],*F[1]),flush=True)
t=Tg([flat(R["A1"]),flat(R["S3"])],LA); L=np.array([.071,.562])
for k in("B2herb+","B2bath","B2other","H5","ring"):
    d=np.array([[dist(b,t,wh) for wh in "pw"] for b in R[k]]); print("unswapped",k,"inside scribe1+star blend limit",int((d<=L).all(1).sum()),"of",len(d),"median",np.median(d,0).round(3))
for jc in(False,True):
    T2,_=load("ZL",joincomma=jc); w=fl(T2["f70r2"]); print("f70r2 joined" if jc else "f70r2",len(w),"al %.1f%%"%(100*np.mean(["al" in x for x in w])))
def ink(p):
    im=Image.open("data/raw/beinecke_half/%s.jpg"%p).convert("RGB");G=np.asarray(im).astype(float);H,W,_=G.shape;G=G[int(.06*H):int(.6*H),int(.25*W):int(.8*W)];y=G.mean(2);bg=uniform_filter(np.where(y>140,y,170),61);q=1-y/bg; sat=G.max(2)-G.min(2); m=(q>.13)&(sat<110); return np.median(q[m]),np.percentile(q[m],90)
o=[]
for n in META:
    try: a=ink(n)
    except FileNotFoundError: continue
    if n in T and len(fl(T[n]))>=80: o.append((a[0],a[1],n,g(n)))
o.sort(); nm=[x[2] for x in o]; print("ink, palest first, pages with 80+ words:",len(o)); print([(x[2],x[3],round(x[0],2)) for x in o[:25]])
for n in("f58r","f58v","f1r","f57r","f66r","f66v"): 
    if n in nm: print(n,"rank",nm.index(n)+1,o[nm.index(n)][:2])
for k in("A1","S3","B2bath","B2herb"): v=[x[0] for x in o if x[3]==k]; print(k,len(v),"min %.2f median %.2f max %.2f"%(min(v),np.median(v),max(v)))
