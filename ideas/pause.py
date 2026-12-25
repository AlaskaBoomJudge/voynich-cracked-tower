"""IDEA 1. A label is a word said alone: pause before and after.
So labels should START like words after a drawing and END like words before one, compared with words in running speech."""
from base import *
M = meta(); L = read("ZL"); lab = [(p, t, w) for p, t, w, _ in labels() if t not in ("L0", "Lx") and all(map(ok, w)) and w and len(w[0]) > 1]
print("labels used:", len(lab), "by section", dict(collections.Counter(M[p].get("I") for p, _, _ in lab)))
POS = collections.defaultdict(list)     # name -> (page, first word) or last word
for l in L:
    k = len(l["segs"])
    for si, s in enumerate(l["segs"]):
        for wi, w in enumerate(s):
            if not ok(w): continue
            a, b = wi == 0, wi == len(s) - 1; ls, le = si == 0 and a, si == k - 1 and b
            if ls: POS["S paragraph start" if l["first"] else "S line start"].append((l["page"], w))
            elif a: POS["S after drawing"].append((l["page"], w))
            else: POS["S running text"].append((l["page"], w))
            if le: POS["E paragraph end" if l["last"] else "E line end"].append((l["page"], w))
            elif b: POS["E before drawing"].append((l["page"], w))
            else: POS["E running text"].append((l["page"], w))
POS["S LABEL"] = [(p, w[0]) for p, _, w in lab]; POS["E LABEL"] = [(p, w[-1]) for p, _, w in lab]
fam_S = [("bare tall", r"^[ktpf]"), ("o+tall", r"^o[ktpf]"), ("y+tall", r"^y[ktpf]"), ("qo+tall", r"^qo[ktpf]"), ("ch/sh", r"^[cs]h"), ("d/s/y+ch/sh", r"^[dsy][cs]h"), ("other o", r"^o"), ("other q", r"^q"), ("d", r"^d"), ("s", r"^s"), ("a", r"^a"), ("y", r"^y"), ("l/r", r"^[lr]")]
fam_E = [("ly/ry/sy", r"[lrs]y$"), ("r/l/s", r"[lrs]$"), ("dy", r"dy$"), ("other y", r"y$"), ("n", r"n$"), ("m/g", r"[mg]$"), ("o", r"o$"), ("d", r"d$")]
def cls(w, F):
    for n, e in F:
        if re.search(e, w): return n
    return "rest"
SEC = {"H": "herbal", "Z": "zodiac", "P": "pharma", "B": "bath", "A": "astro", "C": "cosmo", "S": "stars", "T": "text"}
def dist(rows, F): return collections.Counter(cls(w, F) for _, w in rows)
def show(side, F):
    names = [n for n in POS if n[0] == side]; names.sort(key=lambda n: (not "LABEL" in n, n))
    print("\n" + " " * 14 + "".join(f"{n[2:]:>17s}" for n in names)); D = {n: dist(POS[n], F) for n in names}
    print(f"{'n':14s}" + "".join(f"{len(POS[n]):17d}" for n in names))
    for f in [x for x, _ in F] + ["rest"]: print(f"{f:14s}" + "".join(f"{D[n][f]/sum(D[n].values()):17.1%}" for n in names))
    lb = names[0]; print("distance from labels: " + ", ".join(f"{n[2:]} {tv(D[lb], D[n]):.3f}" for n in names[1:]))
    # shift test: how each place differs from running text OF THE SAME SECTION, then compare directions
    run = [n for n in names if "running" in n][0]; keys = [x for x, _ in F]
    RUN = {s: dist([r for r in POS[run] if M[r[0]].get("I") == s] or POS[run], F) for s in {M[p].get("I") for n in names for p, _ in POS[n]}}
    COD = {n: [(p, cls(w, F)) for p, w in POS[n]] for n in names}
    def shift(n, rng=None):
        rows = COD[n]
        if rng: rows = [rng.choice(rows) for _ in rows]
        A = collections.Counter(c for _, c in rows); mix = collections.Counter(M[p].get("I") for p, _ in rows); B = collections.Counter()
        for s, c in mix.items():
            d = RUN[s]; t = sum(d.values())
            for k, v in d.items(): B[k] += c * v / t
        n_ = len(rows); return [math.sqrt(A[k] / n_) - math.sqrt(B[k] / n_) for k in keys]
    cos = lambda a, b: sum(x * y for x, y in zip(a, b)) / (math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b)))
    base = {n: shift(n) for n in names if n != run}; rng = random.Random(1)
    print("shift away from running text of the same section; do two places shift the same way?  (1 same, 0 unrelated, -1 opposite)")
    ks = list(base)
    for i, a in enumerate(ks):
        for b in ks[i + 1:]:
            v = sorted(cos(shift(a, rng), shift(b, rng)) for _ in range(200)); print(f"   {a[2:]:16s} ~ {b[2:]:16s} {cos(base[a], base[b]):+.2f}  [{v[5]:+.2f}, {v[194]:+.2f}]")
show("S", fam_S); show("E", fam_E)
