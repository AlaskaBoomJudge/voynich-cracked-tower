"""Are whole-page swings in repetition real? Fair chance: a STEADY writer. Shuffle each page's words, then copy earlier words of the line at one fixed rate
until the overall excess equals the scribe's. Compare chi2 of page excess. Also expected counts from nearby lines (within 3 lines) in place of whole page, and lines as units."""
from mine6 import *
def stats(Q,e=None):
    m=np.array([p["m"] for p in Q]); s=np.array([p["seen"] for p in Q]); v=np.array([p["sd"]**2 for p in Q]); e=s.sum()/m.sum(); return ((s-e*m)**2/(v*e)).sum(),e,(s-e*m)/np.sqrt(v*e)
def tw(w,r):
    i=r.integers(len(w)); return w[:i]+"oeadykl"[r.integers(7)]+w[i+1:] if r.random()<.5 or len(w)<2 else w[:i]+w[i+1:]
def fin(p,rng,K=60):
    setup(p); S,ln=p["S"],p["ln"]; o,c,(i,j)=raw(S,ln); n=len(ln); N=np.array([S[q[i],q[j]].sum() for q in (rng.permutation(n) for _ in range(K))]); p["seen"]=o.sum(); p["m"]=N.mean()
    # exact-ish spread: smoothed as function of mean
    p["sd"]=N.std(); return p
def steady(P,rate,rng,local=False):
    out=[]
    for p in P:
        L=[list(l) for l,_ in p["L"]]
        w=[x for l in L for x in l]; w=[w[k] for k in rng.permutation(len(w))]; i=0; M=[]
        for l in L:
            a=w[i:i+len(l)]; i+=len(l)
            for j in range(1,len(a)):
                if rng.random()<rate: y=a[rng.integers(j)]; a[j]=tw(y,rng) if rng.random()<.6 else y
            M.append((a,0))
        out.append(fin(dict(p,L=M),rng))
    return out
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 5)
for nme,f in (("ZL","data/raw/zl/ZL3b-n.txt"),("IT","replication/IT2a-n.txt")):
    P=[fin(p,rng,300) for p in load(f)]
    G={h:stats([p for p in P if p["h"] in h]) for h in ("123","1","2","3")}
    print(nme,{h:(round(g[0]),round(g[1],2)) for h,g in G.items()})
    for rate in (.03,.045):
        o={h:[] for h in G}
        for q in range(25):
            X=steady(P,rate,rng)
            for h in G: g=stats([p for p in X if p["h"] in h]); o[h].append(g[:2])
        for h in G: a=np.array(o[h]); print(f"  steady copying {rate:.1%} scribe {h}: excess {a[:,1].mean():.2f}, chi2 mean {a[:,0].mean():.0f} sd {a[:,0].std():.0f} max {a[:,0].max():.0f} | Voynich {G[h][0]:.0f}, z {(G[h][0]-a[:,0].mean())/a[:,0].std():.1f}",flush=True)
