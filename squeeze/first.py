from groups import *
A,P=load(); G=defaultdict(list)
for d in P: G[d["grp"]].append(d)
print("pages",len({d["p"] for d in P}))
for k,v in G.items():
    g=np.array([d["g"] for d in v]); print(f"{k:9s} n {len(v):6d} pages {len({d['p'] for d in v}):4d} mean {g.mean():.2f} median {np.median(g):.2f} touch {(g<.04).mean():.2f} 10-90% {np.percentile(g,10):.2f}-{np.percentile(g,90):.2f} fit {np.median([d['sure'] for d in v]):.2f}")
