import sys,numpy as np
from collections import defaultdict,Counter
from show import load
def label(o,p,share=.2):
    w=p[1]<.05 and o[1]>0 and o[1]>=share*o[0]; c=p[3]<.05 and o[3]>0
    return "both" if w and c else "WORDS" if w else "RECIPE" if c else "some difference" if min(p[0],p[2],p[1])<.0167 else "nothing"
G=lambda d:"G real spelling" if d["n"].startswith("real sp") else "S (Lilio, weak)" if "Lilio" in d["n"] and d["c"]=="S" else d["c"]+(" renamed" if d["c"]=="S" and "renamed" in d["n"] else " planted" if "planted" in d["n"] else " tilted/slot/letter/copier" if d["c"]=="G" and "rules" not in d["n"] else " spelling rules" if d["c"]=="G" else "")
if __name__=="__main__":
    for f in sys.argv[1:]:
        T=defaultdict(Counter)
        for d in load(f):
            if "o" in d: l=label(d["o"],d["p"]); T[d["g"],G(d)][l]+=1; T[d["g"],"= all "+d["c"]][l]+=1
        print("==",f)
        for k,v in sorted(T.items()): n=sum(v.values()); print(f"{k[0]} {k[1]:32s} n={n:4d} ",*(f"{a} {100*v[a]/n:3.0f}%  " for a in("nothing","some difference","WORDS","RECIPE","both")))
