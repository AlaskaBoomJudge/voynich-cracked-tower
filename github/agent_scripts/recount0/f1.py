"""word gain: held-out bits saved by knowing the previous word in the line; 10 folds of consecutive blocks"""
import random, math, collections
from base import *
rng=random.Random(7)
MU=(1,3,10,30,100,300,1000,1e4,1e6)
def gain(lines,folds=10):
    # pairs inside runs; lines = list of runs of words
    N=sum(map(len,lines)); lab=[];c=0
    # blocks of ~N/50 words dealt to folds
    for l in lines: lab.append(int(50*c/N)%folds); c+=len(l)
    voc=collections.Counter(w for l in lines for w in l); V=len(voc)
    tot={m:0.0 for m in MU}; n=0; b0=0
    uni_all=voc; bi_all=collections.Counter(p for l in lines for p in zip(l,l[1:])); ctx_all=collections.Counter(a for l in lines for a in l[:-1])
    for f in range(folds):
        te=[l for l,x in zip(lines,lab) if x==f]
        u=collections.Counter(uni_all); b=collections.Counter(bi_all); cx=collections.Counter(ctx_all)
        for l in te:
            u.subtract(l); b.subtract(zip(l,l[1:])); cx.subtract(l[:-1])
        T=sum(u.values())
        for l in te:
            for a,w in zip(l,l[1:]):
                pu=(u[w]+.5)/(T+.5*V); n+=1
                for m in MU: tot[m]+=math.log2((b[a,w]+m*pu)/(cx[a]+m)/pu)
    return max(v/n for v in tot.values()),n
def shuf(lines):
    out=[rng.sample(l,len(l)) for l in lines]; return out
def runs(L):
    out=[]
    for l in L:
        r=[]
        for w in flat(l)+[None]:
            if w is None:
                if len(r)>1: out.append(r)
                r=[]
            else: r.append(w)
    return out
def cut(W,n=None,w=9):
    if n: W=W[:n]
    return [W[i:i+w] for i in range(0,len(W)-w,w)]
def show(name,X):
    g,n=gain(X); s=[gain(shuf(X))[0] for _ in range(5)]
    print(f"{name:42s} pairs {n:6d} gain {g:+.3f}  in-line shuffle {sum(s)/5:+.3f}",flush=True)
def core(w): return re.sub(r"^q","",re.sub(r"e+","e",w))
for n in VF:
    for j in (False,True):
        for nm,kw in (("all",{}),("lang A",dict(L="A")),("lang B",dict(L="B")),("hand 1",dict(H="1")),("hand 2",dict(H="2")),("hand 3",dict(H="3"))):
            if j and (n=="IT" or nm[0]=="h"): continue
            show(f"{n} {nm}{' uncertain spaces joined' if j else ''}",runs(paras(n,j,**kw)))
    show(f"{n} lang B q dropped, e runs merged",[[core(w) for w in l] for l in runs(paras(n,L="B"))])
for k,v in texts().items():
    for N in (10000,22000):
        if len(v)>=N*.7: show(f"{k} {N}",cut(v,N))
C=corema()
for m in ("b4","gr1","w1","m11","wo4"): show(f"recipes {m} written, own lines",[l for _,l in C[m] if len(l)>1])
for k,v in gens().items():
    c=0;o=[]
    for l in v:
        if c>22000: break
        o.append(l);c+=len(l)
    show(k,o)
