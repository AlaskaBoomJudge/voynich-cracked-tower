"""Where does the straight-down signal of the untrimmed grid come from? Straight column only (0 sideways), lines 1..8 down.
Chance 1: lines slid -4..4. Chance 2: lines trade places anywhere on the page (top lines only with top lines) = keeps every left-edge habit by column.
Chance 3: trade inside blocks of 6."""
import sys,random
import numpy as np
from collections import Counter
from base import *
D=8
def cells(p,mode):
    G=[]
    for i,l in enumerate(p["L"]):
        r=[]
        for j,w in enumerate(l):
            for c in w:
                k=len(r)
                bad=j>=p["cut"][i] or c=="?" or (mode!="all" and p["top"][i]) or (mode=="no top, no first word" and j==0) or (mode=="no top, no first sign" and k==0) or (mode=="no top, from sign 13" and k<12)
                r.append(None if bad else c)
        G.append(r)
    return G
def run(P,mode,B=200,seed=1):
    g=[cells(p,mode) for p in P];c=Counter(x for q in g for r in q for x in r if x);n=sum(c.values());code={a:i+1 for i,a in enumerate(c)};w=np.array([0]+[min(n/c[a],100) for a in c]);base=sum(w[code[a]]*(c[a]/n)**2 for a in c)
    r=np.random.default_rng(seed);T=np.zeros((3,B+1,D))
    for q,p in zip(g,P):
        N=len(q);W=max(map(len,q))+8;X=np.zeros((N,W),int)
        for i,l in enumerate(q): X[i,4:4+len(l)]=[code.get(a,0) for a in l]
        sc=lambda Y:np.array([(((Y[d:]==Y[:-d])*w[Y[d:]])-base*((Y[d:]>0)&(Y[:-d]>0))).sum() if d<N else 0 for d in range(1,D+1)])
        o=sc(X);top=np.array(p["top"])
        for t in range(B+1):
            if t==0: T[:,0]+=o;continue
            Y=np.array([np.roll(x,s) for x,s in zip(X,r.integers(-4,5,N))]);T[0,t]+=sc(Y)
            for k,b in((1,np.zeros(N,int)),(2,(np.arange(N)+r.integers(0,6))//6)):
                key=b*2+top;src=np.arange(N)
                for v in np.unique(key): i=np.flatnonzero(key==v);src[i]=r.permutation(i)
                T[k,t]+=sc(X[src])
    o=[]
    for k,nm in enumerate(("slid","swapped on page","swapped in 6")):
        x=T[k];z=(x-x[1:].mean(0))/x[1:].std(0);m=z.max(1);o.append(f"{nm}: best z {m[0]:.1f} at {z[0].argmax()+1} down, p {(m>=m[0]).mean():.4f}, d=1 z {z[0,0]:+.1f}")
    return " | ".join(o)
for h in sys.argv[1]:
    for f in sys.argv[2].split(","):
        for m in("all","no top","no top, no first sign","no top, no first word","no top, from sign 13"): print(f,h,f"{m:24s}",run(voy(f,h),m),flush=True)
