# share of t among k/t along the line: is there a drift, does it go by fraction of the line or by word count?
from common import *
rng=np.random.default_rng(6)
def sites(V,a,b,inner=True):
    S=[]
    for li,l in enumerate(V):
        n=len(l.words)
        if n<5 or l.first: continue
        for i,w in enumerate(l.words):
            if not w or (inner and i in(0,n-1)): continue
            for c in w:
                if c in a or c in b: S.append((l.page,li,i,n,int(c in a)))
    return S
def fe(p,x):
    p=np.unique(p,return_inverse=True)[1]; c=np.bincount(p); return x-(np.bincount(p,x)/c)[p]
def slope(p,x,y): X=fe(p,x);Y=fe(p,y); return (X*Y).sum()/(X*X).sum()
def ana(name,V,a="t",b="k",inner=True,full=True,reps=300):
    S=sites(V,a,b,inner)
    if len(S)<300: return None
    pg=np.unique([s[0] for s in S],return_inverse=True)[1]; li=np.array([s[1] for s in S]); i=np.array([s[2] for s in S],float); n=np.array([s[3] for s in S],float); y=np.array([s[4] for s in S],float); fr=i/(n-1)
    # word-level shuffle in line: deal the word positions of a line again
    o=slope(pg,fr,y); N=[]
    by=collections.defaultdict(list); [by[k].append(j) for j,k in enumerate(li)]
    G=list(by.values())
    for _ in range(reps):
        f2=fr.copy()
        for g in G:
            m=int(n[g[0]]); L=np.arange(1,m-1) if inner else np.arange(m); pm=dict(zip(L,rng.permutation(L)))
            f2[g]=[pm[int(i[j])]/(m-1) for j in g]
        N.append(slope(pg,f2,y))
    z=(o-np.mean(N))/np.std(N)
    if not full: return z
    ql=[y[(fr>=u)&(fr<u+.2001)].mean() for u in(0,.2,.4,.6,.8)]
    md=np.median(n); sh=n<=md
    def rat(ix):
        m=sh[ix]; s1=slope(pg[ix][m],i[ix][m],y[ix][m]); s2=slope(pg[ix][~m],i[ix][~m],y[ix][~m]); return s1,s2
    s1,s2=rat(np.arange(len(y))); P=[np.flatnonzero(pg==k) for k in range(pg.max()+1)]; B=[]
    for _ in range(1000):
        ix=np.concatenate([P[k] for k in rng.integers(0,len(P),len(P))]); u,v=rat(ix); B.append(u/v if v else np.nan)
    ex=n[~sh].mean()/n[sh].mean()
    def r2(x): X=fe(pg,x);Y=fe(pg,y); return (X*Y).sum()**2/(X*X).sum()/(Y*Y).sum()*len(y)
    print(f"{name:22s} n {len(y):5d} share by fifths {' '.join(f'{q:.2f}' for q in ql)} | slope over the line {o:+.3f} (z {z:+.1f}) | per word short {s1:+.4f} long {s2:+.4f} ratio {s1/s2:5.2f} [{np.nanpercentile(B,2.5):.2f},{np.nanpercentile(B,97.5):.2f}]; by fraction would give {ex:.2f}, by count 1 | fit: fraction {r2(fr):.1f}, count {r2(i):.1f}",flush=True)
    return z
for nm,f in(("ZL",ZL),("IT",IT)):
    V=voy(f)
    for t,c in(("all",lambda l:1),("A",lambda l:l.lang=="A"),("B",lambda l:l.lang=="B"),("hand 2",lambda l:l.hand=="2"),("hand 3",lambda l:l.hand=="3")): ana(f"{nm} {t}",[l for l in V if c(l)])
    ana(nm+" B, edges kept",[l for l in V if l.lang=="B"],inner=False)
print("-- same test on pairs of letters in the cookbooks (own lines): z values")
al=[]
import itertools
for b in("b4","gr1","m11","w1","w4","wo4"):
    C=corema(b); top=[c for c,_ in collections.Counter("".join(w for l in C for w in l.words)).most_common(8)]
    z=[ana(b,C,x,y,full=False,reps=60) for x,y in itertools.combinations(top,2)]; al+=z; print(b," ".join(f"{q:+.1f}" for q in z),flush=True)
al=np.abs(al); print("share of letter pairs beyond 3:",(al>3).mean(),"beyond 5:",(al>5).mean(),"largest",al.max())
