"""second order given the word between: right words swapped among triples with the same middle class on the same page (keeps the page's first-order class table and left/right words)."""
from ev import *
rng=np.random.default_rng(0)
for nm in ("ZL","IT"):
    S=stretches(nm); C2=dict(CL); print(nm)
    for g in (2,3,4):
      for mc,f in (("fl",CL["fl"]),("f2l2",lambda w:units(w)[:2]+"."+units(w)[-2:]),("whole",lambda w:w)):
        T=[(s.page,s.w[i],s.w[i+1],s.w[i+2 if g==2 else i+g]) for s in S for i in range(len(s.w)-g)]
        key=np.unique([t[0]+"|"+f(t[2]) for t in T],return_inverse=True)[1]; o=np.argsort(key,kind="stable"); a=[T[i][1] for i in o]; b=np.array([T[i][3] for i in o]); key=key[o]; mult=np.bincount(key)[key]>1
        k=[kind(w) for w in a]; mids=np.unique([f(T[i][2]) for i in o],return_inverse=True)[1]
        def st(b): 
            q=np.array([k,mids,[kind(w) for w in b]]).T; return 100*np.mean([like(x,y) for x,y,m in zip(a,b,mult) if m]),cmi(q),100*np.mean([kk==kind(y) for kk,y,m in zip(k,b,mult) if m])
        r=st(b); z=[]
        for _ in range(60):
            p=np.lexsort((rng.random(len(b)),key)); z.append(st(b[p]))
        z=np.array(z); print(f"  {g} apart, first word between fixed as {mc:6s} shufflable {mult.mean():.2f}: likeness excess {r[0]-z[:,0].mean():+.2f} ± {z[:,0].std():.2f}; same kind excess {r[2]-z[:,2].mean():+.2f} ± {z[:,2].std():.2f}; I(kind;kind|between) {r[1]:.4f} vs {z[:,1].mean():.4f} ± {z[:,1].std():.4f} z {(r[1]-z[:,1].mean())/z[:,1].std():+.1f}",flush=True)
