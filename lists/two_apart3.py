"""Decisive null: each line keeps its own inner words; order obeys (i) the kind-of-word neighbour rules at the real strength
and (ii) dislike of a look-alike neighbour, tuned until likeness ONE apart matches the book.  Is likeness TWO apart then explained?"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from two_apart2 import *
for nme in ("ZL", "IT"):
    P = rows(nme); s = scorer(P, [(cl, cl), (right, left)]); r1, r2, r3, r4 = (extra(P, g) for g in (1, 2, 3, 4)); jr = info(P, cl, cl)
    print(f"\n{nme} real: 1 apart {r1:+.2f}  2 apart {r2:+.2f}  3 apart {r3:+.2f}  4 apart {r4:+.2f}   class info {jr:.3f}", flush=True)
    for b in (0.0, 0.25, 0.5, 1.0):
        lo, hi = 0.0, 12.0
        for _ in range(6):
            mid = (lo + hi) / 2; f = functools.lru_cache(None)(lambda x, y: b * s(x, y) - mid * like(x, y)); v = np.mean([extra(inline(P, f, 25), 1) for _ in range(2)])
            lo, hi = (mid, hi) if v > r1 else (lo, mid)
        lam = (lo + hi) / 2; f = functools.lru_cache(None)(lambda x, y: b * s(x, y) - lam * like(x, y)); Q = [inline(P, f, 40) for _ in range(12)]
        print(f"  kind rules x{b:.2f}, look-alike dislike {lam:4.1f}: " + "  ".join(f"{g} apart {np.mean([extra(q, g) for q in Q]):+.2f} ± {np.std([extra(q, g) for q in Q]):.2f}" for g in (1, 2, 3, 4)) + f"   class info {np.mean([info(q, cl, cl) for q in Q]):.3f}", flush=True)
