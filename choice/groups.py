"""Added after the first factor table: factors that overlap hide each other when one is taken away, so take away whole groups. Also what the sign above does, in plain counts."""
from base import *
P=build(sys.argv[1]); R,F=feats(P,pairs=True); S=np.array([ST.index(r[2]) for r in R]); C=np.array([r[5] for r in R]); g0=np.array([str(sheet(P[r[0]][0])) for r in R])
G={"the word itself":["next sign","next two signs","rest of word"],"the line above":["line above: sign","words above"],"hand, style, picture, page":["scribe","style","picture kind","page so far"],"place and rest of line":["line number","line length","second word"],"two above and last word above":["two above: sign","line above: last word"]}
for q in ("WHETHER","WHICH"):
    m=C&((S>0) if q=="WHICH" else True); idx=np.flatnonzero(m); X={f:mat([F[f][i] for i in idx])[0] for f in FAC}; Y=S[m]-1 if q=="WHICH" else (S[m]>0)*1; K=6 if q=="WHICH" else 2; g=g0[m]; u=np.unique(g); W=np.ones(len(Y))
    sets=[[]]+[v for v in G.values()]+[FAC]+[[x for x in FAC if x not in v] for v in G.values()]; T=np.zeros((len(sets),len(Y)))
    for sd in range(4):
        f=dict(zip(u,np.random.default_rng(sd).permutation(len(u))%5)); f=np.array([f[x] for x in g])
        for k in range(5):
            a=f!=k
            for j,s in enumerate(sets):
                XX=np.hstack([X[x] for x in s]) if s else np.zeros((len(Y),0)); th,_=fitcv(XX[a],Y[a],W[a],g[a],K,np.random.default_rng(k)); T[j,~a]-=np.log2(prob(th,XX[~a],K)[np.arange((~a).sum()),Y[~a]])/4
    A_=np.array([[v[g==x].sum() for x in u] for v in T]); nw=np.array([(g==x).sum() for x in u]); b=np.random.default_rng(1).integers(len(u),size=(2000,len(u)))
    ci=lambda v:"%+.3f [%+.3f, %+.3f]"%(v.sum()/nw.sum(),*np.percentile(v[b].sum(1)/nw[b].sum(1),[2.5,97.5]))
    print(sys.argv[1],"clean",q,"shares",ci(A_[0]),"all",ci(A_[6]))
    for j,n in enumerate(G): print(f"   {n:32s} alone {ci(A_[0]-A_[1+j])} | lost if the group is taken away {ci(A_[7+j]-A_[6])}")
print("sign added (columns) when the line above starts with (rows); clean lines")
t=Counter()
for (pi,i,s,_,r1,c) in R:
    if c and i: t[P[pi][1][i-1]["w"][0][0],s]+=1
rows=[x for x in "ydstoqCSlpk"]; print("      "+"".join(f"{x:>5s}" for x in ST)+"   n")
for x in rows: n=sum(t[x,s] for s in ST); print("   "+x+"  "+"".join(f"{100*t[x,s]/max(n,1):5.0f}" for s in ST)+f"  {n}")
