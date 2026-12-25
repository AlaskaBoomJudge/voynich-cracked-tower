"""Tests A and B of PROTOCOL.md.  python -B handmade/run.py"""
import os, sys, re, random, zipfile, collections, unicodedata
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "drawings"))
from common import read, ok
D = os.path.join(ROOT, "data/raw/rt2026/"); rng = random.Random(1)
def cl(w): return "".join(c for c in unicodedata.normalize("NFC", w.lower()) if c.isalpha())
def near(a, b):
    if min(len(a), len(b)) < 2: return 0            # corrected: one-letter words no longer count (run.txt is the uncorrected run)
    if a == b: return 2
    if abs(len(a) - len(b)) > 1: return 0
    i = 0
    while i < min(len(a), len(b)) and a[i] == b[i]: i += 1
    j = 0
    while j < min(len(a), len(b)) - i and a[-1 - j] == b[-1 - j]: j += 1
    return int(max(len(a), len(b)) - i - j == 1)
# a unit = list of lines; a line = (is paragraph opening, [(word or None, beside a drawing)])
def hand():
    z = zipfile.ZipFile(os.path.join(ROOT, "data/raw/gibberish2022/gibberish_transcriptions.zip")); U = {}
    for n in sorted(z.namelist()):
        L, op = [], True
        for r in z.read(n).decode("utf-8", "replace").splitlines():
            w = [c for c in map(cl, r.split()) if c]
            if not w: op = True; continue
            L.append((op, [(x, False) for x in w])); op = False
        U[n[12:17]] = L
    return U
def voyn(name="ZL", lang=None):
    U = collections.OrderedDict()
    for l in read(name):
        if lang and l["lang"] != lang: continue
        k = len(l["segs"]); row = [(w if ok(w) else None, (i == 0 and si > 0) or (i == len(s) - 1 and si < k - 1)) for si, s in enumerate(l["segs"]) for i, w in enumerate(s)]
        U.setdefault(l["page"], []).append((l["first"], row))
    return {p: L for p, L in U.items() if sum(1 for _, r in L for w, _ in r if w) >= 80}
def wrapped(f, H, tess=False, raw=False):
    t = open(D + f, encoding="utf-8", errors="replace").read()
    if tess: t = "\n".join(re.sub(r"^<[^>]*>", "", x) for x in t.splitlines())
    W = [c for c in map(cl, re.findall(r"[^\W\d_]+", t)) if c][1500:29500]; U = {}; i = k = 0; S = [(sum(len(r) for _, r in L), sorted(sum(len(w) + 1 for w, _ in r) for _, r in L)[len(L) // 2]) for L in H.values()]
    while True:
        n, wd = S[k % len(S)]
        if i + n > len(W): return U
        L, cur = [], []
        for w in W[i:i + n]:
            if cur and sum(len(x) + 1 for x, _ in cur) + len(w) + 1 > wd: L.append((False, cur)); cur = []
            cur.append((w, False))
        L.append((False, cur)); U[k] = L; i += n; k += 1
def native(f, k=25):
    """generated controls with their own line breaks, 25 lines a unit"""
    L = [[c for c in map(cl, re.findall(r"[^\W\d_]+", x)) if c] for x in open(D + f, encoding="utf-8", errors="replace")]; L = [(False, [(w, False) for w in x]) for x in L if x]
    return {i: L[i:i + k] for i in range(0, len(L) - k, k)}
def A(U, reps=200):
    out = []
    for L in U.values():
        rows = [[w for w, _ in r] for _, r in L]; pool = [w for r in rows for w in r if w]
        def cnt(R):
            s = [near(a, b) for r in R for a, b in zip(r, r[1:]) if a and b]; return sum(x > 0 for x in s), sum(x == 1 for x in s), len(s)
        o = cnt(rows); e = [0, 0]
        for _ in range(reps):
            rng.shuffle(pool); it = iter(pool); c = cnt([[next(it) if w else None for w in r] for r in rows]); e[0] += c[0] / reps; e[1] += c[1] / reps
        out.append((o[0], e[0], o[1], e[1], o[2]))
    return out
def B(U, side, reps=200):
    out = []
    for L in U.values():
        lab, let = [], []
        for op, r in L:
            if len(r) < 3: continue
            for i, (w, bes) in enumerate(r):
                if not w or bes: continue
                edge = i == 0 if side == 0 else i == len(r) - 1
                if (i in (0, len(r) - 1)) and not edge: continue
                if edge and op and side == 0: continue
                lab.append(edge); let.append(w[0] if side == 0 else w[-1])
        m = sum(lab)
        if m < 5 or len(lab) - m < 10: continue
        def tv(lb):
            a, b = collections.Counter(), collections.Counter()
            for x, c in zip(lb, let): (a if x else b)[c] += 1
            return sum(abs(a[k] / m - b[k] / (len(lab) - m)) for k in set(let)) / 2
        o = tv(lab); s = lab[:]; v = []
        for _ in range(reps): rng.shuffle(s); v.append(tv(s))
        mu = sum(v) / reps; out.append((o - mu, (o - mu) / ((sum((x - mu) ** 2 for x in v) / reps) ** .5 or 1), sum(x >= o for x in v) / reps))
    return out
def boot(X, f, reps=3000):
    v = sorted(f([rng.choice(X) for _ in X]) for _ in range(reps)); return v[int(.025 * reps)], v[int(.975 * reps)]
ra = lambda i: lambda X: sum(x[i] for x in X) / max(1e-9, sum(x[i + 1] for x in X)); mean = lambda X: sum(x[0] for x in X) / len(X)
def main():
    H = hand(); P = "data__voynich-units__herbal__pliny_the_elder.naturalis_historia.part.5.books_21-25.tess"
    T = [("HANDWRITTEN INVENTED", H), ("Voynich ZL", voyn()), ("Voynich IT", voyn("IT")), ("Voynich RF", voyn("RF")), ("Voynich dialect A", voyn("ZL", "A")), ("Voynich dialect B", voyn("ZL", "B")),
         ("Latin", wrapped(P, H, True)), ("German", wrapped("lm_german.txt", H)), ("Italian", wrapped("data__voynich-units__italian__26166.txt", H)), ("Naibbe cipher", wrapped("data__controls__naibbe__naibbe_caesar_ciphertext_lines.txt", H))] + [(f"fake text {s}", wrapped(f"data__controls__selfcitation__selfcite_seed{s}.txt", H)) for s in (1, 2, 3)] + [(f"fake {s}, own lines", native(f"data__controls__selfcitation__selfcite_seed{s}.txt")) for s in (1, 2, 3)] + [("Naibbe, own lines", native("data__controls__naibbe__naibbe_caesar_ciphertext_lines.txt"))]
    print(f"{'':22s}units  words | A look-alikes: ratio [95%]        without exact doubles   found/expected | B line opening: excess [95%]  units p<.05 | line close: excess [95%]  units p<.05")
    for t, U in T:
        a = A(U); b0, b1 = B(U, 0), B(U, 1); c, d = boot(a, ra(0)), boot(a, ra(2)); e, g = boot(b0, mean), boot(b1, mean)
        print(f"{t:22s}{len(U):4d} {sum(1 for L in U.values() for _, r in L for w, _ in r if w):7d} | {ra(0)(a):5.2f} [{c[0]:.2f}, {c[1]:.2f}]   {ra(2)(a):5.2f} [{d[0]:.2f}, {d[1]:.2f}]   {sum(x[0] for x in a):4d}/{sum(x[1] for x in a):6.1f}"
              f" | {mean(b0):+.3f} [{e[0]:+.3f}, {e[1]:+.3f}] {sum(x[2] < .05 for x in b0):3d}/{len(b0)} | {mean(b1):+.3f} [{g[0]:+.3f}, {g[1]:+.3f}] {sum(x[2] < .05 for x in b1):3d}/{len(b1)}", flush=True)
    print("\nEach writer: look-alikes found/expected, line opening excess (p), line close excess (p)")
    for k, L in H.items():
        a = A({k: L})[0]; x, y = B({k: L}, 0), B({k: L}, 1); f = lambda q: f"{q[0][0]:+.2f} (p {q[0][2]:.2f})" if q else "too few"
        print(f"  {k}  {a[0]:3d}/{a[1]:5.1f}   {f(x):18s} {f(y)}")
if __name__ == "__main__": main()
