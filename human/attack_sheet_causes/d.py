"""Is the smaller gap after taking out 31 facts just what 31 facts of the WRONG page would do?"""
from core import *
C=list(PH.values())+list(AM.values())+MX; V={p:[float(c(p)) for c in C] for p in P}
for n,i in (("photo+parchment",range(11)),("amount and size",range(11,16)),("letter mix",range(16,31)),("all 31",range(31))):
    real=Atest(resid(ANG,[(lambda j:lambda p:V[p][j])(j) for j in i])[0],n=0,boot=10)["gap"]; z=[]
    for _ in range(300):
        m={}
        for q in {G(p) for p in ANG}: k=[p for p in ANG if G(p)==q]; m.update(zip(k,[k[j] for j in g.permutation(len(k))]))
        z.append(Atest(resid(ANG,[(lambda j:lambda p:V[m[p]][j])(j) for j in i])[0],n=0,boot=10)["gap"])
    print(f"{n}: gap left {real:.2f}; with facts of wrong pages {np.mean(z):.2f} [{np.percentile(z,2.5):.2f}, {np.percentile(z,97.5):.2f}]",flush=True)
