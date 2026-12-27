"""Own analysis of pen angles. Angles unwrapped around 45 (range -45..135). Unit = sheet."""
import sys; sys.path.insert(0,"human/attack_pen_stats")
from common import *; from itertools import combinations; from scipy import stats
g=np.random.default_rng(7); W=lambda a:(a-45+90)%180-90+45
def pages(lim,n=4000): return [p for p in R if R[p] and p in I and R[p]["n"]>=n and I[p].get("H","-") in "12345" and R[p]["contrast"]>=lim]
ang={p:W(R[p]["angle"]) for p in R if R[p]}; S=lambda p:I[p]["Q"]+I[p]["B"]; H=lambda p:I[p]["H"]; K=lambda p:I[p].get("I","?")
leaf=lambda p:re.match(r"f(\d+)",p)[1]
def sheets(q,val=ang.get):
    s=defaultdict(list); [s[S(p)].append(val(p)) for p in q]; return s
def welch(a,b):
    r=stats.ttest_ind(a,b,equal_var=False); c=r.confidence_interval(); return "%+.1f [%+.1f, %+.1f] p=%.3f"%(np.mean(a)-np.mean(b),c.low,c.high,r.pvalue)
def shuf(a,b,w=None,strata=None,N=20000):
    """a,b: lists of page lists per sheet. page-weighted and sheet-weighted two-sided p; exact if few splits"""
    al=a+b; sm=np.array([sum(x) for x in al],float); ct=np.array([len(x) for x in al],float); m=sm/ct; na=len(a); n=len(al)
    if strata is None:
        if stats.binom.pmf(0,1,.5) and __import__("math").comb(n,na)<=200000: M=np.zeros((__import__("math").comb(n,na),n)); [M.__setitem__((i,list(c)),1) for i,c in enumerate(combinations(range(n),na))]
        else: M=np.array([g.permutation(n)<na for _ in range(N)],float)
    else:
        lab=np.arange(n)<na; st=np.array(strata); M=np.zeros((N,n))
        for i in range(N):
            for s in set(st): k=np.where(st==s)[0]; M[i,k]=g.permutation(lab[k])
    d1=(M@m)/M.sum(1)-((1-M)@m)/(1-M).sum(1); d2=(M@sm)/(M@ct)-((1-M)@sm)/((1-M)@ct); o1=m[:na].mean()-m[na:].mean(); o2=sm[:na].sum()/ct[:na].sum()-sm[na:].sum()/ct[na:].sum()
    return "shuffle p: sheets equal %.3f; pages equal (%+.1f) %.3f"%(np.mean(abs(d1)>=abs(o1)-1e-9),o2,np.mean(abs(d2)>=abs(o2)-1e-9))
G={"1 plants":lambda p:H(p)=="1" and K(p)=="H","1 plants, before f87":lambda p:H(p)=="1" and K(p)=="H" and int(leaf(p))<87,"1 plants, quires D-G":lambda p:H(p)=="1" and K(p)=="H" and I[p]["Q"] in "DEFG","2 plants":lambda p:H(p)=="2" and K(p)=="H","2 bathing":lambda p:H(p)=="2" and I[p]["Q"]=="M","2 all":lambda p:H(p)=="2","3 stars":lambda p:H(p)=="3" and I[p]["Q"]=="T","3 all":lambda p:H(p)=="3","1 all":lambda p:H(p)=="1"}
if __name__=="__main__":
    print("(1) COMPARISONS, sheet means, Welch t ranges")
    for lim in (1,1.15,1.25,1.3,1.4,1.5):
        P=pages(lim); print("\ncutoff",lim,len(P))
        for a,b in (("1 plants","2 plants"),("1 plants, before f87","2 plants"),("1 plants, quires D-G","2 plants"),("2 plants","2 bathing"),("2 all","3 all"),("2 bathing","3 stars"),("1 all","2 all"),("1 all","3 all")):
            x=sheets([p for p in P if G[a](p)]); y=sheets([p for p in P if G[b](p)]); X=list(x.values()); Y=list(y.values())
            if len(Y)<2: continue
            st=[k[0] for k in [*x,*y]] if "D-G" in a else None
            print(f"  {a} - {b}: {welch([np.mean(v) for v in X],[np.mean(v) for v in Y])}  ({len(X)} v {len(Y)} sheets)  {shuf(X,Y)}"+("  within-quire "+shuf(X,Y,strata=st,N=5000) if st else ""))
        q=[p for p in P if G["2 plants"](p)]; print("   label 2 plant sheet means",{k:(round(np.mean(v)),len(v)) for k,v in sheets(q).items()})
    P=pages(1.25); print("\nspread of sheet means:",{n:"%.1f (%d)"%(np.std([np.mean(v) for v in sheets([p for p in P if f(p)]).values()],ddof=1),len(sheets([p for p in P if f(p)]))) for n,f in G.items()})
    print("\n(1b) does 'redraw whole sheets' cover? Cut 4 or 5 label 1 plant sheets out of 23 as a fake label, true difference 0")
    for lim in (1.25,1.0):
        X=[np.array(v) for v in sheets([p for p in pages(lim) if G["1 plants"](p)]).values()]; 
        for k in (4,5):
            bad=t=0; N=600
            for _ in range(N):
                o=g.permutation(len(X)); A=[X[i] for i in o[k:]]; B=[X[i] for i in o[:k]]
                f=lambda L:np.array([(lambda j:np.concatenate([L[i] for i in j]).mean())(g.integers(0,len(L),len(L))) for _ in range(300)])
                lo,hi=np.percentile(f(A)-f(B),[2.5,97.5]); bad+=lo>0 or hi<0; t+=stats.ttest_ind([a.mean() for a in A],[b.mean() for b in B],equal_var=False).pvalue<.05
            print(f"  cutoff {lim}, {k} sheets: redraw range misses the truth {100*bad/N:.0f}% (should be 5), Welch {100*t/N:.0f}%")
    print("\n(2) POWER: random label 1 plant sheets play person two, shifted; share of tries found at p<.05")
    for lim in (1.25,1.0):
        for nm in ("1 plants","1 plants, before f87"):
            X=np.array([np.mean(v) for v in sheets([p for p in pages(lim) if G[nm](p)]).values()]); k=4 if lim>1 else 5; out=[]
            for d in (0,3,5,8,10,12,15):
                h=0
                for _ in range(1000):
                    o=g.permutation(len(X)); b=X[o[:k]]+d; a=X[o[k:]]; al=np.r_[a,b]; ob=abs(a.mean()-b.mean()); q=np.array([al[g.permutation(len(al))[:k]].sum() for _ in range(199)]); h+=(1+np.sum(abs((al.sum()-q)/(len(al)-k)-q/k)>=ob-1e-9))/200<=.05
                out.append(f"{d}:{100*h/1000:.0f}%")
            print(f"  cutoff {lim} {nm}, {k} against {len(X)-k} sheets  "," ".join(out))
