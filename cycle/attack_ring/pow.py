from collections import defaultdict
import json,numpy as np
M=json.load(open("../ring/marks.json")); D=defaultdict(list)
for l in open("power.jsonl"): t,o=json.loads(l); D[tuple(t[:4])].append((o["ring"]>M[t[0]]["ring"],o["states"]>M[t[0]]["states"]))
for k,v in sorted(D.items()): v=np.array(v); print(k,len(v),"ring %.0f%% states %.0f%% either %.0f%%"%(*100*v.mean(0),100*v.any(1).mean()))
print("ring only, middle of 5 splits, at the study's marks")
D=defaultdict(list)
for l in open("cheap.jsonl"):
    t,o=json.loads(l)
    if t[0]=="med": D[t[1],t[2],t[5]].append((o["ring"]>M[t[1]]["ring"],o["ring"]>{"1A":-12,"23B":-6}[t[1]]))
for k,v in D.items(): print(k,"found %.0f%%, scores above the Voynich %.0f%%"%tuple(100*np.mean(v,0)))
