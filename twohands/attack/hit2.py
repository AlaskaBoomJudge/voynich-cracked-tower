"""Second round: is spacing really able to explain the step? clump test false alarms, no-B test, booklet power, blind sorters against the measures, box check control."""
import sys; sys.path[:0]=["twohands","twohands/attack"]
import run as T; from hit import *; import hit
from scipy.stats import rankdata
pr=lambda *a:print(*a,flush=True)
S=PS[CP]
# spacing by whole lines: median over the words of a line
def linegap(v):
    o=np.full(len(v),np.nan); k=CP*1000+line.astype(int)
    for q in np.unique(k): j=k==q; w=v[j]; w=w[np.isfinite(w)&(w>15)&(w<50)]; o[j]=np.median(w) if len(w) else np.nan
    return o
LD,LU=linegap(dn),linegap(up); LM=np.nanmean(np.c_[LD,LU],1); spT=np.array([T.crowd(p) for p in pages]); sp3=np.array([np.nanmedian(LM[CP==i]) for i in range(len(pages))]); SP={"box step (mine)":sp,"box step (theirs)":spT,"line step (mine)":sp3}
def ortho(o,q): return o
def spacing(tag,X,PM):
    pr(f"\n--- {tag}: B-A step {X[Y].mean()-X[~Y].mean():+.2f}")
    for n,s in SP.items():
        Q=np.array([s[PS==i].mean() for i in range(NS)]); q=Q[Y].mean()-Q[~Y].mean(); g=np.random.default_rng(1); z=[]
        for _ in range(3000):
            i,j=g.choice(IA,23),g.choice(IB,8); b=np.polyfit(Q[i],X[i],1); r=X-np.polyval(b,Q); z.append((r[j].mean()-r[i].mean())/(X[Y].mean()-X[~Y].mean()))
        b=np.polyfit(Q[~Y],X[~Y],1); r=X-np.polyval(b,Q); e=(r[Y].mean()-r[~Y].mean())/(X[Y].mean()-X[~Y].mean())
        pr(f"  {n}: A {Q[~Y].min():.1f}-{Q[~Y].max():.1f}, B {Q[Y].min():.1f}-{Q[Y].max():.1f}; both in one fit:",anc(X,Q[:,None],0),f"; slope from A only and carried on: {100*e:.0f}% of the step left (95% {100*np.quantile(z,.025):.0f} to {100*np.quantile(z,.975):.0f})")
        for w in((30,36),(32,36),(33,37)):
            m=(s>=w[0])&(s<=w[1]); a=m&~Y[PS]; bb=m&Y[PS]
            if len(set(PS[bb]))<3 or len(set(PS[a]))<3: continue
            sa=[(PM[a&(PS==i)].mean(),s[a&(PS==i)].mean()) for i in set(PS[a])]; sb=[(PM[bb&(PS==i)].mean(),s[bb&(PS==i)].mean()) for i in set(PS[bb])]; v=np.array(sa+sb); y=np.r_[np.zeros(len(sa),bool),np.ones(len(sb),bool)]; f=lambda y:v[y,0].mean()-v[~y,0].mean(); full=np.mean([PM[PS==i].mean() for i in IB])-np.mean([PM[PS==i].mean() for i in IA]); g=np.random.default_rng(2); zz=[f(g.permutation(y)) for _ in range(4000)]
            pr(f"     pages at {w[0]}-{w[1]} px: A {a.sum()} pages/{len(sa)} sheets, B {bb.sum()}/{len(sb)}; spacing differs by {v[y,1].mean()-v[~y,1].mean():+.1f} px ({100*(v[y,1].mean()-v[~y,1].mean())/q:.0f}% of the usual gap) but letters by {100*f(y)/full:.0f}% of the full step; sheet shuffle p {(1+sum(t>=f(y) for t in zz))/4001:.4f}")
if __name__=="__main__":
    out={}
    for src in("OWN","LET"):
        nm,R=clean(src); X=score(R,Y); ws=wordscore(R); PM=np.array([ws[CP==i].mean() for i in range(len(pages))]); out[src]=X; spacing(src,X,PM); st=np.array([ws[S==i].mean() for i in range(NS)]); st=st[Y].mean()-st[~Y].mean(); L3=np.array([sp3[PS==i].mean() for i in range(NS)]); gx=L3[Y].mean()-L3[~Y].mean()
        a=~np.isnan(LD)&~np.isnan(LU); r=np.corrcoef(LD[a]-sp3[CP][a],LU[a]-sp3[CP][a])[0,1]
        for k,x in(("line step below",LD),("line step above",LU),("mean",LM)): q=inside(ws,x,CP,S); e=sorted((q[1]*gx/st*100,q[2]*gx/st*100)); pr(f"  inside a page, {k}: spacing gives {100*q[0]*gx/st:.0f}% of the step (95% {e[0]:.0f} to {e[1]:.0f}); spread {q[3]:.1f} px")
        ok=np.isfinite(R); 
    pr("  spacing above and below one line, page mean out, agree r %.2f"%r)
    # original score with page properties removed inside sheets
    Rr,N=T.read("half"); c=Counter(r["word"] for r in {(r["page"],r["box"]):r for r in Rr}.values()); w=[x for x,_ in c.most_common()]; _,a,b=T.halves(Rr,N,w[::2],w[1::2]); a,b=T.unit(a,b); X0=(T.told(a,b,Y)+T.told(b,a,Y))/2; pr("\noriginal score rebuilt: ranking",round(T.auc(X0,Y),2))
    pr(" agreement of the three scores over sheets inside A (r): OWN-LET %.2f, OWN-original %.2f, LET-original %.2f; inside B %.2f %.2f %.2f"%tuple(np.corrcoef(p[m],q[m])[0,1] for m in(~Y,Y) for p,q in((out["OWN"],out["LET"]),(out["OWN"],X0),(out["LET"],X0))))
    Q=np.array([spT[PS==i].mean() for i in range(NS)]); Qm=np.array([sp[PS==i].mean() for i in range(NS)]); Ql=np.array([sp3[PS==i].mean() for i in range(NS)])
    pr(" original score, spacing by",*[f"| {n}: one fit {anc(X0,q[:,None],0)}; A-only slope leaves {(lambda r:r[Y].mean()-r[~Y].mean())(X0-np.polyval(np.polyfit(q[~Y],X0[~Y],1),q)):+.2f} of {X0[Y].mean()-X0[~Y].mean():+.2f}" for n,q in(("theirs",Q),("mine box",Qm),("mine line",Ql))])
    # inside A, many word splits, their score: how firm is the -0.59?
    g=np.random.default_rng(1); z=[]
    for _ in range(30): v=list(g.permutation(w)); _,p,q=T.halves(Rr,N,v[::2],v[1::2]); p,q=T.unit(p,q); x=(T.told(p,q,Y)+T.told(q,p,Y))/2; r_=x-np.polyval(np.polyfit(Q[~Y],x[~Y],1),Q); z.append((spearmanr(Q[~Y],x[~Y])[0],(r_[Y].mean()-r_[~Y].mean())/(x[Y].mean()-x[~Y].mean()),T.auc(x,Y)))
    z=np.array(z); pr(" 30 other word splits of the original: rho spacing-score inside A median %.2f (%.2f to %.2f); share of step left by A-only slope median %.2f (%.2f to %.2f); ranking %.2f"%(np.median(z[:,0]),z[:,0].min(),z[:,0].max(),np.median(z[:,1]),z[:,1].min(),z[:,1].max(),np.median(z[:,2])))
    # clumps
    pr("\n=== clumps, own test: two-clump score on one direction, against slides of three forms")
    def tst(a,b,forms=("even","normal","skew"),n=400,seed=1):
        g=np.random.default_rng(seed); B=T.Book(a,b); n_=a.shape[0]; f={"even":lambda:np.linspace(0,1,n_),"normal":lambda:g.normal(size=n_),"skew":lambda:g.gamma(2,size=n_)}; v=T.lr2(b@T.pc(a)); o={}
        for k in forms:
            z=[]
            for _ in range(n): x,y=B.make(g,g.permutation(f[k]())); z.append(T.lr2(y@T.pc(x)))
            o[k]=(np.array(z),(1+sum(q>=v for q in z))/(n+1))
        return v,o
    for t,p,q in(("half1 to 2",a,b),("half2 to 1",b,a)):
        v,o=tst(p,q); c=np.quantile(o["even"][0],.95); pr(f"  original measures {t}: score {v:.1f}; p even slide {o['even'][1]:.3f}, normal {o['normal'][1]:.3f}, skewed {o['skew'][1]:.3f}; false 'two clumps' at the original cut with one smooth normal group {np.mean(o['normal'][0]>=c):.2f}, skewed {np.mean(o['skew'][0]>=c):.2f}")
        v2,o2=tst(p[~Y],q[~Y],("even",)); pr(f"     scribe-1 A sheets alone: score {v2:.1f}, p {o2['even'][1]:.3f}"); z=[tst(np.delete(p,i,0),np.delete(q,i,0),("even",),200)[1]["even"][1] for i in IB]; pr("     leaving out one B sheet at a time, p:",*[f"{K[i]} {x:.3f}" for i,x in zip(IB,z)])
    for src in("OWN","LET"):
        nm,R=clean(src); g=np.random.default_rng(8); z=[]
        for s_ in range(10): h,p,q,_=pair(R,g); z+=[[tst(p,q,("even",),200,s_)[1]["even"][1],tst(q,p,("even",),200,s_)[1]["even"][1]]]
        pr(f"  {src}: 10 word splits both ways, p median {np.median(z):.2f}, share under .05 {np.mean(np.array(z)<=.05):.2f}")
    # booklets
    pr("\n=== same booklet: planted pull, power"); mx=np.isin(BK,list("DEFG"))
    ways=1
    for t in(Y,~Y): n=Counter(BK[mx&t]); ways*=math.factorial(sum(n.values()))/np.prod([math.factorial(v) for v in n.values()])
    pr("  different ways to deal the booklets:",int(ways),"; A sheets per booklet",dict(Counter(BK[mx&~Y])),"B",dict(Counter(BK[mx&Y])))
    def bt(a,b,g,n=300):
        d=np.array([[(a[i]-a[j])@(b[i]-b[j]) for j in IB if mx[j]] for i in IA if mx[i]]); ba,bb=BK[mx&~Y],BK[mx&Y]; f=lambda p,q:(lambda s:d[~s].mean()-d[s].mean())(p[:,None]==q); v=f(ba,bb); return v,(1+sum(f(g.permutation(ba),g.permutation(bb))>=v for _ in range(n)))/(n+1)
    sets={"original":(a,b)}; 
    for src in("OWN","LET"): sets[src]=pair(clean(src)[1],np.random.default_rng(3))[1:3]
    for t,(p,q) in sets.items():
        g=np.random.default_rng(4); v,pp=bt(p,q,g,3000); o=[]
        for f in(.25,.5,.75):
            hits=[]
            for _ in range(60):
                bk=BK.copy()
                P,Q_=p.copy(),q.copy()
                for u in(Y,~Y): j=np.nonzero(mx&u)[0]; k=g.permutation(j); P[j],Q_[j]=p[k],q[k]     # real link broken, then planted
                for i in IA:
                    if mx[i]: j=[l for l in IB if BK[l]==BK[i]]; m=[l for l in IB if mx[l]]; P0=(P[j].mean(0)+Q_[j].mean(0))/2-(P[m].mean(0)+Q_[m].mean(0))/2; P[i]=P[i]+f*P0; Q_[i]=Q_[i]+f*P0
                hits.append(bt(P,Q_,g,200)[1]<=.05)
            o.append(np.mean(hits))
        pr(f"  {t}: pull {v:+.1f}, p {pp:.3f}; found if A sheets go 25/50/75% of the way with their booklet's own B: {o[0]:.2f}/{o[1]:.2f}/{o[2]:.2f}")
    # labels 2 v 5
    for t,(p,q) in sets.items(): H=np.array([s["H"] for s in SH]); d2=lambda i,j:(p[i].mean(0)-p[j].mean(0))@(q[i].mean(0)-q[j].mean(0)); i2,i5=np.nonzero(H=="2")[0],np.nonzero(H=="5")[0]; al=np.r_[i2,i5]; from itertools import combinations as cb; v=d2(i2,i5); r=sum(d2(np.setdiff1d(al,c_),np.array(c_))>=v for c_ in cb(al,2)); pr(f"  {t}: label 2 against 5 distance {v:.1f}, A-B {d2(IA,IB):.1f}; rank {r} of 21 (best possible p .048)")
    # blind sorters against measures inside A
    key=json.load(open("twohands/key.json")); vote={v["sheet"]:(int(s[1:]) in(5,6,7,10,11,14,15,16,17,19,20))+(int(s[1:]) in(5,6,7,10,11,14,16,17,19,20)) for s,v in key.items()}; j=np.array([i for i in IA if K[i] in vote]); vv=np.array([vote[K[i]] for i in j]); pr("\n=== blind votes inside the 15 A sheets, rank link with:",*[f"{n} {spearmanr(vv,x[j])[0]:+.2f} (p {spearmanr(vv,x[j])[1]:.3f});" for n,x in(("spacing theirs",Q),("spacing mine",Qm),("line step mine",Ql),("score OWN",out["OWN"]),("score LET",out["LET"]),("original score",X0))])
