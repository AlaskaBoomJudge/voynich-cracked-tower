"""My own detective: ridge regression on square-rooted rates of signs, pairs and first/last signs per page chunk; one sheet left out. Real other half as control."""
from al import *
def ch(t):
    o=[]
    for bi,b in enumerate(t):
        for p in b["pages"]:
            W=[w for _,l in p["lines"] for w in l if not any(u[0] in "{@?*" for u in w)]; k=max(1,round(len(W)/150)); n=math.ceil(len(W)/k)
            for i in range(0,len(W),n):
                x=W[i:i+n]
                if len(x)>=50:
                    c=Counter(("p",)+q for w in x for q in zip(("#",)+w,w+("#",))); c.update(("j",a[-1],b_[0]) for a,b_ in zip(x,x[1:])); o.append((bi,{k_:math.sqrt(v/len(x)) for k_,v in c.items()}))
    return o
def auc(R,F):
    ks=sorted({k for _,f in R+F for k in f},key=repr); X=np.array([[f.get(k,0) for k in ks] for _,f in R+F]); X=X[:,(X>0).sum(0)>=3]; s=np.array([a for a,_ in R+F]); y=np.r_[np.ones(len(R)),-np.ones(len(F))]; a=n=0
    for v in sorted(set(s)):
        i=s!=v; m,sd=X[i].mean(0),X[i].std(0)+1e-6; Z=(X-m)/sd/X.shape[1]**.5; K=Z[i]@Z[i].T; w=np.linalg.solve(K+.1*np.eye(i.sum()),y[i]-y[i].mean()); f=Z@Z[i].T@w; p,q=f[~i&(y>0)],f[~i&(y<0)]
        if len(p)and len(q): a+=(p[:,None]>q[None]).sum(); n+=len(p)*len(q)
    return 100*a/n
for r in MAIN:
    R=ch(info(r)[1]); e=[f"{n} {np.mean([auc(R,ch(t)) for t in parse(Path(f'human/texts/{n}.{r}.txt').read_text(encoding='utf8'))[:15]]):.0f}" for n in ("both","memory","eyes","none")]; b=book(r,(tuple(sorted({**FZ['both'],"FIX":1,"rut":0}.items())))); e.append("both repaired, no ruts %.0f"%np.mean([auc(R,ch(parse(scribe.dump(b.write(info(r)[5],random.Random(s)),0))[0])) for s in range(15)]))
    print(r,"real other half %.0f |"%auc(R,ch(normal(info(r)[0])))," | ".join(e),flush=True)
