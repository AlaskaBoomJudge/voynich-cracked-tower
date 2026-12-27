"""Dull causes: page length, the AI copy (whole sheets share one), the sorted-order trend, today's neighbors."""
import sys; sys.path.insert(0,"surprise_sorted")
import io,contextlib
src=open("surprise_sorted/run.py",encoding="utf8").read().split("for plain in (0,1):")[0]; exec(src)
import re
fold=json.load(open("surprise_sorted/folds.json"))
rows=[]
for u in D:
    h=defaultdict(list)
    for p in u["pages"]: h[pk(p)[0]].append(p)
    for f_,ps in h.items():
        x=[y for p in ps for y in words(p,1)]
        if len(x)>=25: rows.append(dict(s=u["k"],g=u["g"],an=u["an"],f=f_,y=np.mean(x),n=np.log(np.mean([len(R[p]) for p in ps])),k=fold[ps[0]] if fold else 0))
c=Counter(r["s"] for r in rows); rows=[r for r in rows if c[r["s"]]==2]
def resid(use):
    y=np.array([r["y"] for r in rows]); X=[np.array([r["g"]==g for r in rows],float) for g in {r["g"] for r in rows}]
    if "n" in use: X.append(np.array([r["n"] for r in rows]))
    if "k" in use: X+=[np.array([r["k"]==k for r in rows],float) for k in range(1,8)]
    X=np.array(X).T; return y-X@np.linalg.lstsq(X,y,rcond=None)[0]
S=np.array([r["s"] for r in rows]); GG=np.array([r["g"] for r in rows])
def run(y,lab,within=None):
    i=[np.where(S==s)[0] for s in dict.fromkeys(S)]; obs=np.mean([abs(y[a]-y[b]) for a,b in i]); key=GG if within is None else within; n=[]
    for _ in range(5000):
        z=y.copy()
        for g in set(key): q=np.where(key==g)[0]; z[q]=y[rng.permutation(q)]
        n.append(np.mean([abs(z[a]-z[b]) for a,b in i]))
    print(f"{lab:44s} halves {obs:.3f}, dealt {np.mean(n):.3f}, p {np.mean(np.array(n)<=obs+1e-12):.4f}")
run(resid(""),"middle words"); run(resid("n"),"page length out"); run(resid("nk"),"page length and AI copy out")
if fold: run(resid("n"),"dealt only among leaves rated by the same copy",np.array([f"{r['g']}{r['k']}" for r in rows]))
y=resid("n"); B={r["f"]:(y[i],r["g"],r["s"]) for i,r in enumerate(rows)}; nb=[abs(B[f][0]-B[f+1][0]) for f in B if f+1 in B and B[f][1]==B[f+1][1] and B[f][2]!=B[f+1][2]]
print(f"next leaf in today's book, same group, other sheet: {np.mean(nb):.3f} apart ({len(nb)} pairs)")
