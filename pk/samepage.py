"""Exploratory: is the same-page support for k (test 4) real? Wrong swaps as controls, k against t directly."""
from pk import *
rg=np.random.default_rng(5)
for src in("ZL","IT"):
    S=Set(load(src,"1")); n=len(S.G); LS=[set(l) for l in S.L]; PM=[rg.permutation(n) for _ in range(5000)]
    def mat(W):
        M=np.zeros((n,n))
        for i,w in W: M[i]+=[w in x for x in LS]
        return M
    def rep(nm,M):
        q=np.array([M[np.arange(n),p].sum() for p in PM]); a=np.trace(M); print(f"  {nm:26s} own page {a:.0f}  other pages {q.mean():.1f}  z {(a-q.mean())/(q.std()+1e-9):.1f}  chance {np.mean(q>=a):.4f}")
    sw=lambda W,z:mat([(i,w[:j]+z+w[j+1:]) for i,w,j in W]); print(src)
    for z in("k","t","","d","l","r","s","C","K","T"): rep("p read as "+(z or "nothing"),sw(S.pw,z))
    rep("p: k minus t",sw(S.pw,"k")-sw(S.pw,"t"))
    rep("true t read as k",sw(S.kw["t"],"k")); rep("true k read as t",sw(S.kw["k"],"t"))
    for nm,f in(("before ch/sh",True),("elsewhere",False)):
        W=[(i,w,j) for i,w,j in S.pw if (w[j+1:j+2] in("C","S"))==f]; rep(f"{nm} ({len(W)}) as k",sw(W,"k")); rep(f"{nm} as t",sw(W,"t"))
    print("  hits as k:",Counter(w[:j]+"[p]"+w[j+1:] for i,w,j in S.pw if w[:j]+"k"+w[j+1:] in LS[i]).most_common())
    s=Counter(S.G[i]["s"] for i,w,j in S.pw if w[:j]+"k"+w[j+1:] in LS[i]); print("  by sheet",s.most_common(8),"of",len(S.sh))
