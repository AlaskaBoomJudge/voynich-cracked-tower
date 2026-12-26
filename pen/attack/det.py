"""Rerun of detect.py, one process, 8 texts a match."""
import sys; sys.path[:0]=["battle/round2","battle"]
from judge2 import *
a=[]
for r in ROUNDS:
    _,_,o=job(("pen",r,False,parse((B/f"round2/texts/pen.{r}.txt").read_text(encoding="utf8"))[:8],True)); a.append(np.mean([total(x) for x in o["plain"]])); print(r,round(float(a[-1]),3),flush=True)
print("mean",np.mean(a))
