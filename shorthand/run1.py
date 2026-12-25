"""Grid 1, controls, real manuscripts, Voynich ranges. -> run1.json (mean of two samples, movable share)"""
import json,time
from texts import *
from facts import facts
from recipes import *
import numpy as np
R={}; t=time.time()
def put(k,S):
    f=[facts(q) for q in S]; R[k]=dict(v=np.nanmean([a for a,_ in f],0).tolist(),half=[a.tolist() for a,_ in f],mov=float(np.mean([m for _,m in f]))); print(k,round(time.time()-t),flush=True); json.dump(R,open("shorthand/run1.json","w"))
for a in ALPH:
    for tr in("ZL","IT"):
        for h in "123": put(f"V|{a}|{tr}|{h}",vsample(tr,h,a))
for h in "123":
    S=vsample("ZL",h)
    for k in(1,2,3): put(f"F|Letter chain {k}|{h}",[chain(q,k,i) for i,q in enumerate(S)])
    put(f"F|Parts fake|{h}",[partfake(q,i) for i,q in enumerate(S)]); put(f"F|Copy-and-change|{h}",[partfake(q,i,True) for i,q in enumerate(S)])
for i in(1,2,3): L=filelines(RT+f"selfcitation__selfcite_seed{i}.txt"); put(f"F|Self-copying program|{i}",[cut(L),cut(L,back=True)])
L=filelines(RT+"naibbe__naibbe_caesar_ciphertext_lines.txt"); put("F|Naibbe cipher (Latin)|1",[cut(L),cut(L,back=True)])
for k in SCR: put("S|"+k,scr(k))
for b in BK:
    for n,d in G1: put(f"R|{n}|{b}",[pour(q) for q in spots(shorten(book(b),d))])
print("done")
