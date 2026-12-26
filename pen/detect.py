import sys; sys.path[:0]=["battle/round2","battle"]
from judge2 import *
if __name__=="__main__":
    for r in ROUNDS: 
        with ProcessPoolExecutor(2) as p: pass
    J=[("pen",r,False,parse((B/f"round2/texts/pen.{r}.txt").read_text(encoding="utf8"))[:20],True) for r in ROUNDS]
    with ProcessPoolExecutor(4) as p: R=list(p.map(job,J))
    a=[]
    for i,r,o in R: v=[total(x) for x in o["plain"]]; a.append(np.mean(v)); print(r,"detective right %.0f%%"%(np.mean(v)*(100 if np.mean(v)<=1 else 1)))
    print("mean",np.mean(a))
