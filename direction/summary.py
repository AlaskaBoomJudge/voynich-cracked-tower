import json,sys,numpy as np
from collections import defaultdict
for w in sys.argv[1:]:
    D=defaultdict(list)
    for n,o in json.load(open(f"direction/practice_{w}.json")): D["books" if n.startswith("book ") else n].append(o)
    print(w)
    for n,L in D.items():
        s=f"{n:48s} k={len(L):2d}"
        for k in ("MAIN","STRONG","same","next","2-5","6+"):
            e=np.array([100*o[k]["ex"] for o in L]);z=np.array([o[k]["z"] for o in L]);t=e.mean()/(e.std(ddof=1)/len(e)**.5) if len(e)>1 else z[0]
            s+=f" | {k} {e.mean():+.2f} t{t:+.1f} >2:{(z>2).sum()} <-2:{(z<-2).sum()}"
        print(s)
