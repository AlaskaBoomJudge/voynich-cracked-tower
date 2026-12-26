"""is the blindness only our choices? other settings, copiers only"""
from practice import *
D={}
for n,b in jobs("copy"):
    if "disk" in n: continue
    for v,k in (("2-sign words allowed",dict(minlen=2)),("each word pair once per sheet",dict(once=True)),("without 10 commonest words",dict(drop={w for w,_ in Counter(w for *_,L in b for l,_ in L for w in l).most_common(10)}))):
        o=Test(b,**k).run(n=60,boot=1000)["MAIN"];D.setdefault((v,n),[]).append(o)
for (v,n),L in D.items(): print(f"{v:32s} {n:16s} excess {100*np.mean([o['ex'] for o in L]):+.2f}  z>2: {sum(o['z']>2 for o in L)}/{len(L)}")
