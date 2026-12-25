"""Same score as match.py, better search: thousands of small starts, the best grown step by step, then swaps with annealing."""
from match import *
from multiprocessing import Pool
def sub(X,K):
    Y=object.__new__(S); Y.__dict__.update(X.__dict__); Y.names=X.names[:K]; Y.f=X.f[:K]; Y.sp=X.sp[:K]; Y.cnt=X.cnt[:K]; Y.C=[c[:K,:K] for c in X.C]; return Y
def value(Q,L,c):
    r=np.arange(len(c)); return sum((A*B[np.ix_(c,c)]).sum() for A,B in Q)+L[r,c].sum()
def anneal(Q,L,c,rng,steps,t0=6.,t1=.3):
    """move or swap one target word at a time"""
    c=c.copy(); K,M=L.shape; own=np.full(M,-1); own[c]=np.arange(K); best=(value(Q,L,c),c.copy()); cur=best[0]
    As=[(A,A.T.copy(),B,B.T.copy()) for A,B in Q]
    def dmove(i,j,c):  # change when only word i goes to j
        o=c[i]; d=L[i,j]-L[i,o]
        for A,At,B,Bt in As:
            x=(A[i]*(B[j,c]-B[o,c])); y=(At[i]*(Bt[j,c]-Bt[o,c])); d+=x.sum()-x[i]+y.sum()-y[i]+A[i,i]*(B[j,j]-B[o,o])
        return d
    pr=np.arange(1,K+1)**-.5; pr/=pr.sum(); I=rng.choice(K,steps,p=pr); U=rng.random(steps); lr=np.arange(M)
    J=np.clip((I*M/K+rng.normal(0,M*.35,steps)).astype(int),0,M-1)
    for s in range(steps):
        i,j=I[s],J[s]; o=c[i]
        if o==j: continue
        k=own[j]; T_=t0*(t1/t0)**(s/steps); d=dmove(i,j,c)
        if k>=0:
            c[i]=j; d+=dmove(k,o,c); c[i]=o
        if d>0 or U[s]<np.exp(d/T_):
            c[i]=j; own[j]=i; own[o]=k
            if k>=0: c[k]=o
            cur+=d
            if cur>best[0]+1e-9: best=(cur,c.copy())
    return best
def grow(c,T,G,K,M,rng,w=1.):
    """extend an assignment to more words, using the solved part as a soft start"""
    t,g=sub(T,K),sub(G,M); Q=terms(t,g); L=linear(t,g); P=np.zeros(L.shape); k=len(c); P[np.arange(k),c]=1; fr=np.setdiff1d(np.arange(M),c)
    if K>k:
        gr=sum(A@P@B.T+A.T@P@B for A,B in Q)+L; r,cc=LSA(-gr[k:][:,fr]); P[k+r,fr[cc]]=1
    c2,v=solve(Q,L,P,it=30); return v,c2,Q,L
def island(a):
    T,G,seed,n0,stages=a; rng=np.random.default_rng(seed); K,M=stages[0]; t,g=sub(T,K),sub(G,M); Q=terms(t,g); L=linear(t,g); pool=[]
    for s in range(n0):
        c,v=solve(Q,L,start(L,rng,rng.choice([1.,2.,4.])),it=30); pool.append((v,tuple(c)))
    pool=sorted(set(pool),reverse=True)[:6]; pool=[anneal(Q,L,np.array(c),rng,9000) for _,c in pool]; pool=sorted(pool,key=lambda z:-z[0])[:3]
    for K,M in stages[1:]:
        new=[]
        for _,c in pool: v,c2,Q,L=grow(np.array(c),T,G,K,M,rng); new.append(anneal(Q,L,c2,rng,9000,3.))
        pool=sorted(new,key=lambda z:-z[0])
    return float(pool[0][0]),pool[0][1]
def truth(T,G):
    ig={x:i for i,x in enumerate(G.names)}; c=np.array([ig.get(x,-1) for x in T.names]); sh=np.flatnonzero(c>=0); Q=terms(T,G); L=linear(T,G); q=[(A[np.ix_(sh,sh)],B) for A,B in Q]; return sh,lambda c_:value(q,L[sh],c_[sh]),c
def full(T,G,pool,seed=0,islands=16,n0=60,stages=((40,60),(80,130),(130,220))):
    T_,G_2=T,G; return sorted(pool.map(island,[(T_,G_2,seed*1000+s,n0,stages) for s in range(islands)],chunksize=1),key=lambda z:-z[0])
def agree(R,top=5):
    A=np.array([c for _,c in R[:top]]); return (A==A[0]).mean(0)
if __name__=="__main__":
    tg=target(38000); st=((40,60),(80,130),(130,220)); T=S(tg,130)
    with Pool(8) as p:
        for g in("others","pliny"):
            G=S(guideset(g),220); R=full(T,G,p); sh,f,c=truth(T,G); print(f"\nguide {g}: truth {f(c):.0f}; best found, on the same words {f(R[0][1]):.0f}; islands {[round(v) for v,_ in R[:8]]}\n  best island {report(T,G,R[0][1])}\n  all islands, right among 100 commonest: {[report(T,G,c)['exact'][100] for _,c in R]}",flush=True)
            print("   ",[(x,G.names[j]) for x,j in zip(T.names,R[0][1])][:45])
