"""after the fact: is the bathing-page result steady? other distances, rare limits, no paragraph top lines, paragraph starts as control, one page left out"""
from core import *; import core
r=np.random.default_rng(11)
for si,sec in((1,"bathing"),(0,"plants 1A"),(3,"plants 2B"),(5,"stars pages")):
    k=list(SEC.values())[si]; U,ids=voynich(*k); G=groups(ids,"page"); A=[list(range(len(U)))]; print("==",sec)
    for D in(20,40,60,100): print("  at most",D,"words apart: all",border(U,A,D,r,5000),"leaf",border(U,G,D,r,5000))
    for c in(.0015,.003,.01,.02): core.RARE=c; print("  rare limit",c,border(U,A,40,r,5000))
    core.RARE=.005
    P,pi=voynich(*k[:3],"par"); T=[p[8:] for p in P]; X=[[w for p,i in zip(T,pi) if i==x for w in p] for x in ids]; X=[x for x in X if len(x)>20]; print("  first 8 words of every paragraph out",border(X,[list(range(len(X)))],40,r,5000))
    g=groups(pi,"par"); print("  paragraph starts inside pages, 40 apart",border(P,g,40,r,5000))
    if si==1:
        z=[border(U[:i]+U[i+1:],[list(range(len(U)-1))],40,r,3000)[2] for i in range(len(U))]; print("  one page left out, chance from",min(z),"to",max(z),"median",np.median(z))
