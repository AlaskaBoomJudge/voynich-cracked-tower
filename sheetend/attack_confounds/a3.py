from base import *
print("== 11 page fullness and the rate"); rng=np.random.default_rng(4)
T=toks(); 
def info(n):
    L=PG[n]; w=sum(len(l[0]) for l in L); return dict(lines=len(L),words=w,wpl=w/len(L),paras=sum(bool(l[1]) for l in L),lpp=len(L)/max(1,sum(bool(l[1]) for l in L)),ainshare=sum(len(F["ain"](x)) for l in L for x in l[0])/w)
def rk(a): return np.argsort(np.argsort(a)).astype(float)
for g in "SMP":
    N=sorted({t["page"] for t in T if t["g"]==g},key=lambda n:(lf(n),n)); y=np.array([np.mean([t["x"] for t in T if t["page"]==n]) for n in N]); I=[info(n) for n in N]
    if g!="P": print(g,[(n,round(v,2),i["lines"],i["paras"],round(i["ainshare"],2)) for n,v,i in zip(N,y,I)])
    for k in I[0]:
        x=np.array([i[k] for i in I]); c=np.corrcoef(rk(x),rk(y))[0,1]; q=np.array([np.corrcoef(rk(x),rng.permutation(rk(y)))[0,1] for _ in range(5000)]); print(f"  {g} rate v {k}: rank corr {c:+.2f} p both ways {(1+(abs(q)>=abs(c)).sum())/5001:.4f}")
for k in("lines","words","wpl","paras","lpp","ainshare"):
    C={n:info(n)[k] for n in {t["page"] for t in T}}; show("minus "+k,T,resid(T,lambda t:[C[t["page"]]]))
U=toks(gs="S"); C={n:info(n) for n in {t["page"] for t in U}}; show("stars minus lines",U,resid(U,lambda t:[C[t["page"]]["lines"]])); show("stars minus lines per paragraph",U,resid(U,lambda t:[C[t["page"]]["lpp"]]))
