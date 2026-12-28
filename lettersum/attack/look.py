import json,numpy as np
from collections import Counter
for v in("ZL","IT"):
    L=json.load(open(f"oneword/cache/text_zz_{v}.json",encoding="utf8")); print(v,len(L),{k:(x if k not in("w",) else len(x)) for k,x in L[5].items()})
    print(Counter(c for x in L for y in x["why"] for c in y)); print("top",sum(x["top"] for x in L),"end",sum(x["end"] for x in L),"D lines",sum(any("D" in y for y in x["why"]) for x in L))
    n=np.array([len(x["w"]) for x in L]); print(np.bincount(n)); print(Counter(x["s"] for x in L).most_common(5),Counter(x["b"] for x in L))
