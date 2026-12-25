import sys; sys.argv=[sys.argv[0],"voynich"]
from practice6 import *
import practice6
for w in ("ZL","IT"):
    A=[p for p in pages(w) if p["hand"] in "123" and sum(len(l[0]) for l in p["lines"])>=40]
    for h in ("123","1","23","2","3"):
        Q=prep([dict(p) for p in A if p["hand"] in h]); p,z,lag=lines_test(Q); u=pages_test(Q)
        ex=sum(q["raw"][:,0].sum() for q in Q)/sum(q["raw"][:,1].sum() for q in Q)
        s=f"{w} scribes {h:3s} pages {len(Q):3d} lines {sum(len(q['r']) for q in Q)} | look-alikes in a line, seen/expected {ex:.2f} | LINES p {p:.4f} z {z:5.2f}, likeness 1..6 lines apart {' '.join(f'{x:+.3f}' for x in lag)}"
        if u: s+=f" | PAGES p {u[0]:.4f} z {u[1]:5.2f} corr other sheet {u[2]:+.2f} (n {u[4]}), front/back of a leaf {u[3]:+.2f}"
        say(s)
    if w=="ZL": practice6.V=A
    else: practice6.V=A
    zs=[lines_test(prep(shuf(np.random.default_rng(900+i))),500)[1] for i in range(24)]; say(f"{w}: 24 books of its own lines shuffled inside pages, LINES z: middle {np.median(zs):.2f}, highest {max(zs):.2f}")
