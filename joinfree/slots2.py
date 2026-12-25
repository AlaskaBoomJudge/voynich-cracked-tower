"""Exploratory follow-up to slots.py. (1) Does each variable keep its own memory when the two words are otherwise different (every OTHER variable compared, at most half the same, and not within 2 changes of each other)? (2) Do the counts act like numbers, i.e. when they differ, is one step commoner than luck?"""
from slots import *
def dist(a,b,c={}):
    if (a,b) in c: return c[a,b]
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    c[a,b]=p[-1]; return p[-1]
F={k:SL[k] for k in("tall sign","ch/sh","e count","i count","d inside","ending")}
def go(n,L,R=60):
    rng=np.random.default_rng(3); W=[w for x in L for w in x]; pos=np.array([0 if j==0 else 2 if j==len(x)-1 else 1 for x in L for j in range(len(x))]); ln=np.array([i for i,x in enumerate(L) for _ in x]); N=len(W); g=(np.arange(N)//250)*3+pos; o0=np.lexsort((g,))
    X=np.stack([np.unique([str(f(w)) for w in W],return_inverse=True)[1] for f in F.values()]); num=np.stack([[F[k](w) for w in W] for k in("e count","i count")])
    def sc(p):
        o=[]
        for k in(1,2,3):
            m=np.where(ln[:-k]==ln[k:])[0]; a,b=p[m],p[m+k]; far=np.array([dist(W[i],W[j])>2 for i,j in zip(a,b)]); a,b=a[far],b[far]; S=X[:,a]==X[:,b]; T=S.sum(0)
            for f in range(len(F)): z=(T-S[f])<=2; o.append(S[f][z].mean())
            for q in num: d=np.abs(q[p[m]]-q[p[m+k]]); o.append((d[d>0]==1).mean())
        return np.array(o)
    r=sc(np.arange(N)); Z=[]
    for _ in range(R): q=np.lexsort((rng.random(N),g)); p=np.arange(N); p[o0]=q; Z.append(sc(p))
    Z=np.array(Z); d=100*(r-Z.mean(0)); z=(r-Z.mean(0))/np.maximum(Z.std(0),1e-9); c=len(F)+2
    print(f"\n{n}   words that are otherwise different; likeness beyond luck in points (z), 1 / 2 / 3 words apart")
    for f,name in enumerate(list(F)+["e: one step, if different","i: one step, if different"]): print(f"  {name:28s}"+"  ".join(f"{d[f+k*c]:+5.1f} ({z[f+k*c]:+3.0f})" for k in range(3)),flush=True)
for n in("voynich_ZL_23","voynich_IT_23","voynich_ZL_1","seam_ZL_23_1","selfcopy_1","selfcopy_2"): go(n,rd("texts/"+n))
