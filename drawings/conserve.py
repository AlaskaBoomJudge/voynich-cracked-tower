"""Fixed text, chosen break?  Or words changed at the break?
If a scribe only CHOSE where to stop inside a fixed text, words that suit a stop are moved next to the drawing, not made:
their share over the whole line is the same in lines with and without a drawing, and they run short elsewhere in the line.
If words are CHANGED (or newly picked) at the drawing, lines with drawings hold more of them in total.
Mantel-Haenszel within page. Outer line edges and paragraph-opening lines are left out."""
import random, collections, re, sys
from common import read, ok
def F(e, h, side): return (lambda w: re.search(e, w) is not None, lambda w: re.search(h, w) is not None, side)
FEATS = {
 "ends ly/ry/sy, among r/l/s +- y":   F(r"[rls]y?$", r"[rls]y$", "L"),
 "starts d/s/y+ch/sh, among ch/sh":   F(r"^[dsy]?[cs]h", r"^[dsy][cs]h", "R"),
 "starts y+tall, among tall":         F(r"^(q?o|y)?[ktpf]", r"^y[ktpf]", "R"),
 "starts bare tall, among tall":      F(r"^(q?o|y)?[ktpf]", r"^[ktpf]", "R"),
 "starts qo, among o/qo":             F(r"^q?o", r"^qo", "R"),
}
def table(L, f):
    elig, has, side = FEATS[f]; T = collections.defaultdict(list)
    for l in L:
        k = len(l["segs"]); a = [0, 0, 0, 0]        # beside: n, pos ; elsewhere: n, pos
        for si, s in enumerate(l["segs"]):
            for wi, w in enumerate(s):
                if (si == 0 and wi == 0) or (si == k - 1 and wi == len(s) - 1) or not ok(w) or not elig(w): continue
                at = (side == "L" and wi == len(s) - 1) or (side == "R" and wi == 0)
                a[0 if at else 2] += 1; a[1 if at else 3] += has(w)
        T[l["page"]].append((k > 1, a))
    return T
def mh(T, flags=None):
    """Observed minus expected positives in drawing lines, given page margins: (whole line, elsewhere)."""
    whole = elsew = 0
    for p, rows in T.items():
        fl = flags[p] if flags else [b for b, _ in rows]
        n1 = x1 = n0 = x0 = m1 = y1 = 0
        for b, (_, a) in zip(fl, rows):
            if b: n1 += a[0] + a[2]; x1 += a[1] + a[3]; m1 += a[2]; y1 += a[3]
            else: n0 += a[0] + a[2]; x0 += a[1] + a[3]
        if n1 and n0: whole += x1 - n1 * (x1 + x0) / (n1 + n0)
        if m1 and n0: elsew += y1 - m1 * (y1 + x0) / (m1 + n0)
    return whole, elsew
def boot(T, rng, reps):
    ps = list(T); out = []
    for _ in range(reps):
        S = {i: T[rng.choice(ps)] for i in range(len(ps))}
        out.append(mh(S) + (pred(S),))
    return out
def pred(T):
    """What 'elsewhere' should show if the surplus beside drawings was taken from the same lines (fixed text),
    on the same weighting: remove the surplus from the elsewhere pool of a line type that otherwise matches plain lines."""
    s = 0
    for p, rows in T.items():
        nb = xb = m1 = n0 = x0 = 0
        for b, a in rows:
            if b: nb += a[0]; xb += a[1]; m1 += a[2]
            else: n0 += a[0] + a[2]; x0 += a[1] + a[3]
        if m1 and n0:
            sur = xb - nb * x0 / n0; s -= sur * n0 / (m1 + n0)
    return s
def run(name="ZL", join=False, reps=2000, keep=lambda l: True, quiet=False):
    L = [l for l in read(name, join) if not l["first"] and keep(l)]
    pages = {l["page"] for l in L if len(l["segs"]) > 1} & {l["page"] for l in L if len(l["segs"]) == 1}
    L = [l for l in L if l["page"] in pages]
    print(f"\n{name}{' joined' if join else ''}: {len(pages)} pages, {sum(len(l['segs'])>1 for l in L)} lines with a drawing, {sum(len(l['segs'])==1 for l in L)} without")
    print(f"{'':36s}{'beside':>12s}{'elsewhere':>13s}{'plain lines':>14s}   whole-line excess [95%]  p     elsewhere [95%]   if text fixed")
    for f in FEATS:
        T = table(L, f); rng = random.Random(3)
        c = [0] * 6
        for rows in T.values():
            for b, a in rows:
                if b:
                    for i in range(4): c[i] += a[i]
                else: c[4] += a[0] + a[2]; c[5] += a[1] + a[3]
        w, e = mh(T); B = boot(T, rng, reps); q = lambda i, p: sorted(b[i] for b in B)[int(p * reps)]
        ge = 0
        for _ in range(reps):
            fl = {p: rng.sample([b for b, _ in r], len(r)) for p, r in T.items()}
            ge += abs(mh(T, fl)[0]) >= abs(w)
        print(f"{f:36s}{c[1]:>5d}/{c[0]:<6d}{c[3]:>6d}/{c[2]:<6d}{c[5]:>7d}/{c[4]:<6d}   {w:+6.1f} [{q(0,.025):+.1f}, {q(0,.975):+.1f}]  {(ge+1)/(reps+1):.4f}  {e:+6.1f} [{q(1,.025):+.1f}, {q(1,.975):+.1f}]  {pred(T):+.1f}")
if __name__ == "__main__":
    run("ZL"); run("ZL", True); run("IT"); run("RF")
    run("ZL", keep=lambda l: l["lang"] == "A"); run("ZL", keep=lambda l: l["lang"] == "B")
