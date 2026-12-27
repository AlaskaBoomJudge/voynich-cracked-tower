"""Attack 4, more: is label 1 flat? and what the label-free split does in made worlds."""
from a4 import *
print("\n=== a5"); g=np.random.default_rng(2)
q=H1; z=np.array([heldsheet(X)[p] for p in q]); s=[sheet(p) for p in q]; ks=list(dict.fromkeys(s)); si=np.array([ks.index(k) for k in s]); st=lambda v:(np.bincount(si,v)**2/np.bincount(si)).sum(); o=st(z); N=[st(g.permutation(z)) for _ in range(5000)]
print("label 1 plants: sheets differ more than chance? share of shuffles as large %.4f"%np.mean(np.array(N)>=o)); print("highest sheets:",[(k,round(v,2),n) for v,k,n in sorted(((z[si==i].mean(),k,int((si==i).sum())) for i,k in enumerate(ks)),reverse=True)[:5]])
made=np.array([at2(M(vec([a[k] for k in g.integers(0,len(a),len(W[p]))])),np.mean([X[r] for r in H1],0),np.mean([X[r] for r in H2],0)) for p in q for _ in range(20)]); print("page spread inside label 1: real %.3f, made flat pages of the same lengths %.3f"%(z.std(),made.std()))
def nolab(ts):
    XX={p:M(vec([bb[g.integers(len(bb))] if g.random()<t else a[g.integers(len(a))] for _ in range(len(W[p]))])) for p,t in zip(PL,ts)}; b,gp,qq=mid(loo(XX)); return ((qq>.25)&(qq<.75)).sum(),gp
b,gp,qq=mid(loo({p:X[p] for p in PL})); print("no labels, real: middle",int(((qq>.25)&(qq<.75)).sum()),"separation %.1f"%gp)
for t,f in (("steady drift",np.linspace(0,1,n)),("drift over 20%",np.clip((np.linspace(0,1,n)-cut+.1)/.2,0,1)),("two flat styles",np.r_[np.zeros(len(H1)),np.ones(len(H2))])): r=np.array([nolab(f) for _ in range(20)]); print(f"  made, {t}: middle {r[:,0].mean():.1f} [{r[:,0].min():.0f},{r[:,0].max():.0f}] separation {r[:,1].mean():.1f}",flush=True)
