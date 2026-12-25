# which openings avoid themselves; preferred direction; across a paragraph break
from common import *
rng=np.random.default_rng(33)
for nm,f in(("ZL",ZL),("IT",IT)):
  for g in("all","B"):
    V=[l for l in voy(f) if g=="all" or l.lang==g]; pg=collections.defaultdict(list)
    for l in V: pg[l.page].append(None if l.first or len(l.words)<4 or not l.words[0] else l.words[0][0])
    S=list("qodysCStl"); ix={s:i for i,s in enumerate(S)}; oth=len(S)
    arr=[np.array([-1 if x is None else ix.get(x,oth) for x in p]) for p in pg.values()]
    def tab(A):
        T=np.zeros((oth+1,oth+1))
        for a in A:
            m=(a[1:]>=0)&(a[:-1]>=0); np.add.at(T,(a[:-1][m],a[1:][m]),1)
        return T
    O=tab(arr); N=[]
    for _ in range(500):
        B=[]
        for a in arr: b=a.copy(); i=np.flatnonzero(a>=0); b[i]=a[rng.permutation(i)]; B.append(b)
        N.append(tab(B))
    N=np.array(N); M=N.mean(0); s=N.std(0)
    print(nm,g,"self:"," ".join(f"{S[i]} {O[i,i]:.0f}/{M[i,i]:.0f} (z{(O[i,i]-M[i,i])/s[i,i]:+.1f})" for i in range(oth)))
    z=(O-M)/s; r=[(z[i,j],S[i],S[j],O[i,j],M[i,j]) for i in range(oth) for j in range(oth) if i!=j]; r.sort(reverse=True)
    print("   above->below most over:", " ".join(f"{a}>{b} {o:.0f}/{m:.0f}({q:+.1f})" for q,a,b,o,m in r[:6]),"| most under:"," ".join(f"{a}>{b} {o:.0f}/{m:.0f}({q:+.1f})" for q,a,b,o,m in r[-4:]))
    asy=lambda T:np.abs(T-T.T)[:oth,:oth].sum()/2; n=[asy(x) for x in N]; print(f"   one-way preference {asy(O):.0f} vs {np.mean(n):.0f}+/-{np.std(n):.0f}")
from t3 import go
print("-- the rest of the comparisons")
W=widths(voy(ZL))
for t in("Linnaeus","Notoria"): go(t,wrap(words_of(TEXTS[t])[:35000],W),reps=200)
for t,f in GEN.items(): go(t,own(f)[:4000],reps=200)
