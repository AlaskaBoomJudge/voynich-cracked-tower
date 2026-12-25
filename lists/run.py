"""The four features of PROTOCOL.md.  python -X utf8 -B lists/run.py"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from texts import *
ROOT_ = ROOT; sys.path[:0] = [os.path.join(ROOT, "magic")]
from run_shared import HM, like
import random
R = random.Random(5)
def gaps(U, G=(1, 2, 3, 4)):
    """inner words of a line; observed likeness at distance g minus that line's own average pair (exact)"""
    out = []
    for L in U.values():
        row = [0.0] * (2 * len(G))
        for _, r in L:
            r = r[1:-1]; l = []; S = []
            for w, b in r + [(None, True)]:
                if w is None or b: S.append(l); l = []
                else: l.append(w)
            for l in S:
                n = len(l)
                if n < 3: continue
                M = {(i, j): like(l[i], l[j]) for i in range(n) for j in range(i + 1, n)}; m = sum(M.values()) / len(M)
                for k, g in enumerate(G):
                    if n > g: row[2 * k] += sum(M[i, i + g] - m for i in range(n - g)); row[2 * k + 1] += n - g
        out.append(row)
    f = lambda X, k: 100 * sum(x[2 * k] for x in X) / max(1, sum(x[2 * k + 1] for x in X)); B = [[R.choice(out) for _ in out] for _ in range(500)]
    return [(f(out, k), *(lambda v: (v[12], v[487]))(sorted(f(b, k) for b in B))) for k in range(len(G))]
def doubles(U):
    o = e = 0
    for L in U.values():
        W = [w for _, r in L for w, _ in r if w]; c = collections.Counter(W); n = len(W); p = sum(v * (v - 1) for v in c.values()) / (n * (n - 1))
        for _, r in L:
            for (a, _), (b, _) in zip(r, r[1:]):
                if a and b: o += a == b; e += p
    return o, e
def aside(U, k=5):
    out = {}
    for q, L in U.items():
        c = {w for w, _ in collections.Counter(w for _, r in L for w, _ in r if w).most_common(k)}; out[q] = [(op, [(w, b) for w, b in r if w not in c]) for op, r in L]
    return out
def line(t, U):
    a = HM.A(U, 60); a5 = HM.A(aside(U), 60); b0, b1 = HM.B(U, 0, 100), HM.B(U, 1, 100); g = gaps(U); o, e = doubles(U); f = lambda c: f"{c[0]:+5.2f} [{c[1]:+.2f},{c[2]:+.2f}]"
    c = HM.boot(a, HM.ra(0), 800); d = HM.boot(b0, HM.mean, 800); h = HM.boot(b1, HM.mean, 800); s = [HM.ra(0)(a) >= 1, g[1][1] > 0 and g[1][0] > g[0][0], HM.mean(b0) >= .11, o / e >= .5]
    print(f"{t:34s}{len(U):4d}{sum(len(r) for L in U.values() for _, r in L):7d} | {HM.ra(0)(a):4.2f} [{c[0]:.2f},{c[1]:.2f}] {HM.ra(0)(a5):4.2f} | {f(g[0])} {f(g[1])} {g[2][0]:+5.2f} {g[3][0]:+5.2f} | {HM.mean(b0):+.3f} [{d[0]:+.3f},{d[1]:+.3f}] {HM.mean(b1):+.3f} [{h[0]:+.3f},{h[1]:+.3f}] | {o:4d}/{e:6.1f} = {o/e:4.2f} | {''.join('Y' if x else '-' for x in s)}", flush=True)
def roman(n):
    s = ""
    for v, r in ((50, "l"), (40, "xl"), (10, "x"), (9, "ix"), (5, "v"), (4, "iv"), (1, "i")):
        while n >= v: s += r; n -= v
    return s
if __name__ == "__main__":
    print(f"{'':34s}unit  words | 1 look-alikes          common aside | 2 likeness over the line's own average: 1 apart, 2 apart, 3, 4 | 3 line opening, closing | 4 doubled | features shown 1234")
    line("Voynich ZL", HM.voyn()); line("Voynich IT", HM.voyn("IT")); line("Voynich RF", HM.voyn("RF"))
    line("Linnaeus, words", linnaeus()); line("Linnaeus, words and numbers", linnaeus(True)); line("Apicius", apicius())
    W, E = {}, {}
    for m in MSS: W.update(manuscript(m, True)); E.update(manuscript(m, False))
    line("Recipe manuscripts, as written", W); line("Recipe manuscripts, expanded", E)
    for m in MSS:
        U = {q: L for q, L in W.items() if q[0] == m}
        if len(U) >= 8: line("  " + m + " as written", U)
    H = HM.hand(); P = "data__voynich-units__herbal__pliny_the_elder.naturalis_historia.part.5.books_21-25.tess"; LT = HM.wrapped(P, H, True)
    line("Latin prose (Pliny), wrapped", LT); line("German prose, wrapped", HM.wrapped("lm_german.txt", H)); [line(f"self-copying program {s}, own lines", HM.native(f"data__controls__selfcitation__selfcite_seed{s}.txt")) for s in (1, 2, 3)]
    N = [w for L in LT.values() for _, r in L for w, _ in r if len(w) > 4]; i = 0; U = {}
    for p in range(100):
        L = []
        for _ in range(18):
            r = []
            for _ in range(5): r += [(N[i], False), (roman(R.randint(1, 60)), False)]; i += 1
            L.append((False, r))
        U[p] = L
    line("made-up name-number list", U)
