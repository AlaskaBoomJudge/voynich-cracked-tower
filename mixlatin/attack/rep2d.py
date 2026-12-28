import json,numpy as np; from collections import defaultdict
R=[json.loads(l) for l in open("mixlatin/attack/q2d.jsonl")]; print(len(R),"texts. found = the builder's own rule. z = his test 1, common words, run (Voynich median 12.1); later = without the next word"); 
for key in((5,),(5,3,4),(5,1)):
    D=defaultdict(list)
    for r in R: D[tuple(r["n"][i] for i in key)].append(r)
    for k,X in sorted(D.items(),key=str): P=np.array([r["p"] for r in X]); z=np.array([r["z"][1] for r in X]); print(f"{' '.join(map(str,k)):18s} n {len(X):2d} found by test 1, 2, 3, any: {' '.join(str(v) for v in (P<=.05/3).sum(0))}  {(P.min(1)<=.05/3).sum()} | z median {np.median(z):5.1f} lowest {z.min():5.1f}, at or below 12.1: {(z<=12.1).sum()} | later {np.median([r['late'] for r in X]):5.1f} | commonest word {np.mean([r['top'] for r in X]):.3f}, different words {np.mean([r['types'] for r in X]):.2f}")
    print()
