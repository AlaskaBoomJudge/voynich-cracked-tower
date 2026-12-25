import pickle,sys
from pathlib import Path
sys.path[:0]=["numerals","pixels"]
import numpy as np
F="order signs twins len lensd kinds top100 top1 wo tie over ls le look dbl pgdiff fade".split()
R=sum((pickle.load(open(p,"rb")) for p in sorted(Path("numerals").glob("part2_*.pkl"))),[])
V=[r for r in R if r[0].startswith("Voynich")][:2]; lo={f:min(v[1][f] for v in V) for f in F}; hi={f:max(v[1][f] for v in V) for f in F}
def ok(f,x):
    a,b=lo[f],hi[f]
    if f=="over": return abs(x)<=.02
    if f=="order": return x>=1-1.5*(1-a) and True
    return a/1.5<=x<=b*1.5
print("fact".ljust(36)+" ".join(f"{f:>7}" for f in F)+"  met | slot at 1,5,20,100; median; page share")
for r in sorted(R,key=lambda r:(not r[0].startswith("Voy"),)):
    s=np.array(r[2]["slots"]); b=s[np.argmax(s[:,0])]
    print(r[0][:35].ljust(36)+" ".join(f"{r[1][f]:6.3f}"+("*" if ok(f,r[1][f]) else " ") if r[1][f]<100 else f"{r[1][f]:6.0f} " for f in F)+f"  {sum(ok(f,r[1][f]) for f in F):>2}/{len(F)} | "+" ".join(f"{x:.2f}" for x in b[:4])+f"; {np.median(s[:,0]):.2f}; {s[:,4].max():.2f}")
