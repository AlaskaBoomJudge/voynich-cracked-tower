"""Exploratory follow-up, after seeing run.txt.  Within lines only; line-edge words and words beside drawings left out; dressing undone; dressing against core."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from run_shared import *
from undo import chain, u_y, u_d, u_tall, u_q, u_da
core = chain(u_y, u_d, u_tall, u_q, u_da)
def lines(U, inner, g=lambda w: w):
    """unit -> list of word lists (one per line, or per stretch between gaps)"""
    out = []
    for L in U.values():
        X_ = []
        for op, r in L:
            r = r[1:-1] if inner else r; cur = []
            for w, bes in r + [(None, True)]:
                if w is None or (inner and bes):
                    if len(cur) > 1: X_.append(cur)
                    cur = []
                else: cur.append(g(w) or w)
        for i in range(0, len(X_), 5): out.append(X_[i:i + 5])      # about 5 lines per piece, close to the magic pieces
    return out
def est2(P, f, gap):
    D = []
    for p in P:
        W = [w for l in p for w in l]; n = len(W); ob = [f(l[i], l[i + gap]) for l in p for i in range(len(l) - gap)]
        if n < 5 or not ob: continue
        e = sum(f(W[i], W[j]) for i in range(n) for j in range(i)) / (n * (n - 1) / 2); D.append((sum(ob), e * len(ob), len(ob)))
    v = lambda D: 100 * (sum(d[0] for d in D) - sum(d[1] for d in D)) / sum(d[2] for d in D); b = sorted(v([rng.choice(D) for _ in D]) for _ in range(1000)); return f"{v(D):+5.2f} [{b[25]:+.2f}, {b[974]:+.2f}]"
H = HM.hand(); P_ = "data__voynich-units__herbal__pliny_the_elder.naturalis_historia.part.5.books_21-25.tess"
print("Extra likeness inside lines, points out of 100          1 apart                2 apart                3 apart")
for t, U, inn, g in [("Voynich ZL, all words", HM.voyn(), False, str), ("Voynich ZL, inner words", HM.voyn(), True, str), ("Voynich IT, inner words", HM.voyn("IT"), True, str), ("Voynich RF, inner words", HM.voyn("RF"), True, str), ("  dialect A, inner", HM.voyn("ZL", "A"), True, str), ("  dialect B, inner", HM.voyn("ZL", "B"), True, str),
                     ("Voynich, inner, prefixes undone", HM.voyn(), True, core), ("Latin", HM.wrapped(P_, H, True), True, str), ("German", HM.wrapped("lm_german.txt", H), True, str), ("Naibbe cipher", HM.wrapped("data__controls__naibbe__naibbe_caesar_ciphertext_lines.txt", H), True, str)] + [(f"fake text {s}", HM.wrapped(f"data__controls__selfcitation__selfcite_seed{s}.txt", H), True, str) for s in (1, 2, 3)] + [("38 people inventing", H, True, str)]:
    P = lines(U, inn, g); print(f"  {t:36s}" + "  ".join(est2(P, like, k) for k in (1, 2, 3)), flush=True)
