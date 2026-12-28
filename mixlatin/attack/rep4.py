import json,sys,numpy as np; from collections import defaultdict
R=[json.loads(l) for l in open(f"mixlatin/attack/q4{sys.argv[1]}.jsonl")]; ks=list(R[0]["o"]); D=defaultdict(list)
for r in R: D[" ".join(map(str,r["n"][:-1])) or r["n"][0]].append(r["o"])
W=[o for k in("null jackdaw","null kestrel") for o in D[k]]
if len(sys.argv)>2: thr=json.load(open("mixlatin/attack/thr.json"))
else: thr={k:float(np.mean([o[k] for o in W])+2*np.std([o[k] for o in W])) for k in ks}; json.dump(thr,open("mixlatin/attack/thr.json","w"))
print("found = above writers' mean + 2 sd on the build texts")
for k in ks: print(f"{k:26s} bar {thr[k]:5.1f} | "+" | ".join(f"{g.replace('null ','').replace('case ','').replace(' one','')}: {np.median([o[k] for o in X]):.1f} {sum(o[k]>thr[k] for o in X)}/{len(X)}" for g,X in sorted(D.items())))
