"""Look into the echo hit: which distance, same page or not, which sign, which scribe? (after the result, so description only; compared with 30 simulated books)"""
from order import *
import json
src=sys.argv[1]; B=Book(build(src),20); th=B.fitall(B.S,json.load(open(f"choice/ord/gen_{src}.json"))); i=np.flatnonzero(B.read); pg=B.page[i]; H=B.H[i]
rt={(p,B.P[p][0]) for p in pg}; 
def prof(S,P):
    x=S[i];p=P[i]; R=(np.eye(7)[x]-p)/np.sqrt((p*(1-p)).mean(0)+1e-3); o={}; T=len(x)
    for k in range(1,41):
        m=(R[:-k]*R[k:]); s=pg[:-k]==pg[k:]; o[f"lag {k}"]=m.sum()/np.sqrt(T-k); o[f"same page {k}"]=m[s].sum()/np.sqrt(s.sum()+1); o[f"other page {k}"]=m[~s].sum()/np.sqrt((~s).sum()+1)
    # total likeness of all pairs on the same page more than 1 apart, by sign and scribe; between facing/neighbouring pages
    G=np.array([R[pg==q].sum(0) for q in np.unique(pg)]); n=np.array([(pg==q).sum() for q in np.unique(pg)]); same=np.array([G[a]**2-(R[pg==q]**2).sum(0) for a,q in enumerate(np.unique(pg))])
    for a,c in enumerate(ST): o["page clustering "+c]=same[:,a].sum()/T
    h=np.array([H[pg==q][0] for q in np.unique(pg)])
    for c in range(3): o[f"page clustering scribe {c+1}"]=same[h==c].sum()/T
    o["next page alike"]=(G[:-1]*G[1:]).sum()/T; o["page after next"]=(G[:-2]*G[2:]).sum()/T; o["3 to 6 pages on"]=sum((G[:-d]*G[d:]).sum() for d in range(3,7))/T
    return o
real=prof(B.S,np.mean([B.crossp(B.S,seed=s) for s in range(3)],0)); rng=np.random.default_rng(77); sim=[]
for t in range(30): S,_=B.simulate(th,rng); sim.append(prof(S,B.crossp(S,seed=t)))
z={k:(real[k]-np.mean([s[k] for s in sim]))/np.std([s[k] for s in sim],ddof=1) for k in real}
for n in ("lag","same page","other page"): print(src,n,"1..40:"," ".join(f"{z[f'{n} {k}']:+.1f}" for k in range(1,41)))
print(" ".join(f"{k} {real[k]:+.2f} (z {v:+.1f});" for k,v in z.items() if "lag" not in k and not re.match("(same|other) page \d",k)))
