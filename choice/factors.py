"""Step 2. python factors.py SRC SET  (SET = clean|soft)"""
from base import *
import time,json
from collections import defaultdict
src,kind=sys.argv[1:3]; NS,NO=(10,20) if (src,kind)==("ZL","clean") else (3,6)
P=build(src); R,F=feats(P,soft=kind=="soft",pairs=True); FA=list(F); t0=time.time()
g0=np.array([str(sheet(P[r[0]][0])) for r in R]); S=np.array([ST.index(r[2]) for r in R]); W0=np.array([r[3] for r in R]); C=np.array([r[5] for r in R]); pid0=np.array([r[0] for r in R])
base=C if kind=="clean" else np.ones(len(R),bool)
out={}
for q in ("WHETHER","WHICH"):
    m=base&((S>0) if q=="WHICH" else True); idx=np.flatnonzero(m); X={f:mat([F[f][i] for i in idx])[0] for f in FA}; Y=(S[m]-1) if q=="WHICH" else (S[m]>0).astype(int); K=6 if q=="WHICH" else 2; W=W0[m]; g=g0[m]; u=np.unique(g); N=W.sum()
    print(f"\n{src} {kind} {q}: weight {N:.0f}, sheets {len(u)}",flush=True)
    lines_=None
    def run(sets,split,seed):
        r=np.random.default_rng(seed); f=dict(zip(u,r.permutation(len(u))%5)); f=np.array([f[x] for x in g]); o=np.zeros((len(sets),len(Y)))
        for k in range(5):
            a=f!=k
            for j,s in enumerate(sets):
                XX=np.hstack([X[x] for x in s]) if s else np.zeros((len(Y),0)); th,_=fitcv(XX[a],Y[a],W[a],g[a],K,np.random.default_rng(seed*7+k)); o[j,~a]=-np.log2(prob(th,XX[~a],K)[np.arange((~a).sum()),Y[~a]])
        return o
    sets=[()]+[(f,) for f in FAC]+[tuple(FAC)]+[tuple(x for x in FAC if x!=f) for f in FAC]+[tuple(FA)]
    T=np.mean([run(sets,0,s) for s in range(NS)],0)*W; print(f"  [{time.time()-t0:.0f}s]",flush=True)
    O=defaultdict(list)
    for o in range(NO):
        p=np.random.default_rng(500+o).permutation(len(FAC)); ss=[tuple(FAC[i] for i in p[:k]) for k in range(len(FAC)+1)]; Q=run(ss,0,900+o)*W
        for k,i in enumerate(p): O[FAC[i]].append(Q[k]-Q[k+1])
    SH=np.array([[ (v*(g==x)).sum() for x in u] for v in T]); NW=np.array([W[g==x].sum() for x in u]); B=np.random.default_rng(3).integers(len(u),size=(2000,len(u)))
    def ci(v): b=v[B].sum(1)/NW[B].sum(1); return v.sum()/N,*np.percentile(b,[2.5,97.5])
    n=len(FAC); fm=lambda v:"%+.3f [%+.3f, %+.3f]"%ci(v)
    print("  bits per item: shares only %.3f [%.3f, %.3f]"%ci(SH[0])," all factors %.3f [%.3f, %.3f]"%ci(SH[n+1])," + pairs %.3f [%.3f, %.3f]"%ci(SH[-1]))
    print("  saved by all factors",fm(SH[0]-SH[n+1]),"| with pairs",fm(SH[0]-SH[-1]))
    for i,f in enumerate(FAC):
        al=SH[0]-SH[1+i]; dr=SH[n+2+i]-SH[n+1]; ov=np.mean(O[f],0); ov=np.array([ov[g==x].sum() for x in u]); c1,c2,c3=ci(al),ci(ov),ci(dr); yes=c1[1]>0 and c2[1]>0 and c3[0]>.01
        print(f"  {f:22s} alone {fm(al)} | fair order {fm(ov)} | lost if taken away {fm(dr)} {'COUNTS' if yes else ''}")
        out[f"{q}|{f}"]=[c1,c2,c3]
    out[q]=[ci(SH[0]),ci(SH[n+1]),ci(SH[-1])]
    for x in "123":
        h=np.array([META[P[i][0]]["H"]==x for i in pid0[m]]); print(f"  scribe {x}: shares {T[0][h].sum()/W[h].sum():.3f} -> all {T[n+1][h].sum()/W[h].sum():.3f} ({W[h].sum():.0f})")
    print(f"  [{time.time()-t0:.0f}s]",flush=True)
json.dump(out,open(f"choice/factors_{src}_{kind}.json","w"))
