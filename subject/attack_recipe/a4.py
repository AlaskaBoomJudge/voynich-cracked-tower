"""Fresh-practice checks from the claim's own file"""
import json,numpy as np
from label import label
D=[json.loads(l) for l in open("../recipe/fresh.jsonl")]; r=lambda d:np.array(d["o"])*1000
for g,W,Al,ca in(("s1",-14,87,43),("s2",1,136,108)):
    for c in "SGB":
        x=[d for d in D if d["g"]==g and d["c"]==c and not d["n"].startswith("real sp") and .6*Al<=r(d)[0]<=1.5*Al]; a=np.array([r(d) for d in x])
        print(g,c,len(x),"share WORD<=Voy",np.mean(a[:,1]<=W).round(2),"CARRY/ALL 10/50/90",np.percentile(a[:,3]/a[:,0],[10,50,90]).round(2),"share CARRY/ALL>=Voy",np.mean(a[:,3]/a[:,0]>=ca/Al).round(2))
        if c in"GB": print("   kinds with WORD>=0:",sorted({d["n"] for d in x if r(d)[1]>=0}))
