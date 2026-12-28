import json,numpy as np; from collections import defaultdict
R=[json.loads(l) for l in open("mixlatin/attack/q4kept.jsonl")]; ks=list(R[0]["o"]); D=defaultdict(list); M="lags 2-10, top pattern"; BAR=3.9
for r in R:
    n=r["n"]; D[n[0] if n[0] in("ZL","IT") else f"fresh {n[4]} {n[3]} in {n[1]}" if n[0]=="fresh" else " ".join(map(str,n[:-1]))].append(r["o"])
W=np.array([o[M] for k in("null jackdaw","null kestrel") for o in D[k]]); print(f"picked measure: {M}, bar {BAR}. {len(W)} kept writers: mean {W.mean():.1f}, sd {W.std():.1f}, highest {W.max():.1f}, over the bar {(W>BAR).sum()}")
for g,X in sorted(D.items()): z=np.array([o[M] for o in X]); print(f"{g:34s} median {np.median(z):6.1f} ({z.min():5.1f} to {z.max():5.1f}) found {(z>BAR).sum()}/{len(z)}, above every kept writer {(z>W.max()).sum()} | 'pairs over 2.5' {np.median([o[ks[4]] for o in X]):5.1f} | 'sum' {np.median([o[ks[0]] for o in X]):5.1f}")
