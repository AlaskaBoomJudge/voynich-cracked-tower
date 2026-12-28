import json,numpy as np; from collections import defaultdict
D=defaultdict(list)
for r in map(json.loads,open("mixlatin/attack/q5.jsonl")): n=r["n"]; D[f"fresh {n[5]} {n[3]} {n[4]}" if n[0]=="fresh" else f"builder {n[2]} {n[3]} {n[4]}"].append(r)
print("sharper measure; Voynich ZL 0.4 (-0.2 to 0.7), IT2a 2.7 (2.5 to 3.1); highest of 48 kept writers 7.0")
for g,X in sorted(D.items()): z=np.array([r["z"] for r in X]); print(f"{g:28s} median {np.median(z):6.1f} lowest {z.min():5.1f}, over the bar 3.9: {(z>3.9).sum()}/{len(z)}, over every writer {(z>7.0).sum()}"+(f" | if the real words were known: {[round(r['known'],1) for r in X]}" if "known" in X[0] else ""))
R=[json.loads(l) for l in open("mixlatin/attack/q2c.jsonl")] if __import__("os").path.exists("mixlatin/attack/q2c.jsonl") else []; D=defaultdict(list)
for r in R: D[" ".join(map(str,r["n"][2:5]))].append(r)
print("\nbuilder's kept texts: his test 1 (common words, run) | the same without the next word (Voynich -0.7 and 0.6, highest of 128 writers 4.4)")
for g,X in sorted(D.items()): a=np.array([r["a"][1] for r in X]); b=np.array([r["b"][1] for r in X]); print(f"{g:20s} n {len(X)} median {np.median(a):5.1f} lowest {a.min():5.1f} | {np.median(b):5.1f} lowest {b.min():5.1f}, above every writer {(b>4.4).sum()}/{len(b)}")
