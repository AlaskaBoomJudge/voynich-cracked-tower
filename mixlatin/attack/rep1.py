import json,numpy as np; from scipy import stats
R=[json.loads(l) for l in open("mixlatin/attack/q1.jsonl")]; G={k:[r["o"] for r in R if r["k"]==k] for k in("ZL","IT","jackdaw","kestrel","shuffled")}; print({k:len(v) for k,v in G.items()})
print(f"{'median z':44s}   ZL (range)          IT2a (range)      | Jackdaw mean, top | Kestrel mean, top | writers >= ZL, IT2a median of {len(G['jackdaw'])+len(G['kestrel'])} | shuffled mean, top | bell-curve p ZL, IT2a (worse writer) | same, on logs")
for k in G["ZL"][0]:
    if k=="kinds": continue
    x={g:np.array([o[k] for o in G[g]]) for g in G}; W=np.r_[x["jackdaw"],x["kestrel"]]; m=[np.median(x[g]) for g in("ZL","IT")]; p=[max(stats.t.sf((v-x[g].mean())/x[g].std(ddof=1)/np.sqrt(1+1/len(x[g])),len(x[g])-1) for g in("jackdaw","kestrel")) for v in m]
    L=lambda v:np.log(np.maximum(v,-4)+5); pl=[max(stats.t.sf((L(v)-L(x[g]).mean())/L(x[g]).std(ddof=1)/np.sqrt(1+1/len(x[g])),len(x[g])-1) for g in("jackdaw","kestrel")) for v in m]
    print(f"{k:44s} "+" ".join(f"{np.median(x[g]):6.1f} ({x[g].min():5.1f} to {x[g].max():5.1f})" for g in("ZL","IT"))+" | "+" | ".join(f"{x[g].mean():5.1f} {x[g].max():5.1f}" for g in("jackdaw","kestrel"))+" | "+", ".join(f"{(W>=v).sum():3d}" for v in m)+f" | {x['shuffled'].mean():5.1f} {x['shuffled'].max():5.1f} | "+" ".join(f"{v:.1g}" for v in p)+" | "+" ".join(f"{v:.1g}" for v in pl))
print("\nneighbor pairs up to 3 on, 200 commonest words, seen over expected in percent: same word, 1 sign off, 2 off, 3 or more")
for g in G: q=np.array([100*(np.array(o["kinds"]["seen"])/np.array(o["kinds"]["exp"])-1) for o in G[g]]); print(f"{g:9s}",np.round(q.mean(0),1),"highest",np.round(q.max(0),1))
