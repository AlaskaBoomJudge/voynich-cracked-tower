"""IDEA 4 follow-up. Which starting signs do each zodiac panel's labels use, and does the panel's circular text lean the same way?"""
from base import *
M = meta(); ring = collections.defaultdict(list)
for r in open(os.path.join(ROOT, FILES["ZL"]), encoding="utf-8", errors="replace").read().splitlines():
    m = re.match(r"^<(f7\d[rv]\d?)\.(\d+)[a-z]?,.(C[a-z0-9])>\s+(.*)$", r)
    if m and M[m.group(1)].get("I") == "Z": ring[m.group(1)] += [w for w in re.split(r"[.,]", clean(m.group(4))) if w and ok(w) and len(w) > 2]
lab = [(p, w[0]) for p, t, w, _ in labels() if t not in ("L0", "Lx") and len(w) == 1 and ok(w[0]) and len(w[0]) > 2 and M[p].get("I") == "Z"]
P = list(collections.OrderedDict.fromkeys(p for p, _ in lab)); f = lambda w: units(core(w) or w)[0]
S = "ktpfaoCSdsly"; print("panel      n   " + "".join(f"{s:>6s}" for s in S) + "    ring words starting t / k")
for p in P:
    g = [f(w) for q, w in lab if q == p]; c = collections.Counter(g); r = collections.Counter(map(f, ring[p]))
    print(f"{p:8s} {len(g):3d}   " + "".join(f"{c[s] or '.':>6}" for s in S) + f"    {r['t']}/{r['k']} of {len(ring[p])}")
rng = random.Random(1); A = [p for p in P if sum(q == p for q, _ in lab) >= 5]
def lean(rows):
    c = collections.Counter(map(f, rows)); return (c["t"] - c["k"]) / max(1, c["t"] + c["k"])
x = [lean([w for q, w in lab if q == p]) for p in A]; y = [lean(ring[p]) for p in A]
def corr(a, b):
    ma, mb = sum(a) / len(a), sum(b) / len(b); return sum((i - ma) * (j - mb) for i, j in zip(a, b)) / math.sqrt(sum((i - ma) ** 2 for i in a) * sum((j - mb) ** 2 for j in b))
o = corr(x, y); v = [corr(x, rng.sample(y, len(y))) for _ in range(5000)]; print(f"t-against-k lean, labels vs ring text of the same panel: r = {o:+.2f}, share of shuffles as high {sum(i >= o for i in v)/5000:.3f}")
