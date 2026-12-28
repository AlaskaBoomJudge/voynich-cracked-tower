import json,numpy as np; from itertools import combinations
R=[json.loads(l) for l in open("mixlatin/attack/q3.jsonl")]; G={f:[r["o"] for r in R if r["k"]==f] for f in("ZL","IT","jackdaw","kestrel")}; W=np.array([o["plain"] for f in("jackdaw","kestrel") for o in G[f]])
for f in("ZL","IT"):
    X=G[f]; g=lambda k:np.array([o[k] for o in X]); print(f"{f}: {len(X)} seeds. their searched subset z median {np.median(g('their')):.1f} ({g('their').min():.1f} to {g('their').max():.1f}); with a word skipped {np.median(g('skipped')):.1f}; ALL words, no subset {np.median(g('plain')):.1f} ({g('plain').min():.1f} to {g('plain').max():.1f}); random half {np.median(g('half')):.1f} ({g('half').min():.1f} to {g('half').max():.1f}); writers, all words: mean {W.mean():.1f}, highest {W.max():.1f}, at or above: {(W>=np.median(g('plain'))).sum()}/{len(W)}")
def c(a,b): A=dict(zip(a["T"],a["R"])); B=dict(zip(b["T"],b["R"])); k=[w for w in A if w in B]; return np.corrcoef([A[w] for w in k],[B[w] for w in k])[0,1]
for f in("ZL","IT"): print(f"same {f}, other seed: likeness of the picked set (correlation) {np.mean([c(a,b) for a,b in combinations(G[f],2)]):.2f}")
print(f"ZL against IT2a: {np.mean([c(a,b) for a in G['ZL'] for b in G['IT']]):.2f}")
