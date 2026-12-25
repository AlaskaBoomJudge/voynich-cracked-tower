"""Power of inner2. RULE fixed here before the Voynich is scored with it: prose/look-alikes gave at most 3.5 in 26 pieces,
rhymed 5.7 to 19.7, unrhymed hexameters 0.5 to 19. Voynich above 4.5 in ZL and IT = verse-like beat; below 3.5 in both = none of the strength found here."""
from inner import *
from concurrent.futures import ProcessPoolExecutor
VL={h:[l[0] for p in voy("zl/ZL3b-n.txt",h) for l in p] for h in("1","23","2","3")}
RL={n:[l[0] for p in P for l in p] for n,P in RH.items()}
def job(a):
    kind,arg,seed=a; r=np.random.default_rng(seed+100)
    if kind=="poem":
        n,f,k,m=arg; L=[list(l) for l in RL[n]]; pool=[l[-1] for l in L]
        for l in L:
            if r.random()>=f: l[-1]=pool[r.integers(len(pool))]
        w=[x for l in L for x in l]
        if m: mp={c:chr(97+int(r.integers(m))) for c in set("".join(w))}; w=["".join(mp[c] for c in x) for x in w]
        if k>1: w=["".join(chr(0x4e00+(ord(c)%2000)*10+int(r.integers(k))) for c in x) for x in w]
        s=int(r.integers(0,200)); return inner2(poured(w,SH[s:]),80,seed)[0]
    h,L0,sd,f,sch=arg; lines=VL[h]; w,pc=prep(lines); n=len(w); grp=(np.arange(n)//60)*3+pc; q=np.empty(n,int); q[np.argsort(grp,kind="stable")]=np.argsort(r.random(n)+grp,kind="stable"); w=[w[i] for i in q]
    by=defaultdict(list)
    for x in w: by[x[-2:]].append(x)
    end=np.cumsum([len(x) for x in w]); T=0;V=[]
    while T<end[-1]-60: T=(end[V[-1]] if V else 0)+r.normal(L0,sd); V.append(int(np.abs(end-T).argmin()))
    src={"aabb":[(1,0),(3,2)],"abab":[(2,0),(3,1)],"abcb":[(3,1)]}[sch]
    for b in range(0,len(V)-3,4):
        for x,y in src:
            if r.random()<f:
                z=[u for u in by[w[V[b+y]][-2:]]]; w[V[b+x]]=z[r.integers(len(z))]
    o=[];i=0
    for l in lines: o.append(w[i:i+len(l)]); i+=len(l)
    return inner2(o,80,seed)[0]
def go(ex,T,reps):
    J=[(k,a,s) for k,a in T for s in range(reps)]; R=list(ex.map(job,J))
    for i,(k,a) in enumerate(T): z=np.array(R[i*reps:(i+1)*reps]); print(f"{k} {str(a):42s} >4.5: {(z>4.5).mean():.2f} median {np.median(z):5.1f} min {z.min():.1f} max {z.max():.1f}",flush=True)
if __name__=="__main__":
    A,H,_,Y=list(RL)
    with ProcessPoolExecutor(10) as ex:
        print("poems written on as prose: (poem, share of lines rhymed, spelling variants per sign, merged to m signs)")
        go(ex,[("poem",(n,f,1,0)) for n in(A,H,Y) for f in(0,.3,.5,.7)]+[("poem",(n,1,k,0)) for n in(A,H,Y) for k in(2,3)]+[("poem",(n,1,1,m)) for n in(A,H,Y) for m in(3,5,8)],12)
        print("rhyme planted in shuffled Voynich: (scribe, letters per verse, scatter, share of possible rhymes, scheme)")
        go(ex,[("plant",(h,30,sd,f,"aabb")) for h in("1","23") for sd,f in((2.5,0),(2.5,.3),(2.5,.5),(2.5,1),(5,1),(8,1))]+[("plant",(h,30,2.5,1,s)) for h in("1","23") for s in("abab","abcb")],12)
