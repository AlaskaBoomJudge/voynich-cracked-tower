"""Is the shuffle a valid no-effect case? Slide first signs round by 0..7 lines inside runs of 8 (keeps the habit of not repeating the first sign) and read key2's own statistic; also position-in-run keys (table changes every line in a fixed cycle)"""
from load import *
from keypow import prep,mats,scores,test
print("tie first sign x word (seen>=8), slide by s lines, z against the shuffles; only full runs of 8")
for t,f in(("ZL",ZL),("IT",IT)):
    for h in("1","2","3","23"):
        L,G=prep(voy(f,h)); c=Counter(G); k=[i for i in range(len(L)) if c[G[i]]>=4]; L=[L[i] for i in k]; G=G[k]; Ms=mats(L)[:1]; fs,nf=codes([l[0][0] for l in L]); F=np.eye(nf)[fs]; n=len(L)
        N=np.array([scores(F[shuf(G,n)],Ms)[0] for _ in range(400)]); st={g:np.flatnonzero(G==g) for g in set(G)}; r=[]
        for s in range(8):
            q=np.arange(n)
            for g,I in st.items(): q[I]=np.roll(I,s)
            r.append((scores(F[q],Ms)[0]-N.mean())/N.std())
        print(t,h,n,"slides 0..7:"," ".join(f"{x:.1f}" for x in r),flush=True)
print("cycle key: words against (line number in paragraph) mod k, line numbers shuffled in runs of 8: Voynich, then practice with 5 word tables used in turn (mod k known)")
def num(P):
    Q=[]
    for p in P:
        q=[];i=0
        for l in p: i=0 if l[1] else i+1; q.append(([(i,)]+[*l[0][1:]],)+tuple(l[1:]))
        Q.append(q)
    return Q
for h in("1","23"):
    P=num(voy(ZL,h)); L,G=prep(P); Ms=mats(L)[:1]; print(h,"Voynich, k=2..10:"," ".join(f"{test(L,G,lambda l:l[0][0]%k,150,Ms)[0]:.1f}" for k in range(2,11)))
    kinds=[w for w,_ in Counter(x for l in L for x in l[1:]).most_common()]
    for k in(2,5,10):
        for sg in(1,.5):
            r=[]
            for _ in range(8):
                tab=[]
                for _ in range(k):
                    m={}
                    for i in range(0,len(kinds),40): b=kinds[i:i+40]; m.update(zip(b,[b[j] for j in rng.permutation(len(b))]))
                    tab.append(m)
                sh=rng.permutation(len(L)); o=[l[:2]+[tab[l[0][0]%k][x] if rng.random()<sg else x for x in L[j][2:]] for l,j in zip(L,sh)]; r.append(test(o,G,lambda l:l[0][0]%k,60,mats(o)[:1])[0])
            print("  planted",k,"tables, strength",sg,"median %.1f min %.1f"%(np.median(r),min(r)),flush=True)
