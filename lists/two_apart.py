"""Is 'more alike two apart' a pattern of its own, or a by-product of side-by-side rules?
Null: keep every page's own words, but rearrange them so that only NEIGHBOUR rules hold (which kind of word follows which kind).
Method: Metropolis swaps of words within a page's inner positions, scored by the book-wide neighbour preferences.
The measured neighbour table of the rearranged pages is compared with the real one to be sure the rules were reproduced."""
import os, sys, math; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [os.path.join(ROOT, "magic"), os.path.join(ROOT, "ideas"), os.path.join(ROOT, "drawings")]
from run_shared import *
from undo import units
import numpy as np
R = random.Random(11)
def rows(name="ZL", lang=None):
    """page -> stretches of inner words (no line-edge words, none beside drawings or unreadable words)"""
    out = []
    for L in HM.voyn(name, lang).values():
        X_ = []
        for op, r in L:
            cur = []
            for w, bes in r[1:-1] + [(None, True)]:
                if w is None or bes:
                    if len(cur) > 1: X_.append(cur)
                    cur = []
                else: cur.append(w)
        if sum(map(len, X_)) >= 40: out.append(X_)
    return out
def right(w): u = units(w); return "R" + u[-2:]           # what the next word meets
def left(w): u = units(w); return "L" + u[:2]             # what the previous word meets
def extra(P, gap, f=like):
    s = e = n = 0
    for p in P:
        W = [w for l in p for w in l]; c = collections.Counter(W); N = len(W); K = list(c)
        tot = sum(c[a] * c[b] * f(a, b) for i, a in enumerate(K) for b in K[:i]) + sum(c[a] * (c[a] - 1) / 2 for a in K)
        m = tot / (N * (N - 1) / 2); o = [f(l[i], l[i + gap]) for l in p for i in range(len(l) - gap)]
        s += sum(o); e += m * len(o); n += len(o)
    return 100 * (s - e) / n
def table(P, A, B):
    J, a, b = collections.Counter(), collections.Counter(), collections.Counter()
    for p in P:
        for l in p:
            for x, y in zip(l, l[1:]): J[A(x), B(y)] += 1; a[A(x)] += 1; b[B(y)] += 1
    n = sum(J.values()); return J, a, b, n
def scorer(P, kinds):
    """log preference, smoothed, one table per pair of feature kinds"""
    T = []
    for A, B in kinds:
        J, a, b, n = table(P, A, B); T.append((A, B, {k: math.log((J[k] + 2) / (a[k[0]] * b[k[1]] / n + 2)) for k in J}, a, b, n))
    def s(x, y):
        v = 0
        for A, B, D, a, b, n in T:
            k = (A(x), B(y)); v += D[k] if k in D else math.log(2 / (a[k[0]] * b[k[1]] / n + 2))
        return v
    return functools.lru_cache(None)(s)
def rearr(P, sc, sweeps, boost=1.0):
    out = []
    for p in P:
        q = [l[:] for l in p]; pos = [(i, j) for i, l in enumerate(q) for j in range(len(l))]
        f = [w for l in q for w in l]; R.shuffle(f)
        for (i, j), w in zip(pos, f): q[i][j] = w
        def loc(i, j):
            l = q[i]; return (sc(l[j - 1], l[j]) if j else 0) + (sc(l[j], l[j + 1]) if j + 1 < len(l) else 0)
        for _ in range(sweeps * len(pos)):
            (a, b), (c, d) = R.choice(pos), R.choice(pos)
            if (a, b) == (c, d) or q[a][b] == q[c][d]: continue
            adj = a == c and abs(b - d) == 1; o = loc(a, b) + loc(c, d) - (sc(q[a][min(b, d)], q[a][max(b, d)]) if adj else 0)
            q[a][b], q[c][d] = q[c][d], q[a][b]
            n = loc(a, b) + loc(c, d) - (sc(q[a][min(b, d)], q[a][max(b, d)]) if adj else 0)
            if n < o and R.random() >= math.exp(boost * (n - o)): q[a][b], q[c][d] = q[c][d], q[a][b]
        out.append(q)
    return out
def info(P, A, B):
    J, a, b, n = table(P, A, B); return sum(v / n * math.log2(v * n / a[k[0]] / b[k[1]]) for k, v in J.items())
def simbin(x): return "ABCDEFGHIJ"[0]
if __name__ == "__main__":
    for nme, lg in (("ZL", None), ("IT", None), ("ZL", "A"), ("ZL", "B")):
        P = rows(nme, lg); print(f"\n{nme} {lg or 'whole book'}: {len(P)} pages, {sum(len(l) for p in P for l in p)} inner words", flush=True)
        show = lambda t, Q: print(f"  {t:52s} 1 apart {np.mean([extra(q, 1) for q in Q]):+.2f}  2 apart {np.mean([extra(q, 2) for q in Q]):+.2f} ± {np.std([extra(q, 2) for q in Q]):.2f}  3 apart {np.mean([extra(q, 3) for q in Q]):+.2f}   join info {np.mean([info(q, right, left) for q in Q]):.3f}", flush=True)
        show("real", [P])
        z = scorer(P, []); show("shuffled within page", [rearr(P, lambda x, y: 0, 1) for _ in range(6)])
        s1 = scorer(P, [(right, left)]); show("only end-to-start rule", [rearr(P, s1, 25) for _ in range(6)])
        whole = lambda w: "W" + units(w)[:2] + "-" + units(w)[-2:]; cl = lambda w: "C" + units(w)[:1] + units(w)[-1:]
        s2 = scorer(P, [(cl, cl)]); show("rule on both ends of both words", [rearr(P, s2, 25) for _ in range(6)])
