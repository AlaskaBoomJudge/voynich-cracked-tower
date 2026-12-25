import json,numpy as np
from collections import defaultdict
M=json.load(open("marks.json"))
D=defaultdict(list)
for l in open("voynich_inj.jsonl"): t,o=json.loads(l); D[t[2],t[0]].append((round(o["ring"]),round(o["states"]),o["ring"]>M[t[2]]["ring"] or o["states"]>M[t[2]]["states"]))
for k,v in sorted(D.items()): print(k,"found %.0f%%"%(100*np.mean([x[2] for x in v])),"ring",[x[0] for x in v],"states",[x[1] for x in v])
try:
    D=defaultdict(list)
    for l in open("voynich_geo.jsonl"): t,o=json.loads(l); D[t[2],t[0]].append(o["geo"])
    for l in open("voynich_real.jsonl"): t,o=json.loads(l); D[t[2],"VOYNICH "+t[1]].append(o["geo"])
    for k,v in sorted(D.items()): print(k," ".join(f"{q} {np.median([x[q] for x in v]):.2f} [{np.percentile([x[q] for x in v],5):.2f},{np.percentile([x[q] for x in v],95):.2f}]" for q in("twin","same_sheet","other_quire","opposition","order_agree")))
except FileNotFoundError: pass
