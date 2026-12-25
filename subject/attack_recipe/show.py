import json,sys,numpy as np
from collections import defaultdict
def load(f): return [json.loads(l) for l in open(f)]
if __name__=="__main__":
    for f in sys.argv[1:]:
        D=load(f); print("==",f,len(D),"errors",{d["n"]:d["err"][:80] for d in D if "err" in d}); T=defaultdict(list)
        for d in D:
            if "o" in d: T[d["g"],d["c"],d["n"]].append((d["o"],d["z"],d["p"]))
        for k,v in sorted(T.items()):
            v=np.array(v); print(f"{k[0]} {k[1]} {k[2]:42s} gain x1000",*(f"{x:5.0f}" for x in 1000*v[:,0].mean(0))," z",*(f"{x:5.1f}" for x in np.median(v[:,1],0))," share p<.05",*(f"{x:4.2f}" for x in (v[:,2]<.05).mean(0)))
