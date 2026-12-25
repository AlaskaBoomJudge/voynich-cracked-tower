"""how much of the word gain is only the last sign of the previous word?; which pairs carry it; page bootstrap; texts with the fewest"""
import contextlib, io
with contextlib.redirect_stdout(io.StringIO()): 
    pass
import random, math, collections
from base import *
src=open("f1.py",encoding="utf-8").read().split("def show(")[0]; exec(src)
def layered(lines,folds=10,key=lambda a:a[-1]):
    """bits per pair: last sign only; then full word on top of last sign; pairs weights returned for top contributions"""
    N=sum(map(len,lines)); lab=[];c=0
    for l in lines: lab.append(int(50*c/N)%folds); c+=len(l)
    U=collections.Counter(w for l in lines for w in l);V=len(U)
    best=None
    A={}
    for m1 in (10,30,100,300,1000,3000):
        A[m1]=[0.,collections.Counter()]
    res={}; n=0
    g1=collections.Counter(); g2=collections.Counter(); con=collections.Counter()
    ms1=(30,100,300,1000,3000); ms2=(1,3,10,30,100,300,1000,1e5)
    for f in range(folds):
        tr=[l for l,x in zip(lines,lab) if x!=f]; te=[l for l,x in zip(lines,lab) if x==f]
        u=collections.Counter(w for l in tr for w in l);T=sum(u.values())
        b=collections.Counter(p for l in tr for p in zip(l,l[1:])); cx=collections.Counter(a for l in tr for a in l[:-1])
        kb=collections.Counter(); kc=collections.Counter()
        for (a,w),k in b.items(): kb[key(a),w]+=k; kc[key(a)]+=k
        for l in te:
            for a,w in zip(l,l[1:]):
                pu=(u[w]+.5)/(T+.5*V); n+=1
                for m in ms1:
                    p1=(kb[key(a),w]+m*pu)/(kc[key(a)]+m); g1[m]+=math.log2(p1/pu)
                    for q in ms2:
                        g2[m,q]+=math.log2((b[a,w]+q*p1)/(cx[a]+q)/pu)
    return max(g1.values())/n, max(g2.values())/n
def drop_same(X):
    out=[]
    for l in X:
        r=[l[0]]
        for w in l[1:]:
            if w!=r[-1]: r.append(w)
        if len(r)>1: out.append(r)
    return out
def rep(nm,X):
    a,b=layered(X); d=gain(drop_same(X))[0]; print(f"{nm:34s} last sign alone {a:+.3f}; with whole word {b:+.3f}; whole word without doubled words {d:+.3f}",flush=True)
for n in VF:
    for nm,kw in (("lang A",dict(L="A")),("lang B",dict(L="B")),("hand 2",dict(H="2")),("hand 3",dict(H="3"))): rep(n+" "+nm,runs(paras(n,**kw)))
T=texts()
for k in ("Latin Caesar","Latin Pliny herbs","Italian","German"): rep(k,cut(T[k],22000))
for k,v in gens().items(): rep(k,v[:2700])
# equal-size windows: lowest gain of any 9,700-word stretch of each text; Voynich A and B stretches of the same size
def win(X,n=9700):
    o=[];c=0;cur=[]
    for l in X:
        cur.append(l);c+=len(l)
        if c>=n: o.append(gain(cur)[0]);cur=[];c=0
    return [round(x,3) for x in o]
for n in VF: print(n,"stretches of 9,700 words A",win(runs(paras(n,L="A"))),"B",win(runs(paras(n,L="B"))))
for k,v in T.items():
    if len(v)>9800: print(k,win(cut(v)))
