"""c.py: tables from plants.json, and the count of near misses redone (constant columns dropped)."""
import json,numpy as np
from collections import Counter
P=json.load(open("lettersum/attack/plants.json")); print("no usable table",Counter(tuple(x["a"][:2]) for x in P if x.get("bad")))
K=["first sign","few signs","full sum"]; P=[x for x in P if not x.get("bad")]
nz=[[x["z"] for x in P if x["a"][1]=="none" and x["a"][0]==k] for k in range(3)]; print("false-key texts: raw score mean, spread, highest",[(round(np.mean(a),2),round(np.std(a),2),round(max(a),2)) for a in nz],"link p<=.05:",sum(x["link"][2]<=.05 for x in P if x["a"][1]=="none"),"of",sum(x["a"][1]=="none" for x in P))
mu,sd=[.05,.06,.03],[.89,.95,.84]
print("kind mode filler | n | chance past end | FIT found at 3.32 / at 2.0 | right table | LINK found p<=.05, mean r found, true-sum r (lowest..highest)")
for k in range(3):
    for m in("tiny","small","loose","even"):
        for f in(0,.3,.6):
            q=[x for x in P if x["a"][:3]==[k,m,f]]
            if not q: continue
            z=[(x["z"]-mu[k])/sd[k] for x in q]; r=[x["link"][0] for x in q]; t=[x["true"] for x in q]; print(f"{K[k]:10s} {m:5s} {f:.1f} | {len(q)} | {np.mean([x['over'] for x in q]):.3f} | {sum(a>3.32 for a in z)} / {sum(a>2 for a in z)} | {sum(x['right']>.8 for x in q)} | {sum(x['link'][2]<=.05 for x in q)}, {np.mean(r):+.3f}, {np.mean(t):+.3f} ({min(t):+.3f}..{max(t):+.3f})")
for v in("ZL","IT"):
    o=json.load(open(f"lettersum/out_{v}.json")); 
    for nm,c in(("fit, learned (12)",[k for k in o["real"] if k.startswith("fit") and k.split("|")[1] in "012"]),("odd word and fit, learned (24)",[k for k in o["real"] if k[:3]!="sec" and k.split("|")[1] in "012"])):
        B=np.array([[x[k] for k in c] for x in [o["real"]]+o["null"]]); z=(B-B[1:].mean(0))/B[1:].std(0); print(v,nm,"shuffles with a column at 2.2+:",(z[1:].max(1)>=2.2).mean(),"at 2.8+:",(z[1:].max(1)>=2.8).mean(),"| book best",round(z[0].max(),2))
