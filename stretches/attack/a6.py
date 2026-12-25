"""Whole fit (another preset side score): would it have caught the books the main score misses? Stored rows, then shuffled books as a check that it needs word order."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
from st_judge import *
C=load("ctl")
for n in("star","bath"):
    for q in KS:
        c=max(top(R,q)[q] for k,R in C.items() if k.startswith(n)); r={h:[(round(top(R,q)[q],2 if q[-5:]=="agree" else 0),k.split("|")[1].split("_")[1][:7]) for k,R in load("hard").items() if k.startswith(n) and k.endswith(h)] for h in("2 spellings","3 spellings","abbreviated")}
        print(n,q,"cut",round(c,2),{h:(f"{sum(x>c for x,_ in v)}/{len(v)}",v if q=="wfit" else [x for x in v if x[1]=="livy"]) for h,v in r.items()})
    print("  exam wfit lowest:",sorted((round(top(R,"wfit")["wfit"]),k.split("|")[1][:25]) for k,R in load("exam").items() if k.startswith(n))[:5])
