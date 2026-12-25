"""User's idea: rest of line generated from the WHOLE first word? Similarity of the first word (and, for comparison, the 2nd,3rd..) to the later words of its own line against
first words of the other lines in runs of 8 neighbouring lines (non-top). Core=first word also without its first sign."""
from load import *
from keypow import prep
from functools import lru_cache
@lru_cache(None)
def sim(a,b):
    if a==b: return 1.
    d=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        e=[i]
        for j,y in enumerate(b,1): e.append(min(d[j]+1,e[-1]+1,d[j-1]+(x!=y)))
        d=e
    return 1-d[-1]/max(len(a),len(b))
def run(L,G,src,lo,hi=99,K=2000,strip=0):
    # M[i,j]: similarity of source word of line i with target words of line j, same run
    n=len(L); by={}
    for i,g in enumerate(G): by.setdefault(g,[]).append(i)
    stats=("mean","best","near-copy share"); tot=np.zeros(3); mu=np.zeros(3); var=np.zeros(3); nn=0; off=np.zeros(3)
    for g,I in by.items():
        I=[i for i in I if len(L[i])>max(src,0)+1 and [x for k,x in enumerate(L[i]) if lo<=k<hi and k!=src]]
        m=len(I)
        if m<2: continue
        S=[L[i][src][strip:] or "-" for i in I]; T=[[x[strip:] or "-" for k,x in enumerate(L[i]) if lo<=k<hi and k!=src] for i in I]
        A=np.zeros((3,m,m))
        for a in range(m):
            for b in range(m):
                v=[sim(S[a],y) for y in T[b]]; A[:,a,b]=np.mean(v),max(v),np.mean([x>=.75 for x in v])
        d=np.trace(A,axis1=1,axis2=2); tot+=d; mu+=A.sum((1,2))/m; C=A-A.mean(1,keepdims=True)-A.mean(2,keepdims=True)+A.mean((1,2),keepdims=True); var+=(C**2).sum((1,2))/(m-1); nn+=m  # exact permutation mean and variance
    return tot/nn,mu/nn,(tot-mu)/np.sqrt(var)
if __name__=="__main__":
    f=lambda r:" ".join(f"{a:.4f}/{b:.4f} z{c:+.1f}" for a,b,c in zip(*r))
    print("own line / neighbouring lines' source word, z.  mean similarity | best | share of near copies(>=.75)")
    for t,ff in(("ZL",ZL),("IT",IT)):
        for h in("1","2","3"):
            L,G=prep(voy(ff,h)); print(t,h,len(L)); print("  first word -> 2nd",f(run(L,G,0,1,2))); print("  first word -> 3rd on",f(run(L,G,0,2))); print("  first word -> 3rd on, first signs cut",f(run(L,G,0,2,strip=1)))
            for k in(2,3,4,5): print(f"  first word -> word {k+1}",f(run(L,G,0,k,k+1)))
            print("  word 2 -> 4th on",f(run(L,G,1,3)));print("  word 3 -> 5th on",f(run(L,G,2,4)));print("  word 4 -> 6th on",f(run(L,G,3,5)));print("  word 4 -> word 1-2",f(run(L,G,3,0,2)),flush=True)
    print("practice: rest from another line of the same run; share q of later words are edited copies (one sign changed) of the first word")
    for h in("1","2","3"):
        L,G=prep(voy(ZL,h)); al="oaydkltCSrnie"
        for q in(0,.02,.05,.1,.2,.5):
            Z=[]
            for _ in range(5):
                p=shuf(G,len(L)); o=[]
                for l,j in zip(L,p):
                    r=[]
                    for x in L[j][2:]:
                        if rng.random()<q: y=list(l[0]); y[int(rng.integers(len(y)))]=al[int(rng.integers(len(al)))]; x="".join(y)
                        r.append(x)
                    o.append(l[:2]+r)
                Z.append(run(o,G,0,2)[2])
            print("  scribe",h,"q",q,"z",np.mean(Z,0).round(1),"min",np.min(Z,0).round(1),flush=True)
