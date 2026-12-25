"""Undo the respellings everywhere, then try to find the hidden drawing again.
Naive Bayes on word shape beside each space, trained on other physical leaves (4 folds by leaf number).
No position feature. Each line has one drawing and at least 4 words."""
import re, math, random, collections
from common import read, ok
def ident(w): return w
def u_y(w): return w[:-1] if re.search(r"[rls]y$", w) else w                       # oly -> ol
def u_d(w): return w[1:] if re.match(r"[dsy][cs]h", w) else w                      # dchey -> chey
def u_tall(w): return re.sub(r"^(qo|o|y)(?=[ktpf])", "", w)                        # okal, ykal, qokal -> kal
def u_q(w): return w[1:] if w.startswith("qo") else w                              # qol -> ol
def u_da(w): return w[1:] if re.match(r"da", w) and len(w) > 2 else w              # daiin -> aiin
def u_mg(w): return re.sub(r"[mg]$", "r", w)                                       # line-end m, g
def chain(*fs):
    def f(w):
        for g in fs: w = g(w)
        return w
    return f
EDITS = [("as written", ident), ("undo y after r/l/s", u_y), ("undo d/s/y before ch/sh", u_d), ("undo o/y/qo before tall", u_tall), ("undo q", u_q),
         ("undo d before a", u_da), ("undo all five", chain(u_y, u_d, u_tall, u_q, u_da)), ]
BENCH = [("cth", "T"), ("ckh", "K"), ("cph", "P"), ("cfh", "F"), ("ch", "C"), ("sh", "S")]
def units(w):
    for a, b in BENCH: w = w.replace(a, b)
    return re.sub(r"i+", "i", re.sub(r"e+", "e", w))
def feats(a, b, sides="LR"):
    a, b = units(a), units(b); f = []
    if "L" in sides: f += ["l1" + a[-1], "l2" + a[-2:], "ln%d" % min(len(a), 6)]
    if "R" in sides: f += ["r1" + b[0], "r2" + b[:2], "rn%d" % min(len(b), 6)]
    return f
def fold(p): return int(re.match(r"f(\d+)", p).group(1)) % 4
def lines(name="ZL"):
    out = []
    for l in read(name):
        W = [w for s in l["segs"] for w in s]
        if not all(ok(w) for w in W): continue
        cuts = []; c = 0
        for s in l["segs"][:-1]: c += len(s); cuts.append(c - 1)
        out.append((l["page"], W, cuts))
    return out
def locate(D, edit, sides="LR", feat=feats):
    D = [(p, [edit(w) or w for w in W], c) for p, W, c in D]; hits = []; 
    for k in range(4):
        P, N = collections.Counter(), collections.Counter(); np = nn = 0
        for p, W, c in D:
            if fold(p) == k: continue
            for i in range(len(W) - 1):
                if i in c: P.update(feat(W[i], W[i + 1], sides)); np += 1
                else: N.update(feat(W[i], W[i + 1], sides)); nn += 1
        sc = lambda f: math.log((P[f] + .5) / (np + 5)) - math.log((N[f] + .5) / (nn + 5))
        for p, W, c in D:
            if fold(p) != k or len(c) != 1 or len(W) < 4: continue
            s = [sum(map(sc, feat(W[i], W[i + 1], sides))) for i in range(len(W) - 1)]; m = max(s)
            top = [i for i, x in enumerate(s) if x > m - 1e-9]; hits.append((p, (c[0] in top) / len(top), 1 / len(s)))
    return hits
def ci(h, reps=2000):
    rng = random.Random(1); by = collections.defaultdict(list)
    for p, a, b in h: by[p].append((a, b))
    K = list(by); v = []
    for _ in range(reps):
        x = [t for q in (rng.choice(K) for _ in K) for t in by[q]]; v.append(sum(a for a, _ in x) / len(x) - sum(b for _, b in x) / len(x))
    v.sort(); return v[int(.025 * reps)], v[int(.975 * reps)]
if __name__ == "__main__":
    for name in ("ZL", "IT", "RF"):
        D = lines(name); print(f"\n{name}")
        for tag, e in EDITS:
            r = []
            for s in ("LR", "L", "R"):
                h = locate(D, e, s); a = sum(x[1] for x in h) / len(h); b = sum(x[2] for x in h) / len(h); lo, hi = ci(h)
                r.append(f"{s:>2s} {a:5.1%} (+{a-b:.1%} [{lo:+.1%}, {hi:+.1%}])")
            print(f"  {tag:26s} n={len(h)} guess {b:.1%}   " + "   ".join(r))
