"""likeness of near words in single features, over words dealt within the page; by distance in lines"""
import random, collections
from base import *
rng=random.Random(12)
def gal(w):
    m=re.search(r"[ktpfKTPF]",units(w)); return m[0].upper() if m else None
def ee(w):
    u=units(w); m=re.search(r"[ktpfKTPF](e*)",u); return len(m[1]) if m else None
FV={"tall letter":gal,"e count after it":ee,"first unit":lambda w:units(w)[0],"last sign":lambda w:w[-1]}
VOW=set("aeiouyäöüàèéìòùæœ")
def fvow(w):
    v=[c for c in w if c in VOW]; return v[0] if v else None
def mid(w):
    return w[len(w)//2] if len(w)>3 else None
FT={"first letter":lambda w:w[0],"last letter":lambda w:w[-1],"first vowel":fvow,"middle letter":mid,"no. of vowels":lambda w:sum(c in VOW for c in w)}
def stat(P,f,skip=True):
    """P: pages = list of lines. returns same-share at 1 apart in line, and at line distance 1,2,3,5"""
    a=n=0; K=collections.Counter(); M=collections.Counter()
    for L in P:
        for l in L:
            for x,y in zip(l,l[1:]):
                if x and y and x!=y:
                    p,q=f[x],f[y]
                    if p is not None and q is not None: a+=p==q;n+=1
        V=[[f[w] for w in l if w and f[w] is not None] for l in L]; CC=[collections.Counter(v) for v in V]
        for d in (1,2,3,5):
            for i in range(len(L)-d):
                K[d]+=sum(CC[i][z]*CC[i+d][z] for z in CC[i]); M[d]+=len(V[i])*len(V[i+d])
    return [a/max(n,1)]+[K[d]/max(M[d],1) for d in (1,2,3,5)],n
def sh(P):
    out=[]
    for L in P:
        pool=[w for l in L for w in l if w]; rng.shuffle(pool); it=iter(pool); out.append([[next(it) if w else None for w in l] for l in L])
    return out
def rep(nm,P,F,R_=60):
    voc={w for L in P for l in L for w in l if w}
    for k,g in F.items():
        f={w:g(w) for w in voc}; o,n=stat(P,f); N=[stat(sh(P),f)[0] for _ in range(R_)]
        s=[]
        for i in range(5):
            m=sum(x[i] for x in N)/R_; sd=(sum((x[i]-m)**2 for x in N)/(R_-1))**.5; s.append(f"{o[i]-m:+.4f} (z{(o[i]-m)/max(sd,1e-9):+5.1f})")
        print(f"{nm:20s} {k:17s} pairs {n:6d} same {o[0]:.3f} | next word {s[0]} | next line {s[1]} | 2 {s[2]} | 3 {s[3]} | 5 {s[4]}",flush=True)
def pages(L):
    P=collections.OrderedDict()
    for l in L: P.setdefault(l["page"],[]).append(flat(l))
    return list(P.values())
for n in VF:
    rep(n+" all",pages(paras(n)),FV)
    for h in "123": rep(f"{n} hand {h}",pages(paras(n,H=h)),{k:FV[k] for k in ("tall letter","e count after it")})
G=gens()
for k in G: rep(k,[G[k][i:i+25] for i in range(0,2600,25)],FV)
T=texts()
for k in ("Latin Caesar","Latin Pliny herbs","Italian","German"):
    W=T[k][:30000]; L=[W[i:i+9] for i in range(0,len(W)-9,9)]; rep(k,[L[i:i+25] for i in range(0,len(L),25)],FT,40)
C=corema()
for m in ("b4","gr1"):
    P=collections.OrderedDict()
    for p,l in C[m]: P.setdefault(p,[]).append(l)
    rep("recipes "+m,list(P.values()),FT,40)
