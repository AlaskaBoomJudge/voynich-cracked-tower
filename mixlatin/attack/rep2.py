import json,numpy as np; from collections import defaultdict
R=[json.loads(l) for l in open("mixlatin/attack/q2.jsonl")]; ks=["their test, run","their test without the next word","2 and 3 on, all","2 to 6 on, all","2 to 6 on, no 1-sign neighbors","far 2-6"]
N={g:[r["o"] for r in R if r["n"][:2]==["null",g]] for g in("ZL","IT","jackdaw","kestrel")}; W=N["jackdaw"]+N["kestrel"]; top={k:max(o[k] for o in W) for k in ks}; top["their test without the next word"]=max(top["their test without the next word"],4.4)
print("columns:",ks); print("ZL  ",[round(N["ZL"][0][k],1) for k in ks],"\nIT2a",[round(N["IT"][0][k],1) for k in ks],f"\n{len(W)} writers, mean",[round(np.mean([o[k] for o in W]),1) for k in ks],"highest",[round(top[k],1) for k in ks])
for key,nm in(((3,4,5),"share, mix, codes"),((1,5),"filler, codes"),((1,3,4,5),"filler, share, mix, codes")):
    D=defaultdict(list)
    for r in R:
        if r["n"][0]=="case": D[tuple(r["n"][i] for i in key)].append(r["o"])
    print(f"\n{nm:34s} n | their test, run: median, lowest; at or below ZL's 12.1; at or above 9.1 (would pass) | then median (above highest writer) of each other column")
    for k,X in sorted(D.items(),key=str): z=np.array([o[ks[0]] for o in X]); print(f"{' '.join(map(str,k)):34s} {len(X):2d} | {np.median(z):5.1f} {z.min():5.1f}  {(z<=12.1).sum():2d}  {(z>=9.1).sum():2d} | "+" | ".join(f"{np.median([o[c] for o in X]):5.1f} ({sum(o[c]>top[c] for o in X):2d})" for c in ks[1:]))
