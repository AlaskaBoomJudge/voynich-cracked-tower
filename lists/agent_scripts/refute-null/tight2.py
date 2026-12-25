"""as tight.py but comparison triples must come from OTHER lines (so the same token is never compared with itself)."""
import os; os.environ["OPENBLAS_NUM_THREADS"]="2"
from lib import *
u=units; from collections import Counter
F={"nothing (page only)":lambda w:"","first+last":lambda w:u(w)[0]+u(w)[-1],"first2+last2":lambda w:u(w)[:2]+"."+u(w)[-2:],"whole word":lambda w:w}
for nm in sys.argv[1:]:
    S=stretches(nm); pages=sorted({s.page for s in S}); pi={p:i for i,p in enumerate(pages)}; V,ix,KK=simmat([w for s in S for w in s.w])
    for fn,f in F.items():
      for far in (3,4):
        G=collections.defaultdict(list)
        for si,s in enumerate(S):
            for d,W in enumerate((s.w,s.w[::-1])):
                for i in range(len(W)-far): G[s.page,d,f(W[i+1])].append((ix[W[i]],ix[W[i+2]],ix[W[i+far]],s.n))
        A=np.zeros((len(pages),5))
        for (p,_,_),L in G.items():
            L=np.array(L); M=L[:,3][:,None]!=L[:,3][None]; n=M.sum(1); g=n>0
            if not g.any(): continue
            for c in (1,2):
                K=KK[np.ix_(L[:,0],L[:,c])].astype(float); K2=K.T; A[pi[p],c-1]+=(np.diag(K)-((K*M).sum(1)/np.maximum(n,1)+(K2*M).sum(1)/np.maximum(n,1))/2)[g].sum()
            A[pi[p],2]+=g.sum()
        W=np.random.default_rng(0).multinomial(len(pages),[1/len(pages)]*len(pages),size=4000); B=W@A; t=A.sum(0); e=lambda x,c:100*x[...,c]/x[...,2]
        print(f"{nm} given {fn:20s} n {int(t[2]):6d}  2 apart {fmt(e(t,0),e(B,0))}  {far} apart {fmt(e(t,1),e(B,1))}  difference {fmt(e(t,0)-e(t,1),e(B,0)-e(B,1))}",flush=True)
    # same subsets, but without fixing the middle: does the raw peak live there?
    for fn in ("first+last","first2+last2","whole word"):
        f=F[fn]; cnt=collections.defaultdict(set)
        for s in S:
            for i in range(1,len(s.w)-1): cnt[s.page,f(s.w[i])].add(s.n)
        for far in (3,4):
            G=collections.defaultdict(list)
            for s in S:
                for d,W in enumerate((s.w,s.w[::-1])):
                    for i in range(len(W)-far): G[s.page].append((ix[W[i]],ix[W[i+2]],ix[W[i+far]],s.n,len(cnt[s.page,f(W[i+1])])>1))
            A=np.zeros((len(pages),3))
            for p,L in G.items():
                L=np.array(L); g=L[:,4]==1; M=(L[:,3][:,None]!=L[:,3][None])[g]
                for c in (1,2): K=KK[np.ix_(L[g,0],L[:,c])]; A[pi[p],c-1]=(KK[L[g,0],L[g,c]]-(K*M).sum(1)/M.sum(1)).sum()
                A[pi[p],2]=g.sum()
            B=W@A if False else np.random.default_rng(0).multinomial(len(pages),[1/len(pages)]*len(pages),size=4000)@A; t=A.sum(0)
            print(f"   {nm} same cases ({fn} repeats on page) but middle NOT fixed: 2 apart {fmt(e(t,0),e(B,0))} {far} apart {fmt(e(t,1),e(B,1))} difference {fmt(e(t,0)-e(t,1),e(B,0)-e(B,1))}",flush=True)
