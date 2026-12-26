"""How many spaces should fall below what readers can see? A smooth curve is fitted to the clearly visible gaps only and continued to the left."""
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from shift import *
from scipy import stats,optimize as op
T0=.45; CUT=.35
def fit(g,kind):
    g=np.asarray(g); g=g[(g>T0)&(g<2.2)]
    if kind=="normal": F=lambda t:stats.norm(t[0],np.exp(t[1])); s=[g.mean(),np.log(g.std())]
    if kind=="gamma": F=lambda t:stats.gamma(np.exp(t[0]),scale=np.exp(t[1])); s=[np.log(9),np.log(g.mean()/9)]
    if kind=="lognormal": F=lambda t:stats.lognorm(np.exp(t[1]),scale=np.exp(t[0])); s=[np.log(g).mean(),np.log(np.log(g).std())]
    r=op.minimize(lambda t:-(F(t).logpdf(g).sum()-len(g)*F(t).logsf(T0)),s,method="Nelder-Mead"); f=F(r.x); x=np.linspace(0,CUT,200)[1:]; w=f.pdf(x); return f.cdf(CUT),(x*w).sum()/w.sum()
S=[d for d in J if d["cut"]]; mid=[d for d in S if not d["last"]]; end=[d for d in S if d["last"]]
seen=(1.59,6.6); print("seen joined after y/n: middle 1.59%, end 6.6% (same lines)")
def bs(V,kind,n=150):
    by=defaultdict(list); [by[d["p"]].append(d["g"]) for d in V]; pp=list(by.values()); return np.percentile([100*fit(np.concatenate([pp[i] for i in rng.integers(0,len(pp),len(pp))]),kind)[0] for _ in range(n)],[2.5,97.5]).round(1)
for k in("normal","gamma","lognormal"):
    m=fit([d["g"] for d in mid],k);e=fit([d["g"] for d in end],k); print(f"{k:10s} expected below {CUT}: middle {100*m[0]:.1f}% {bs(mid,k)}, end {100*e[0]:.1f}% {bs(end,k)}; mean size of those {m[1]:.2f}, {e[1]:.2f}")
C,E=pickle.load(open("squeeze/checked.pkl","rb")); print("checked places, share below .35 / .45:",{g:(len(v),np.mean(np.array(v)<.35).round(2),np.mean(np.array(v)<.45).round(2)) for g in("a","d","d2","c","b") for v in[[d["g"] for d in C if d["grp"]==g]]})
# by length of the last word, all left signs for the curve, text-wide joined share after y/n
L=[(p,words(t)) for p,v in loci("data/raw/zl/ZL3b-n.txt").items() for _,t in v]; cj=[Counter(),Counter()];cw=[Counter(),Counter()]
for p,W in L:
    n=len(W)
    for q,(w,_,x,y) in enumerate(W):
        l=q==n-1
        if q==0 or (not l and (x=="|" or y=="|")): continue
        k=inner(w)
        if k is not None: cj[l][min(len(w)-k-1,5)]+=1
        elif W[q-1][0][-1:] in("y","n") and x!="|": cw[l][min(len(w),5)]+=1
print("length of the piece | middle: joined seen %, expected | end: joined seen %, expected (normal, gamma)")
for k in range(1,6):
    r=[]
    for l,f in((0,lambda d:d["q"]<d["n"]-3),(1,lambda d:d["q"]==d["n"]-2)):
        g=[d["g"] for d in SP if f(d) and min(len(A[d["li"]]["W"][d["q"]+1][0]),5)==k]; r.append((round(100*cj[l][k]/(cj[l][k]+cw[l][k]),1),cj[l][k],[round(100*fit(g,z)[0],1) for z in("normal","gamma")],len(g)))
    print("  ",k,r)
