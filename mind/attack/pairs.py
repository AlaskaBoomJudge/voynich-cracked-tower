"""Plain counting: does the text itself repeat word pairs on a page, more than when words are shuffled inside their lines or lines' word order is lost?"""
import json,numpy as np
from collections import Counter
r=np.random.default_rng(3)
def load(t,d="tinyai"): return [[l for l,_,_ in L if l] for _,L in json.load(open(f"{d}/{t}.json"))["PG"]]
def rep(P,n): # n-word runs seen before on the same page
    s=0
    for L in P:
        c=Counter(tuple(l[i:i+n]) for l in L for i in range(len(l)-n+1)); s+=sum(v-1 for v in c.values())
    return s
for t,d in(("zl","tinyai"),("latin","tinyai"),("heavy","mind/attack"),("light","mind/attack")):
    P=load(t,d)
    for n in(2,3):
        N=[rep([[list(r.permutation(l)) for l in L] for L in P],n) for _ in range(100)]; o=rep(P,n); print(t,n,"words in a row said again on the page:",o,"; words shuffled inside lines",round(np.mean(N),1),"z",round((o-np.mean(N))/np.std(N),1))
