import sys; sys.path[:0]=["human/pen"]
from angle import *; import gzip; from collections import defaultdict,Counter
BX=json.loads(gzip.decompress(open("interruptions/boxes.json.gz","rb").read())); I={}
for r in open("data/raw/zl/ZL3b-n.txt",encoding="utf8",errors="replace"):
    m=re.match(r"^<(f\d+[rv]\d?)>\s*<!(.*?)>",r)
    if m: I[m[1]]=dict(re.findall(r"\$([A-Z])=(\w)",m[2]))
R0=json.load(open("human/pen/pages.json")); S=lambda p:I[p]["Q"]+I[p].get("B","?"); gap=lambda a,b:(a-b+90)%180-90
def cm(v): return np.degrees(np.angle(np.exp(2j*np.radians(np.asarray(v,float))).mean()))/2
def lt(x,y,c0=700.,R=6.):
    """line tilt from text points only"""
    best=(-1,0.)
    for t in np.arange(-R,R+.01,.1):
        q=np.bincount(np.clip((y+(x-c0)*math.tan(math.radians(t))),0,2300).astype(int),minlength=2301); v=np.square(np.diff(nd.gaussian_filter1d(q.astype(float),2))).sum(); best=max(best,(v,t))
    return best[1]
def wmed(v,w):
    o=np.argsort(v); c=np.cumsum(w[o]); return v[o][np.searchsorted(c,c[-1]/2)]
def fitw(th,ink,w,minn=15,out=False):
    """fit() with a weight for every point"""
    th=(th+90)%180-90; b=((th+90)//10).astype(int)%18; c=np.radians(-85+np.arange(18)*10); n=np.bincount(b,minlength=18); g=(n>=minn)&(np.bincount(b,weights=w,minlength=18)>0)
    if g.sum()<12: return None
    v=np.array([wmed(ink[b==i],w[b==i]) if g[i] else np.nan for i in range(18)]); X=np.column_stack([np.ones(g.sum()),np.cos(2*c[g]),np.sin(2*c[g])]); q=np.linalg.lstsq(X,v[g]**2,rcond=None)[0]; A=math.hypot(q[1],q[2]); r=(math.degrees(.5*math.atan2(-q[2],-q[1])),math.sqrt((q[0]+A)/max(q[0]-A,1e-3*q[0]))); return r+(v,) if out else r
Z={}
def z(p):
    if p not in Z: q=np.load(f"human/attack_pen_ruler/cache/{p}.npz"); Z[p]={k:q[k] for k in q.files}
    return Z[p]
ALL=[p for p in R0 if R0[p] and p in I and R0[p]["n"]>=4000 and I[p].get("H") in tuple("12345")]
K=lambda p:(I[p]["H"],I[p].get("I"))
GR={"L1 plants":("1","H"),"L2 plants":("2","H"),"L2 bathing":("2","B"),"L3 stars":("3","S")}
def boots(P,f,n=2000,seed=1):
    g=np.random.default_rng(seed); s=defaultdict(list); [s[S(p)].append(p) for p in P]; k=list(s.values()); return np.array([f(sum((k[i] for i in g.integers(0,len(k),len(k))),[])) for _ in range(n)])
def ci(v): return "[%+.1f, %+.1f]"%tuple(np.nanpercentile(v,[2.5,97.5]))
def table(A,tag,D=(("L1 plants","L2 plants"),("L2 plants","L2 bathing"),("L2 bathing","L3 stars"))):
    print("\n"+tag); B={}
    for i,(n,k) in enumerate(GR.items()):
        P=[p for p in A if K(p)==k]
        if len(P)<3: continue
        f=lambda q:cm([A[p] for p in q]); v=boots(P,f,seed=i); B[n]=f(P),v; print(f"  {n:11s}{f(P):6.1f} {ci(v)}  spread {np.std(gap(np.array([A[p] for p in P]),f(P))):.1f}  {len(P)} pages {len(set(map(S,P)))} sheets")
    for a,b in D:
        if a in B and b in B: print(f"  {a} - {b}: {B[a][0]-B[b][0]:+.1f} {ci(B[a][1]-B[b][1])}")
