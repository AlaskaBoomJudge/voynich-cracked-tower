"""How weak a rhyme does four.rhyme still see? share of runs above 4 (above 3), median score"""
import sys,os; sys.path.insert(0,os.getcwd()); sys.path.insert(0,os.path.join(os.getcwd(),"attack/rhyme"))
import four
from practice import *
from concurrent.futures import ProcessPoolExecutor
ZL="zl/ZL3b-n.txt"; VP={h:voy(ZL,h) for h in("1","23","2","3")}
POEM={"Archpoet":[l[0] for p in RH["Archpoet songs (rhymed)"] for l in p],"hymns":[l[0] for p in RH["hymns (rhymed)"] for l in p],"Yunus":[l[0] for p in RH["Yunus Emre (rhymed)"] for l in p]}
UNR=[l[0] for p in UN["Vergil"] for l in p]
def pour(ends,shape):
    o=[];i=0
    for s in shape:
        if i>=len(ends): break
        q=[([e],) for e in ends[i:i+s]]; i+=s
        if len(q)>4: o.append(q)
    return o
def variants(es,k,r,both=True):
    if k==1: return es
    f=lambda c:chr(0x4e00+(ord(c)%2000)*10+int(r.integers(0,k)))
    return ["".join(f(c) for c in e[-2:]) if both else e[-2:-1]+f(e[-1]) for e in es]
def job(a):
    kind,arg,seed=a; r=np.random.default_rng(seed); four.rng=np.random.default_rng(seed+9)
    if kind=="poem":
        n,h,N,f,mode,k,m=arg; L=POEM[n]; s=int(r.integers(0,max(1,len(L)-N+1))); E=[l[-1] for l in L[s:s+N]]; pool=[l[-1] for l in L]
        if mode=="line": E=[e if r.random()<f else pool[r.integers(len(pool))] for e in E]
        elif mode=="block":   # stretches of 8 lines rhymed or not
            E=[e if b else pool[r.integers(len(pool))] for i in range(0,len(E),8) for b in [r.random()<f] for e in E[i:i+8]]
        if m: # many-to-one: end signs merged into m classes at random (a lossy cipher), last two signs
            mp={c:chr(97+int(r.integers(m))) for c in set("".join(pool))}; E=["".join(mp[c] for c in e[-2:]) for e in E]
        E=variants(E,k,r); sh=[len(p) for p in VP[h]]; r.shuffle(sh); return four.rhyme(pour(E,sh),200)[0]
    if kind=="cont": # verse written on as prose in Voynich line lengths (letters)
        n,h=arg; W=[w for l in (POEM[n] if n!="Vergil" else UNR) for w in l]; i=int(r.integers(0,40)); P=[]
        for p in VP[h]:
            q=[]
            for l in p:
                T=sum(map(len,l[0]));c=0;last=None
                while i<len(W) and c<T: last=W[i];c+=len(last);i+=1
                if last: q.append(([last],))
            if len(q)>4: P.append(q)
        return four.rhyme(P,200)[0]
    if kind=="plant": # rhyme put into the Voynich's own line ends
        h,sch,cl,f,k=arg; P=[]; pool=[l[0][-1] for p in VP[h] for l in p]
        t2=sorted({e[-2:] for e in pool}); cnt=Counter(e[-2:] for e in pool)
        if cl=="last": c=lambda e:e[-1]
        elif cl=="last2": c=lambda e:e[-2:]
        else: g={}; tot=[0]*cl
        if isinstance(cl,int): # hidden sound classes: endings dealt to cl groups of like size, look unrelated
            for e in sorted(t2,key=lambda e:-cnt[e]+r.random()*3): j=int(np.argmin(tot)); g[e]=j; tot[j]+=cnt[e]
            c=lambda e:g[e[-2:]]
        by=defaultdict(list)
        for e in pool: by[c(e)].append(e)
        for p in VP[h]:
            E=[l[0][-1] for l in p]; r.shuffle(E); src={"aabb":[(1,0),(3,2)],"abab":[(2,0),(3,1)],"aaaa":[(1,0),(2,1),(3,2)],"abcb":[(3,1)]}[sch]
            for b in range(0,len(E)-3,4):
                for x,y in src:
                    if r.random()<f: z=by[c(E[b+y])]; E[b+x]=z[r.integers(len(z))]
            P.append([([e],) for e in variants(E,k,r)])
        return four.rhyme(P,200)[0]
def go(ex,tasks,reps):
    J=[(k,a,s) for k,a in tasks for s in range(reps)]; R=list(ex.map(job,J,chunksize=4))
    for i,(k,a) in enumerate(tasks):
        z=np.array(R[i*reps:(i+1)*reps]); print(f"{k} {str(a):60s} >4: {(z>4).mean():.2f}  >3: {(z>3).mean():.2f}  median {np.median(z):6.1f}  min {z.min():.1f} max {z.max():.1f}",flush=True)
if __name__=="__main__":
    with ProcessPoolExecutor(11) as ex:
        print("== poems in Voynich page shapes: (poem, scribe shape, lines, share rhymed, mode, variants, merged classes)")
        go(ex,[("poem",(n,h,N,1,"line",1,0)) for n in POEM for h in("1","23") for N in(800,400,200,100,50) if N<=len(POEM[n])+410],40)
        print("== part of the lines rhymed, 800 lines (hymns 390)")
        go(ex,[("poem",(n,h,800,f,mode,1,0)) for n in POEM for h in("1",) for mode in("line","block") for f in(0,.1,.2,.3,.5,.7)],40)
        print("== spelling variants of every sign (k ways), share rhymed 1 or .5")
        go(ex,[("poem",(n,"1",800,f,"line",k,0)) for n in POEM for f in(1,.5) for k in(2,3,4,8)],40)
        print("== lossy cipher: signs merged to m classes")
        go(ex,[("poem",(n,"1",800,1,"line",1,m)) for n in POEM for m in(2,3,5,8)],40)
        print("== written on as prose, same line-end test")
        go(ex,[("cont",(n,h)) for n in("Archpoet","hymns","Yunus","Vergil") for h in("1","23")],40)
        print("== rhyme planted in the Voynich's own line ends: (scribe, scheme, class, share of possible rhymes kept, variants)")
        go(ex,[("plant",(h,s,c,f,1)) for h in("1","23") for s in("aabb","abab","abcb") for c in("last","last2",20,8) for f in(0,.1,.2,.3,.5,1)],40)
        go(ex,[("plant",(h,"aabb",c,1,k)) for h in("1","23") for c in("last","last2",20,8) for k in(2,4)],40)
