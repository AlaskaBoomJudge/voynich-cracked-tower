from common import *
for n,f in(("ZL",ZL),("IT",IT)):
    V=voy(f); print(n,len(V),sum(len(l.words) for l in V),"paras",len({l.para for l in V}), collections.Counter((l.lang,l.hand) for l in V).most_common(8))
    r=[l for l in V if l.sec=="S" and l.lang=="B"]; print(" recipes",len({l.para for l in r}),sum(len(l.words) for l in r))
for b in BOOKS:
    C=corema(b); print(b,len(C),sum(len(l.words) for l in C),"paras",len({l.para for l in C}),"pages",len({l.page for l in C}),[l.page for l in C[::200]][:3],C[40].words,C[41].words)
for t,f in TEXTS.items(): w=words_of(f);print(t,len(w),w[3000:3010])
