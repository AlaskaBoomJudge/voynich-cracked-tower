import os, sys, re, random, collections, importlib.util, functools
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [os.path.join(ROOT, x) for x in ("magic", "drawings")]
s = importlib.util.spec_from_file_location("hm", os.path.join(ROOT, "handmade/run.py")); HM = importlib.util.module_from_spec(s); s.loader.exec_module(HM)
import extract as X
rng = random.Random(3)
@functools.lru_cache(None)
def like(a, b):
    d = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        p, d[0] = d[0], i
        for j, y in enumerate(b, 1): p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (x != y))
    return 1 - d[-1] / max(len(a), len(b))
def magic():
    B, K, R = X.runs(); out = []
    for _, r in R:
        r = r[:]
        while r and (r[0] in K or r[0] in X.SHORT): r.pop(0)
        while r and (r[-1] in K or r[-1] in X.SHORT): r.pop()
        out.append(r)
    return out
M = magic(); SZ = [len(r) for r in M]
def cut(U):
    """cut each page / sample / text into pieces with the magic runs' sizes, never crossing a unit"""
    out = []; k = 0
    for W in U:
        i = 0
        while True:
            fit = [s for s in SZ if s <= len(W) - i]
            if not fit: break
            s = SZ[k % len(SZ)] if SZ[k % len(SZ)] in fit else max(fit); out.append(W[i:i + s]); i += s; k += 1
    return out
flat = lambda U: [[w for _, r in L for w, _ in r if w and len(w) > 1] for L in U.values()]
def dose(P, reps=100, gap=1):
    """per piece: likeness sum, expected, pairs; look-alikes, exp; first letter, exp; last two, exp"""
    F = [like, lambda a, b: HM.near(a, b) > 0, lambda a, b: a[0] == b[0], lambda a, b: a[-2:] == b[-2:]]; out = []
    for W in P:
        n = len(W); pr = [[f(W[i], W[i + gap]) for i in range(n - gap)] for f in F]
        # exact expectation under shuffling: mean over all ordered pairs of different places
        row = []
        for f, o in zip(F, pr):
            e = sum(f(W[i], W[j]) for i in range(n) for j in range(i)) / (n * (n - 1) / 2) * (n - gap); row += [sum(o), e]
        out.append(row + [n - gap])
    return out
def est(D):
    n = sum(d[-1] for d in D); r = lambda i: sum(d[i] for d in D) / max(1e-9, sum(d[i + 1] for d in D)); return [(sum(d[0] for d in D) - sum(d[1] for d in D)) / n, r(2), r(4), r(6)]
def ci(D, reps=2000):
    B = [est([rng.choice(D) for _ in D]) for _ in range(reps)]; o = est(D); return [(o[k], *[sorted(b[k] for b in B)[int(q * reps)] for q in (.025, .975)]) for k in range(4)]
def texts():
    H = HM.hand(); P = "data__voynich-units__herbal__pliny_the_elder.naturalis_historia.part.5.books_21-25.tess"; w = lambda f, t=False: cut(flat(HM.wrapped(f, H, t)))
    return [("REAL MAGIC WORDS", M), ("Voynich ZL", cut(flat(HM.voyn()))), ("Voynich IT", cut(flat(HM.voyn("IT")))), ("Voynich dialect A", cut(flat(HM.voyn("ZL", "A")))), ("Voynich dialect B", cut(flat(HM.voyn("ZL", "B")))), ("38 people inventing", cut(flat(H))),
            ("Latin", w(P, True)), ("German", w("lm_german.txt")), ("Italian", w("data__voynich-units__italian__26166.txt")), ("Naibbe cipher", w("data__controls__naibbe__naibbe_caesar_ciphertext_lines.txt"))] + [(f"fake text {s}", w(f"data__controls__selfcitation__selfcite_seed{s}.txt")) for s in (1, 2, 3)]
