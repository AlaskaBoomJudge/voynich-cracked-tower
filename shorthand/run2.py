"""Grid 2: extra steps on the three best of grid 1; plus winner without content. Then grid 3 (added after grid 1 was seen, exploratory): the full package on every recipe. -> run2.json"""
import json,time,random
from texts import *
from facts import facts
from recipes import *
import numpy as np
R={}; t=time.time(); best=json.load(open("shorthand/best_main.json"))["best"]; G=dict(G1); _s={}
def base(n,b):
    if (n,b) not in _s: _s[n,b]=[pour(q) for q in spots(shorten(book(b),G[n]))]
    return _s[n,b]
def put(k,S):
    f=[facts(q) for q in S]; R[k]=dict(v=np.nanmean([a for a,_ in f],0).tolist(),half=[a.tolist() for a,_ in f],mov=float(np.mean([m for _,m in f]))); json.dump(R,open("shorthand/run2.json","w"))
for n in best+["Unshortened"]:
    for e,x in G2:
        for b in CHOOSE+KEEP: put(f"X|{n} {e}|{b}",[extra(q,x,i) for i,q in enumerate(base(n,b))])
        print(n,e,round(time.time()-t),flush=True)
for b in CHOOSE:
    for n in best:
        for k in(2,3): put(f"W|{n}: letter chain {k}|{b}",[chain(q,k,i) for i,q in enumerate(base(n,b))])
        S=[]
        for i,q in enumerate(base(n,b)):
            w=[x for l in q for x in l[0]]; random.Random(i).shuffle(w); S.append(pour(w))
        put(f"W|{n}: words shuffled|{b}",S)
full=dict(G2)["+ build-up, copy, join, edges"]
for n in G:
    for b in CHOOSE+KEEP: put(f"Y|{n} + package|{b}",[extra(q,full,i) for i,q in enumerate(base(n,b))])
    print(n,round(time.time()-t),flush=True)
print("done")
