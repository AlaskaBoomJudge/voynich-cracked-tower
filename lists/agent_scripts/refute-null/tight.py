"""same left word, same middle word: likeness of left word to the word 2, 3 and 4 on, minus the same measured against words standing at that distance after the same middle word elsewhere on the page (exact mean, no shuffling). Page bootstrap."""
from lib import *
u=units
F={"whole word":lambda w:w,"first2+last2":lambda w:u(w)[:2]+"."+u(w)[-2:],"first+last":lambda w:u(w)[0]+u(w)[-1],"nothing (page only)":lambda w:""}
for nm in ("ZL","IT","RF"):
    S=stretches(nm); pages=sorted({s.page for s in S}); pi={p:i for i,p in enumerate(pages)}
    for fn,f in F.items():
      for far in (3,4):
        G=collections.defaultdict(list)
        for s in S:
            for W in (s.w,s.w[::-1]):      # both directions
                for i in range(len(W)-far): G[s.page,W is s.w,f(W[i+1])].append((W[i],W[i+2],W[i+far]))
        A=np.zeros((len(pages),3))
        for (p,_,_),L in G.items():
            n=len(L)
            if n<2: continue
            for c in (1,2):
                K=np.array([[like(x[0],y[c]) for y in L] for x in L]); A[pi[p],c-1]+=np.trace(K)-(K.sum()-np.trace(K))/(n-1)
            A[pi[p],2]+=n
        W=np.random.default_rng(0).multinomial(len(pages),[1/len(pages)]*len(pages),size=4000); B=W@A; t=A.sum(0); e=lambda x,c:100*x[...,c]/x[...,2]
        print(f"{nm} given {fn:20s} n {int(t[2]):6d}  2 apart {fmt(e(t,0),e(B,0))}  {far} apart {fmt(e(t,1),e(B,1))}  difference {fmt(e(t,0)-e(t,1),e(B,0)-e(B,1))}",flush=True)
