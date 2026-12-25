"""Are the left-over words as ordinary as real inside words of the same first sign and length? And bounds on the share."""
import sys; sys.path.insert(0,"undo/attack")
from lib import *
for src in("ZL","IT"):
    R=recs(load(src)); L=Look(R); kn=lambda w,s:L(w,s)>0; sh=sorted({r["s"] for r in R},key=str)
    print("####",src,"known inside on other sheets: left-over words, against inside words with the same scribe, first sign and length (95% range by sheets)")
    C=defaultdict(list); [C[(r["H"],r["w"][0],min(len(r["w"]),8))].append(kn(r["w"],r["s"])) for r in R if r["z"]=="I"]; C={k:np.mean(v) for k,v in C.items() if len(v)>=5}
    for t,z,D in(("line-first, d s y t p","F",DF),("  before ch/sh","F",("C","S")),("  before a","F",("a",)),("  before o","F",("o",)),("paragraph-first, p t k f","T1",DT),("inside, d s y t p","I",DF),("inside, p t k f","I",DT)):
        q=[]
        for r in R:
            w=r["w"]; hit=w[0] in D if len(D)>3 else (w[0] in DF and w[1] in D)
            if r["z"]!=z or not hit or len(w)<3: continue
            k=(r["H"],w[1],min(len(w)-1,8))
            if k in C: q.append((r["s"],kn(w[1:],r["s"]),C[k],kn(w,r["s"]),len(w)))
        by=defaultdict(list); [by[a[0]].append(a[1]-a[2]) for a in q]; S=[np.array(v) for v in by.values()]; b=[np.concatenate([S[i] for i in rng.integers(len(S),size=len(S))]).mean()*100 for _ in range(500)]
        m=np.array([a[1:] for a in q],float).mean(0)
        print(f"  {t:28s} n {len(q):4d}  as written {100*m[2]:3.0f}%  left-over {100*m[0]:3.0f}%  ordinary {100*m[1]:3.0f}%  difference {100*(m[0]-m[1]):+5.1f} [{np.percentile(b,2.5):+.0f},{np.percentile(b,97.5):+.0f}]")
    T1=[len(r["w"]) for r in R if r["z"]=="T1"]; T1d=[len(r["w"])-1 for r in R if r["z"]=="T1" and r["w"][0] in DT]; print(f"  length: paragraph-first {np.mean(T1):.2f}, after the drop {np.mean(T1d):.2f}, inside {np.mean([len(r['w']) for r in R if r['z']=='I']):.2f}, line-first {np.mean([len(r['w']) for r in R if r['z']=='F']):.2f}")
    print("  SHARE of line-first words with an added sign: (a) surplus of d s y t p over inside [ (line-first - inside)/(100 - inside) ]; (b) unknown as written, known after; (c) all d s y t p words whose left-over is known; (d) add story fitted, d s y t p; (e) same with o")
    F=[r for r in R if r["z"]=="F"]; I=[r for r in R if r["z"]=="I"]
    def est(wt):
        f=lambda Q,g:sum(wt[r["s"]] for r in Q if g(r)); a=0;n=0
        for H in"123": X=[r for r in F if r["H"]==H]; Y=[r for r in I if r["H"]==H]; pf=f(X,lambda r:r["w"][0] in DF)/f(X,lambda r:1); pi=f(Y,lambda r:r["w"][0] in DF)/f(Y,lambda r:1); m=f(X,lambda r:1); a+=m*(pf-pi)/(1-pi); n+=m
        return a/n,f(F,lambda r:r["w"][0] in DF and not kn(r["w"],r["s"]) and kn(r["w"][1:],r["s"]))/n,f(F,lambda r:r["w"][0] in DF and kn(r["w"][1:],r["s"]))/n
    v=est({s:1 for s in sh}); B=[est(dict(zip(sh,rng.multinomial(len(sh),np.ones(len(sh))/len(sh))))) for _ in range(100)]; lo,hi=np.percentile(B,[2.5,97.5],axis=0)
    print("   "," ".join(f"({n}) {100*x:.0f}% [{100*l:.0f},{100*h:.0f}]" for n,x,l,h in zip("abc",v,lo,hi)),f"(d) {100*compare(R,DF)[2]:.0f}% (e) {100*compare(R,DF|{'o'})[2]:.0f}%",flush=True)
