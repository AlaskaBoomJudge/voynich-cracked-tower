"""Tougher null: every LINE keeps its own inner words; only their order changes.
(a) any order, (b) order obeying the neighbour rules (both ends of both words, plus end-to-start), fitted book-wide.
Then the same measure with the words re-spelled in other alphabets."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from two_apart import *
def inline(P, sc, sweeps, boost=1.0):
    out = []
    for p in P:
        q = []
        for l in p:
            l = l[:]; R.shuffle(l); n = len(l); T = lambda x: sum(sc(a, b) for a, b in zip(x, x[1:])); cur = T(l)
            for _ in range(sweeps * n):
                i, j = R.randrange(n), R.randrange(n)
                if i == j: continue
                l[i], l[j] = l[j], l[i]; new = T(l)
                if new < cur and R.random() >= math.exp(boost * (new - cur)): l[i], l[j] = l[j], l[i]
                else: cur = new
            q.append(l)
        out.append(q)
    return out
cl = lambda w: "C" + units(w)[:1] + units(w)[-1:]
def summary(t, real, nulls, gaps=(1, 2, 3, 4)):
    s = f"  {t:46s}"
    for g in gaps:
        v = [extra(q, g) for q in nulls]; s += f" {g}: {np.mean(v):+.2f} ± {np.std(v):.2f}" if len(v) > 1 else f" {g}: {v[0]:+.2f}       "
    print(s, flush=True)
# alphabets -------------------------------------------------------------
def joined(w): return units(w)
def currier(w):
    for a, b in (("iiin", "1"), ("iin", "M"), ("in", "N"), ("iir", "2"), ("ir", "3"), ("cth", "Q"), ("ckh", "X"), ("cph", "W"), ("cfh", "Y"), ("ch", "S"), ("sh", "Z"), ("eee", "5"), ("ee", "4")): w = w.replace(a, b)
    return w
STROKE = {"o": "co", "a": "ci", "e": "c", "y": "cj", "d": "cq", "s": "cs", "i": "i", "n": "ij", "r": "is", "l": "iq", "m": "ig", "g": "cg", "h": "h", "c": "c", "k": "ll", "t": "lL", "f": "lp", "p": "Lp", "q": "4", "x": "x"}
def strokes(w): return "".join(STROKE.get(c, c) for c in w)
def consonant(w): return re.sub(r"[eoayi]", "", joined(w)) or joined(w)[0]
if __name__ == "__main__":
    for nme in ("ZL", "IT", "RF"):
        P = rows(nme); print(f"\n{nme}: extra likeness by distance; null keeps each line's own words"); summary("real", P, [P])
        summary("(a) line's words in any order", P, [inline(P, lambda a, b: 0, 0) for _ in range(12)])
        s = scorer(P, [(cl, cl), (right, left)])
        for b in (1.0, 2.0): Q = [inline(P, s, 40, b) for _ in range(12)]; summary(f"(b) neighbour rules obeyed, strength {b}", P, Q)
        print(f"     join info: real {info(P, right, left):.3f}, null {np.mean([info(q, right, left) for q in Q]):.3f};  class info: real {info(P, cl, cl):.3f}, null {np.mean([info(q, cl, cl) for q in Q]):.3f}", flush=True)
    print("\nOther alphabets, ZL: real minus the same line's words in any order")
    P = rows()
    for t, f in (("EVA letters", str), ("joined signs", joined), ("Currier style, big units", currier), ("pen strokes", strokes), ("without o a e y i", consonant)):
        X_ = [[[f(w) for w in l] for l in p] for p in P]; N = [inline(X_, lambda a, b: 0, 0) for _ in range(8)]; s = f"  {t:28s}"
        for g in (1, 2, 3, 4): v = [extra(q, g) for q in N]; d = extra(X_, g) - np.mean(v); s += f"  {g}: {d:+.2f} (z {d/np.std(v):+.1f})"
        print(s, flush=True)
