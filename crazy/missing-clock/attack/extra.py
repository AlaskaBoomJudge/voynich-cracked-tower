import sys; sys.path.insert(0,"crazy/missing-clock/attack"); sys.dont_write_bytecode=True
import miss2 as A, clock2 as C, miss as M, numpy as np, random, collections,re
# 28: where, and without the richest sheets
for s,c in(("ZL",1),("ZL",0),("IT",1)):
    D,d=C.data(s,c); x=[(a[0][0],a[3]) for a in d["raw"] if a[2]]; v=np.array([a for a,_ in x]); print(s,c,"28/56/84/112:",[(int((v==k-1).sum()),int((v==k).sum()),int((v==k+1).sum())) for k in(28,56,84,112)])
    if c:
        for drop in(None,"f103","f107","f113"):
            y=np.array([a for a,p in x if not(drop and p.startswith(drop))]); q=C.G(y); r=q.lp(np.bincount(y,minlength=q.M+1)[1:][None].astype(float))[0]; l=q.lab(); print("  without",drop,len(y),"count",int((y==28).sum()),"expected",round(q.n*q.p[27],1),{k:round(r[l.index(k)],2) for k in("total 28","x28","x14","x7")})
# repeats inside rings: share of words equal to the word m later
D,d=C.data("ZL",1)
for l in open(C.Z["ZL"],encoding="utf8"):
    m=re.match(r"<(f\w+\.\w+),.C.>\s*(.*)",l)
    if m:
        w=C.words(m[2],1); b=max([(sum(a==b for a,b in zip(w,w[p:]))/(len(w)-p),p) for p in range(2,len(w)*2//3)] or [(0,0)])
        if b[0]>.25: print("ring repeats",m[1],len(w),"period",b[1],round(b[0],2))
# holes per page uneven? against made books, not my simple fit
N4=lambda T,k:None
def hol(T):
    from scipy.stats import betabinom
    N=np.array([sum(len(l) for _,l in p["lines"]) for p in T]); S=[p["strat"] for p in T]; W=[x for p in T for _,l in p["lines"] for x in l]; o=[]
    for k in "ws":
        F=M.feats(W,k); X=M.counts(T,F,k); R=M.rates(X,N,S); e=R*N; v=((X-e)**2).sum(1)/(e*(1-R)).sum(1); nb=(e*(1-R)*N).sum(1)/(e*(1-R)).sum(1); K=(1/np.clip((v-1)/(nb-1),1e-4,.6)-1)[:,None]
        p0=betabinom.pmf(0,N[None],R*K,(1-R)*K); H=(X==0)-p0; h=H.sum(0)
        o+=[(h**2).sum()/(p0*(1-p0)).sum(), np.sign(1)*np.corrcoef(h[:-1],h[1:])[0,1], -np.log10(np.where(X==0,p0,1).min())]
    return np.array(o)
print("columns: words uneven, neighbour pages, sharpest hole; signs same (z,p) against 200 made books")
for h in "123":
    for s in("ZL","IT"):
        T=M.voy(s,h); pool=M.slots(T); c,_=M.tune(T,pool); r=random.Random(8); a=hol(T); Q=np.array([hol(M.fake(T,pool,c,r)) for _ in range(200)]); print(s,h,[(round(float(z),1),round(float(p),3)) for z,p in zip((a-Q.mean(0))/Q.std(0),((Q>=a).sum(0)+1)/201)],flush=True)
