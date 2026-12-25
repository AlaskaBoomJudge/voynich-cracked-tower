import json,os,sys
from collections import defaultdict
import numpy as np
R=[json.loads(l) for f in("practice.jsonl","practice_half.jsonl") if os.path.exists(f) for l in open(f,encoding="utf8")]
print("errors",sum("err" in r for r in R)); R=[r for r in R if "err" not in r]; M={}
for g in dict.fromkeys(r["g"] for r in R):
    N=[r for r in R if r["g"]==g and r["cl"]=="no"]; 
    if len(N)<10: continue
    M[g]={}
    for t in("ring","states"):
        v=np.array([r[t] for r in N]); M[g][t]=max(0,v.max()); w=sorted(N,key=lambda r:-r[t])[:3]; print(f"\n== {g} {t}: {len(N)} no-cycle cases, above 0: {(v>0).mean():.0%}, median {np.median(v):.0f}, mark {M[g][t]:.1f}; worst:",[(os.path.basename(r['k']),round(r[t],1)) for r in w])
    print(" picture-kind clumps:",[(round(r["ring"]),round(r["states"])) for r in R if r["g"]==g and r["cl"]=="kinds"])
    for k in("wheel","unrelated"):
        for K in(4,7,12,28):
            o=[]
            for s in(.3,.5,.7,.9):
                q=[r for r in R if r["g"]==g and r["k"]==k and r.get("K")==K and r["share"]==s]
                if q: o.append(f"{s:.0%}: ring {np.mean([r['ring']>M[g]['ring'] for r in q]):.0%} states {np.mean([r['states']>M[g]['states'] for r in q]):.0%} either {np.mean([r['ring']>M[g]['ring'] or r['states']>M[g]['states'] for r in q]):.0%} (K~{np.median([r['Khat'] for r in q]):.0f})")
            if o: print(f" {k} {K:2d} settings | "+" | ".join(o))
    for mv in("page","irr","sheet"):
        print("  step",mv,*[f"{od} {np.mean([r['ring']>M[g]['ring'] or r['states']>M[g]['states'] for r in q]):.0%}" for od in("in","shuf") if (q:=[r for r in R if r['g']==g and r['cl']=='yes' and r['share']>=.7 and r['move']==mv and r['order']==od])])
json.dump(M,open("marks.json","w"))
