"""Controls for ideas 3 and 4."""
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from song_charm import *
def plain(a, b):
    if a == b or abs(len(a) - len(b)) > 1 or min(len(a), len(b)) < 2: return False
    i = 0
    while i < min(len(a), len(b)) and a[i] == b[i]: i += 1
    j = 0
    while j < min(len(a), len(b)) - i and a[-1 - j] == b[-1 - j]: j += 1
    return max(len(a), len(b)) - i - j == 1
def measure(PG, near, reps=60):
    def go(LL):
        p = r3 = n = 0
        for l in LL:
            r = 1
            for a, b in zip(l, l[1:] + [None]):
                if a and b: n += 1
                if a and b and (a == b or near(a, b)): p += 1; r += 1
                else: r3 += r >= 3; r = 1
        return p, r3, n
    o = go([l for q in PG for l in q]); S = []
    for _ in range(reps):
        X = []
        for ls in PG:
            f = [w for l in ls for w in l if w]; rng.shuffle(f); it = iter(f); X += [[next(it) if w else None for w in l] for l in ls]
        S.append(go(X))
    a, b = z(o[0], [s[0] for s in S]), z(o[1], [s[1] for s in S])
    return f"look-alike pairs {o[0]/o[2]:6.2%} vs {a[0]/o[2]:6.2%} shuffled (ratio {o[0]/a[0]:.2f}, z {a[2]:+5.1f});  runs of 3+: {o[1]:4d} vs {b[0]:5.1f} (z {b[2]:+.1f})"
def blk(W): L_ = [W[i:i + 8] for i in range(0, len(W), 8)]; return [L_[i:i + 20] for i in range(0, len(L_), 20)]
print("IDEA 3 control. Neighbours that are identical or one sign apart, against the page's words in random order")
print(f"  {'Voynich':18s}", measure(list(pg.values()), lambda a, b: one(a, b) is not None))
print(f"  {'Voynich, letters':18s}", measure(list(pg.values()), plain))
for t, W in TX[2:] + [("Naibbe cipher", other("data__controls__naibbe__naibbe_caesar_ciphertext_lines.txt")[:n]), ("fake text seed 2", other("data__controls__selfcitation__selfcite_seed2.txt")[:n])]:
    print(f"  {t:18s}", measure(blk(W), plain))
with contextlib.redirect_stdout(io.StringIO()):
    import category_number as C
print("\nIDEA 4 control. Zodiac labels again, comparing panels only within the first seven or the last five (Astra's spelling change)")
order = list(collections.OrderedDict.fromkeys(p for p, t, w in C.lab if C.M[p].get("I") == "Z")); G = [[w for p, t, w in C.lab if p == q] for q in order]
print("  panels", order)
for f, fn in C.FE.items():
    r = []
    for half in (G[:7], G[7:]):
        half = [g for g in half if len(g) >= 5]; o = C.agree(half, fn); pool = [w for g in half for w in g]; v = []
        for _ in range(500):
            rng.shuffle(pool); it = iter(pool); v.append(C.agree([[next(it) for _ in g] for g in half], fn))
        r.append((o, z(o, v)[2]))
    print(f"  {f:20s} first seven {r[0][0]:+.3f} (z {r[0][1]:+.1f})   last five {r[1][0]:+.3f} (z {r[1][1]:+.1f})")
