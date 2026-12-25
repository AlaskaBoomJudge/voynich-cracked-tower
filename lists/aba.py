"""Exact repeats at each distance (their fact F8), against every pair of the same line, and our likeness score
with exact repeats taken out.  Also with their corrected signs (j>d, g>m, b>n; c, h, I alone >e).  python -X utf8 -B lists/aba.py"""
import os, sys, re; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from run import *
def seqs(U, inner=True):
    for q, L in U.items():
        S = []
        for _, r in L:
            r = r[1:-1] if inner else r; l = []
            for w, b in list(r) + [(None, True)]:
                if w is None or b: S.append(l); l = []
                else: l.append(w)
        yield [l for l in S if len(l) >= 3]
def score(U, kind, G=(1, 2, 3, 4)):
    P = []
    for S in seqs(U):
        row = []
        for g in G:
            o = e = n = 0
            for l in S:
                k = len(l)
                if k <= g: continue
                if kind == "same": v = [(j - i, float(l[i] == l[j])) for i in range(k) for j in range(i + 1, k)]
                else: v = [(j - i, like(l[i], l[j])) for i in range(k) for j in range(i + 1, k) if l[i] != l[j]]
                a = [x for d, x in v if d == g]
                if not a: continue
                o += sum(a); e += len(a) * sum(x for _, x in v) / len(v); n += len(a)
            row.append((o, e, n))
        P.append(row)
    def f(X, k): o, e, n = (sum(x[k][i] for x in X) for i in range(3)); return o / e if kind == "same" and e else 100 * (o - e) / max(n, 1)
    B = [[R.choice(P) for _ in P] for _ in range(400)]; out = []
    for k in range(len(G)):
        v = sorted(f(b, k) for b in B); out.append(f"{f(P,k):+5.2f} [{v[10]:+.2f},{v[389]:+.2f}]" + (f" n={sum(x[k][0] for x in P):.0f}" if kind == "same" else ""))
    return "  ".join(f"{x:26s}" for x in out)
def fix(w):
    if not w: return w
    w = w.replace("j", "d").replace("g", "m").replace("b", "n"); return re.sub(r"(?<![cs])h", "e", re.sub(r"c(?![hktpf])", "e", w)) if not re.search("c[ktpf]h", w) else w
if __name__ == "__main__":
    W = {}
    for m in MSS: W.update(manuscript(m, True))
    V = HM.voyn(); H = HM.hand()
    T = [("Voynich ZL", V), ("Voynich IT", HM.voyn("IT")), ("ZL, their corrected signs", {q: [(o, [(fix(w), b) for w, b in r]) for o, r in L] for q, L in V.items()}), ("Linnaeus, words", linnaeus()), ("Apicius", apicius()), ("Recipe manuscripts", W), ("German prose", HM.wrapped("lm_german.txt", H)),
         ("Latin prose", HM.wrapped("data__voynich-units__herbal__pliny_the_elder.naturalis_historia.part.5.books_21-25.tess", H, True))] + [(f"self-copying program {s}", HM.native(f"data__controls__selfcitation__selfcite_seed{s}.txt")) for s in (1, 2, 3)]
    for k, t in (("same", "EXACT repeats, times the line's own rate (1 = no preference)"), ("like", "Likeness with exact repeats taken out, points in 100")):
        print("\n" + t + "\n" + " " * 28 + "".join(f"{g} apart".ljust(28) for g in (1, 2, 3, 4)))
        for n, U in T: print(f"{n:28s}{score(U, k)}", flush=True)
