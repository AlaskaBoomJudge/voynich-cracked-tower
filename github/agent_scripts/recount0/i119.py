"""spelling cost of a word (sign-pair rule, held out) against its information as a vocabulary item; equal sizes"""
import random, math, collections
from base import *
rng=random.Random(13)
def went(W):
    """word entropy, Grassberger-corrected"""
    c=collections.Counter(W);N=len(W)
    def dig(n): 
        r=0.
        while n<8: r-=1/n;n+=1
        return r+math.log(n)-1/(2*n)-1/(12*n*n)
    def G(n): return dig(n)+.5*(-1)**n*(dig((n+1)/2)-dig(n/2))
    return (math.log(N)-sum(n*G(n) for n in c.values())/N)/math.log(2)
def spell(W,order=1,folds=10):
    """cross-validated bits per word from an order-1 (or 2) sign rule, with end mark"""
    A={s for w in W for s in w}|{"$"};V=len(A);t=0
    B=max(1,len(W)//50)
    for f in range(folds):
        c=collections.Counter();x=collections.Counter();te=[]
        for i,w in enumerate(W):
            if (i//B)%folds==f: te.append(w);continue
            s="^"*order+w+"$"
            for j in range(order,len(s)): c[s[j-order:j+1]]+=1;x[s[j-order:j]]+=1
        cache={}
        for w in te:
            if w not in cache:
                s="^"*order+w+"$"; cache[w]=-sum(math.log2((c[s[j-order:j+1]]+.05)/(x[s[j-order:j]]+.05*V)) for j in range(order,len(s)))
            t+=cache[w]
    return t/len(W)
def markov(W,n):
    t=collections.defaultdict(list)
    for w in W:
        s="^"+w+"$"
        for a,b in zip(s,s[1:]): t[a].append(b)
    o=[]
    for _ in range(n):
        c="^";r=""
        while True:
            c=rng.choice(t[c])
            if c=="$": break
            r+=c
        o.append(r)
    return o
N=9000
def rep(nm,W):
    R_=[]
    for a in range(0,max(1,len(W)-N+1),N):
        w=W[a:a+N]; 
        if len(w)<N*.8: continue
        h=went(w);R_.append((h,spell(w)/h,spell(w,2)/h,sum(map(len,w))/len(w)))
    if R_: print(f"{nm:34s} blocks {len(R_)} | word info "+" ".join(f"{r[0]:.2f}" for r in R_[:4])+" | pair rule/word info "+" ".join(f"{r[1]:.2f}" for r in R_[:4])+" | triple rule/word info "+" ".join(f"{r[2]:.2f}" for r in R_[:4])+f" | mean length {R_[0][3]:.2f}",flush=True)
def big(w): return units(w).replace("aiin","A").replace("aiiin","A").replace("ain","N").replace("eee","3").replace("ee","2")
V={}
for n in VF:
    for h in "123":
        W=[w for l in paras(n,H=h) for w in flat(l) if w]; V[n,h]=W
        rep(f"{n} hand {h} plain signs",W); rep(f"{n} hand {h} ch sh cth joined",[units(w) for w in W]); rep(f"{n} hand {h} +ee, aiin joined",[big(w) for w in W])
rep("made by pair rule from hand 1",markov([units(w) for w in V["ZL","1"]],N)); rep("made by pair rule from hand 3",markov([units(w) for w in V["ZL","3"]],N))
T=texts()
for k,v in T.items():
    if len(v)>N: rep(k,v)
rep("Caesar made by its pair rule",markov(T["Latin Caesar"],N))
rep("Latin Pliny shorn to last 3",[w[-3:] for w in T["Latin Pliny herbs"]])
C=corema()
for m in ("b4","gr1","w1","m11"): rep("recipes "+m,[w for _,l in C[m] for w in l])
for k,v in gens().items(): rep(k,[units(w) for l in v[:3500] for w in l])
