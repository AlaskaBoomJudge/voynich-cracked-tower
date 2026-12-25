"""Latin verse given the Voynich's own number of signs, sign frequencies and sample size; and how well the found split names the true vowels."""
from lib import *
from practice import UN
VOW="aeiou"
def rec(L,g):  # agreement with vowels, best naming, frequency-free
    m=np.mean([(x in VOW)==(k>0) for x,k in zip(L,g)]);return max(m,1-m)
vt=lambda P:np.array([np.array(share(R.poisson(T).astype(float)))for T in P])
W={v:tab(pairs(voy(VO[0][1],v[-1])))[0] for v in("ZL1","ZL2","ZL3")}
for vn,VT in W.items():
    K,J=VT.shape;r,c,N=VT.sum(1),VT.sum(0),VT.sum()
    for n in("Vergil","Ovid","Macer","Aegidius"):
        T,A,B=tab(pairs(UN[n]))
        for mode in("one letter one sign","merged at random","merged within kind"):
            o=[];q=[]
            for _ in range(20):
                if mode[0]=="o":
                    i=R.permutation(K);j=R.permutation(J);S=T[np.ix_(i,j)];ea,eb=np.array(A)[i],np.array(B)[j]
                else:
                    def lab(L,k):
                        L=np.array(L);v=np.isin(L,list(VOW))
                        def m(x,k): p=R.permutation(len(x));g=np.empty(len(x),int);g[p[:k]]=range(k);g[p[k:]]=R.integers(0,k,len(x)-k);return g
                        if "random" in mode: g=m(L,k)
                        else: kv=min(v.sum(),round(k*.4));g=np.empty(len(L),int);g[v]=m(L[v],kv);g[~v]=kv+m(L[~v],k-kv)
                        s=R.permutation(k);return s[g]
                    a=lab(A,K);b=lab(B,J);S=np.eye(K)[a].T@T@np.eye(J)[b]
                Q=R.poisson(ipf(S/exp(S)*VT.sum(1)[:,None]*VT.sum(0)/N,r,c)).astype(float)
                x=test(Q,100);o.append(x+(mi(Q),))
                if mode[0]=="o": _,ga,gb=best(Q);q.append((rec(ea,ga),rec(eb,gb)))
            o=np.array(o);print(f"{vn} {n:9s}{mode:20s} tie {o[:,5].mean():.3f} share {o[:,0].mean():.2f} (null {o[:,1].mean():.2f}/{o[:,3].mean():.2f}) beats null p<.05: theirs {(o[:,2]<.05).mean():.2f} fair {(o[:,4]<.05).mean():.2f}"+(f" vowel agreement ends {np.mean(q,0)[0]:.2f} starts {np.mean(q,0)[1]:.2f}" if q else ""),flush=True)
