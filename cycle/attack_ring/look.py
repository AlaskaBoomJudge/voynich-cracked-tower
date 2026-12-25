import json,numpy as np
from collections import defaultdict
D=defaultdict(list)
for l in open("cheap.jsonl"):
    t,o=json.loads(l)
    if t[0]=="voy": print("VOYNICH",t[1],t[3],"ring 40 splits: median %.0f, range %.0f to %.0f, above 0 in %.0f%%"%(np.median(o["ring"]),min(o["ring"]),max(o["ring"]),100*np.mean(np.array(o["ring"])>0)),"hole %.2f"%o["hole"],"twin %.2f same sheet %.2f"%tuple(o["twin"]),"T %.2f"%o["T"])
    else: D[tuple(t[:-1])].append(o)
q=lambda v:"%.2f [%.2f,%.2f]"%(np.median(v),*np.percentile(v,(5,95)))
for k,v in D.items(): print(k,len(v),*(["ring med %.0f [%.0f,%.0f] >0 %.0f%%"%(np.median(x),*np.percentile(x,(5,95)),100*np.mean(x>0))] if (x:=np.array([o.get("ring",np.nan) for o in v]))[0]==x[0] else []),*(["hole",q([o["hole"] for o in v]),"twin",q([o["twin"][0] for o in v]),"sheet",q([o["twin"][1] for o in v])] if "twin" in v[0] else []))
