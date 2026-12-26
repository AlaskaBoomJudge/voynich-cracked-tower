from base import *
rng=np.random.default_rng(9)
print("== 17 the -ain ~ ch/sh link")
def R(k,g,odd=None,src=PG,flt=None):
    U=toks(F[k],g,src);U=[t for t in U if (odd is None or t["line"]%2==odd) and (flt is None or flt(t))]; r=resid(U); return {p["name"]:p["R"]/p["n"] for p in pages(U,r)}
for g in "SMP":
    N=sorted({t["page"] for t in toks(gs=g)}); v=lambda d:np.array([d.get(n,0.) for n in N]); x=v(R("ain",g)); L=np.array([sum(len(l[0]) for l in PG[n]) for n in N],float); s=[META[n]["B"]+META[n]["Q"] for n in N]
    def pr(a,b,lab):
        c=np.corrcoef(a,b)[0,1];q=[np.corrcoef(a,rng.permutation(b))[0,1] for _ in range(5000)];print(f"  {g} {lab}: {c:+.2f} p {(1+(abs(np.array(q))>=abs(c)).sum())/5001:.4f}")
    y=v(R("ch/sh",g)); pr(x,y,"pages"); pr(v(R("ain",g,0)),v(R("ch/sh",g,1)),"-ain even lines, ch/sh odd lines"); pr(v(R("ain",g,1)),v(R("ch/sh",g,0)),"-ain odd, ch/sh even")
    pr(x,v(R("ch/sh",g,flt=lambda t:t["w"][0] in "CS")),"word-first ch/sh only"); pr(x,v(R("ch/sh",g,flt=lambda t:t["w"][0] not in "CS")),"ch/sh inside words only")
    ry=lambda a:a-np.polyval(np.polyfit(L,a,1),L); pr(ry(x),ry(y),"words on page held fixed")
    d=lambda a:a-np.array([a[[i for i in range(len(s)) if s[i]==k]].mean() for k in s]); pr(d(x),d(y),"inside sheets (sheet mean off; p rough)")
    # inside pages, by line
    A=defaultdict(lambda:[0.,0.]);B=defaultdict(lambda:[0.,0.])
    for D,k in((A,"ain"),(B,"ch/sh")):
        U=toks(F[k],g);r=resid(U)
        for t,z in zip(U,r): D[t["page"],t["line"]][0]+=z;D[t["page"],t["line"]][1]+=1
    K=[k for k in A if k in B];a=np.array([A[k][0]/A[k][1] for k in K]);b=np.array([B[k][0]/B[k][1] for k in K]);pg=np.array([k[0] for k in K])
    for n in set(pg): a[pg==n]-=a[pg==n].mean();b[pg==n]-=b[pg==n].mean()
    q=[]
    for _ in range(3000):
        w=b.copy()
        for n in set(pg): I=np.where(pg==n)[0];w[I]=b[I][rng.permutation(len(I))]
        q.append(np.corrcoef(a,w)[0,1])
    c=np.corrcoef(a,b)[0,1];print(f"  {g} line by line inside pages: {c:+.3f} p {(1+(abs(np.array(q))>=abs(c)).sum())/3001:.3f}")
print("the reverse: ch/sh with -ain taken out (page level), placebo not run")
for g in("PMS","S","M"):
    U=toks(F["ch/sh"],g);a=R("ain",g);show("ch/sh minus -ain "+g,U,resid(U,lambda t:[a.get(t["page"],0)]))
