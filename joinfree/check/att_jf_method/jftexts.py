"""All texts for main.py"""
from habit import *
s12=open("PROJECT/recut/check/judge/j12.py",encoding="utf-8").read(); s12=s12[s12.index("c=collections.Counter(fl(V))"):s12.index("T={}")]; import math; exec(s12)
F={"torrella":"latin_torrella_imagini","vienna4135":"Vienna_4135_Latin","german137":"F137_magic_German"}
for f in sorted(glob.glob(P+"texts4/*~0~0.txt")):
    n=os.path.basename(f)[:-8]
    for k,t in(("paris412","Paris"),("vienna2875","Vienna_2875"),("salamanca","Salamanca"),("german120","F120"),("german167","F167")):
        if n.startswith(t): F[k]=n
def lseam(L,seed,B=500):
    """join-only look-alike whose words come from the same stretch of B words"""
    r=random.Random(seed); q=collections.defaultdict(collections.Counter)
    for x in L:
        for a,b in zip(x,x[1:]): q[a[-2:]][b[:2]]+=1
    O=[]; i=0
    while i<len(L):
        j=i;n=0
        while j<len(L) and n<B: n+=len(L[j]); j+=1
        X=L[i:j]; by=collections.defaultdict(list); f=[x[0] for x in X]
        for x in X:
            for w in x: by[w[:2]].append(w)
        for x in X:
            o=[r.choice(f)]
            for _ in x[1:]:
                c=[(k,v) for k,v in q[o[-1][-2:]].items() if k in by]; o.append(r.choice(by[r.choices([k for k,_ in c],[v for _,v in c])[0]] if c else [w for v in by.values() for w in v]))
            O.append(o)
        i=j
    return O
VO={("ZL","23"):V,("IT","23"):T4("Voynich_IT_23"),("ZL","1"):T4("Voynich_ZL_1"),("IT","1"):T4("Voynich_IT_1")}
def book(n,N): return fl(T4(F[n]))[:N]
def cutl(L,N):
    o=[];n=0
    for x in L:
        if n>=N: break
        o.append(x);n+=len(x)
    return o
def build(N=21700):
    T={}; Vv=cutl(V,N)
    for i,n in enumerate(F):
        w=book(n,N); T["hidden","plain",n]=like(w,V); T["hidden","one form",n]=strict(w,V,10+i); T["hidden","three twins",n]=twins(w,V,20+i,(1,1,1))[0]; T["hidden","seven forms",n]=habit(w,7,3,7000+i); T["hidden","five forms, Voynich stock",n]=stock(w,5,2,7100+i)[0]
        if i<4: T["none","seven forms on shuffled words",n]=habit(random.Random(50+i).sample(w,len(w)),7,3,7200+i)
    h="23" if N>15000 else "1"
    for e,m in(("ZL",8),("IT",4)):
        for k in range(m): T["none","join only",f"{e}{k+1}"]=sbook(VO[e,h],800+k); T["none","join only, page kept",f"{e}{k+1}"]=lseam(VO[e,h],850+k)
    for i in(1,2): T["other","self-copying",str(i)]=cutl(TX(f"selfcopy_{i}"),N)
    T["other","Naibbe","1"]=cutl(TX("naibbe"),N)
    return T
