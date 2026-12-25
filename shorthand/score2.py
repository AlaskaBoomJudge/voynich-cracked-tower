import json,numpy as np,score
from score import *
R2=json.load(open("shorthand/run2.json")); score.R.update(R2)
print(" "*52+" ".join(f"{i:2d}" for i in range(1,22)))
def row(n,x): m=mark(x); print(f"{n[:50]:52s}"+" ".join("? " if a<0 else {2:"I ",1:"n"+b,0:"X"+b}[int(a)] for a,b in zip(m,side(x)))+"  "+"/".join(map(str,cnt(m))))
def have(p,n,W): return all(f"{p}|{n}|{b}" in score.R for b in W)
rec=[]
for p,t in(("X","GRID 2: three best (and unshortened) + extra steps, median of four works"),("W","WINNERS WITHOUT CONTENT"),("Y","GRID 3 (exploratory): the package build-up + 30% copied + join + edges on every recipe")):
    print("\n"+t)
    for n in recs(p):
        if have(p,n,CHOOSE): x=med(n,CHOOSE,p); row(n,x); rec.append((p,n,cnt(mark(x))))
for p in "XY":
    q=sorted([r for r in rec if r[0]==p],key=lambda r:(-r[2][0],r[2][2])); print("\nbest in",p,len(q),"tried:",[(n,"/".join(map(str,c))) for _,n,c in q[:6]])
    for _,n,_ in q[:4]:
        if have(p,n,KEEP): row("  kept-back: "+n,med(n,KEEP,p))
        for b in CHOOSE+KEEP: row(f"    {b}: {n}",v(f"{p}|{n}|{b}"))
