import sys,json,numpy as np
from practice import *
def kinds(b,n=200,seed=3):
    t=Test(b,kinds=True);rng=np.random.default_rng(seed);K=len(t.kn)
    def g(r=None):
        d,o=t.place(r);m=d<=5;return np.bincount(t.kl[m],(t.ks*o)[m],K),np.bincount(t.kl[m],minlength=K)
    r,c=g();X=np.array([g(rng)[0] for _ in range(n)]);k=c>=40;mu=X.mean(0);sd=X.std(0)+1e-9
    z=((r-mu)/sd)[k];M=np.abs((X-mu)/sd)[:,k].max(1);nm=[a for a,i in sorted(t.kn.items(),key=lambda q:q[1])];nm=[a for a,q in zip(nm,k) if q];i=np.argsort(-abs(z))[:3]
    return bool(abs(z).max()>np.quantile(M,.99)),float(abs(z).max()),float(np.quantile(M,.99)),int(k.sum()),[(nm[j],round(float(z[j]),1)) for j in i]
from collections import defaultdict
D=defaultdict(list)
for w in ("copy","none"):
    for n,b in jobs(w):
        if n.startswith("planted 0.05"): continue
        o=kinds(b);D["books" if n.startswith("book ") else n].append(o)
    if w=="copy": pass
for n,L in D.items():
    c=Counter((a,z>0) for o in L for a,z in o[4] if abs(z)>o[2]);print(f"{n:48s} shows {sum(o[0] for o in L)}/{len(L)} median max|z| {np.median([o[1] for o in L]):.1f} bar {np.median([o[2] for o in L]):.1f} kinds {np.median([o[3] for o in L]):.0f} | over the bar: {c.most_common(6)}",flush=True)
