"""IDEAS 2 and 3. Song: refrains, rhyme between lines, lines as breaths.  Magic speech: how neighbouring words vary."""
from base import *
L = read("ZL"); rng = random.Random(1); D = os.path.join(ROOT, "data/raw/rt2026/")
def other(f, tess=False):
    t = open(D + f, encoding="utf-8", errors="replace").read()
    if tess: t = "\n".join(re.sub(r"^<[^>]*>", "", x) for x in t.splitlines())
    return re.findall(r"[^\W\d_]+", t.lower())[1500:]
V = [w for l in L for s in l["segs"] for w in s]; n = 28000
TX = [("Voynich", V[:n]), ("Voynich, prefixes undone", [core(w) or w for w in V[:n]]), ("Latin herbal", other("data__voynich-units__herbal__pliny_the_elder.naturalis_historia.part.5.books_21-25.tess", True)[:n]), ("German", other("lm_german.txt")[:n]), ("fake text", other("data__controls__selfcitation__selfcite_seed1.txt")[:n])]
print("SONG 1. Refrains: share of words inside a phrase that occurs more than once")
for t, W in TX:
    r = []
    for k in (3, 4, 5):
        c = collections.Counter(tuple(W[i:i + k]) for i in range(len(W) - k + 1)); cov = set()
        for i in range(len(W) - k + 1):
            g = tuple(W[i:i + k])
            if c[g] > 1 and len(set(g)) > 1: cov.update(range(i, i + k))
        r.append(f"{k} words {len(cov)/len(W):6.2%}")
    print(f"   {t:26s}", "   ".join(r))
print("SONG 2. Rhyme: does a line end like the next one, or the one after?  (same last two signs; lines shuffled within page)")
P = collections.OrderedDict()
for l in L:
    w = l["segs"][-1][-1]
    if ok(w): P.setdefault(l["page"], []).append((units(w)[-2:], l["last"], sum(len(units(x)) for s in l["segs"] for x in s), len(l["segs"])))
for gap in (1, 2):
    f = lambda Q: sum(a[0] == b[0] for q in Q for a, b in zip(q, q[gap:])); o = f(P.values()); v = []
    for _ in range(500):
        Q = [q[:] for q in P.values()]; [rng.shuffle(q) for q in Q]; v.append(f(Q))
    m, s, zz = z(o, v); print(f"   {gap} apart: {o} vs {m:.0f} ± {s:.0f}  z {zz:+.1f}")
print("SONG 3. Breath or page width?  Line length in signs as a share of the page's usual line")
A, B = [], []
for q in P.values():
    full = sorted(x[2] for x in q if not x[1] and x[3] == 1)
    if len(full) < 5: continue
    med = full[len(full) // 2]; A += [x / med for x in full]; B += [x[2] / med for x in q if x[1] and x[3] == 1]
short = lambda X: sum(x < .75 for x in X) / len(X)
print(f"   lines inside a paragraph shorter than 3/4 of the page's usual: {short(A):.1%} of {len(A)};  last lines: {short(B):.1%} of {len(B)}")
print("\nMAGIC 1. When two neighbours differ by one sign, where is the change?  (shuffled within page)")
def one(a, b):
    a, b = units(a), units(b)
    if a == b or abs(len(a) - len(b)) > 1 or min(len(a), len(b)) < 2: return None
    i = 0
    while i < min(len(a), len(b)) and a[i] == b[i]: i += 1
    j = 0
    while j < min(len(a), len(b)) - i and a[-1 - j] == b[-1 - j]: j += 1
    if max(len(a), len(b)) - i - j != 1: return None
    return "start" if i == 0 else "end" if j == 0 else "middle"
def tally(LL): return collections.Counter(k for l in LL for a, b in zip(l, l[1:]) if a and b for k in [one(a, b)] if k)
pg = collections.OrderedDict()
for l in L: pg.setdefault(l["page"], []).append([w if ok(w) else None for s in l["segs"] for w in s])
def shuf():
    out = []
    for ls in pg.values():
        f = [w for l in ls for w in l if w]; rng.shuffle(f); it = iter(f); out += [[next(it) if w else None for w in l] for l in ls]
    return out
o = tally([l for ls in pg.values() for l in ls]); S = [tally(shuf()) for _ in range(100)]
for k in ("start", "middle", "end"):
    m, s, zz = z(o[k], [x[k] for x in S]); print(f"   {k:7s} {o[k]:4d} ({o[k]/sum(o.values()):.0%})  shuffled {m:.0f}  ratio {o[k]/m:.2f}  z {zz:+.1f}")
print("MAGIC 2. Runs of 3+ neighbours, each one sign from the last (or the same)")
def runs(LL):
    c = 0
    for l in LL:
        r = 1
        for a, b in zip(l, l[1:] + [None]):
            if a and b and (a == b or one(a, b)): r += 1
            else: c += r >= 3; r = 1
    return c
o = runs([l for ls in pg.values() for l in ls]); m, s, zz = z(o, [runs(shuf()) for _ in range(100)]); print(f"   {o} runs vs {m:.0f} ± {s:.0f}  z {zz:+.1f}")
