"""Is the word UNDER the prefixes really ordinary after a drawing, or did undoing the edits just erase the evidence?"""
import re, random, collections, math
from common import read, ok
from undo import chain, u_y, u_d, u_tall, u_q, u_da, units, lines, fold
core = chain(u_d, u_tall, u_q, u_da)
def tv(A, B):
    a, b = sum(A.values()), sum(B.values()); return sum(abs(A[k] / a - B[k] / b) for k in set(A) | set(B)) / 2
def test(tag, rows, f, reps=1000):
    """rows: (page, special?, word). Distance between special and ordinary words, shuffled within page."""
    by = collections.defaultdict(list)
    for p, s, w in rows: by[p].append((s, f(w)))
    by = {p: r for p, r in by.items() if any(s for s, _ in r) and any(not s for s, _ in r)}
    def d(sh=None):
        A, B = collections.Counter(), collections.Counter()
        for p, r in by.items():
            fl = [s for s, _ in r]
            if sh: sh.shuffle(fl)
            na = sum(fl); nb = len(fl) - na
            for s, (_, k) in zip(fl, r):
                if s: A[k] += 1
                else: B[k] += na / nb             # weight ordinary words to the page mix of the special ones
        return tv(A, B)
    o = d(); rng = random.Random(2); v = [d(rng) for _ in range(reps)]; m = sum(v) / reps; sd = (sum((x - m) ** 2 for x in v) / reps) ** .5
    print(f"  {tag:46s} n={sum(s for r in by.values() for s,_ in r):4d}  difference {o:.3f}, shuffled {m:.3f} ± {sd:.3f}   z {(o-m)/sd:+5.1f}")
init = lambda w: units(w)[:1]; init2 = lambda w: units(w)[:2]; fin = lambda w: units(w)[-1:]; fin2 = lambda w: units(w)[-2:]
for name in ("ZL", "IT", "RF"):
    L = [l for l in read(name) if not l["first"]]; dp = {l["page"] for l in L if len(l["segs"]) > 1}
    R, S, E, Lf = [], [], [], []
    for l in L:
        if l["page"] not in dp: continue
        k = len(l["segs"])
        for si, s in enumerate(l["segs"]):
            for wi, w in enumerate(s):
                if not ok(w): continue
                fs, le = si == 0 and wi == 0, si == k - 1 and wi == len(s) - 1
                inner_R = wi > 0 and not le; inner_L = wi < len(s) - 1 and not fs
                if wi == 0 and si > 0 and not le: R.append((l["page"], True, w))
                elif inner_R: R.append((l["page"], False, w)); S.append((l["page"], False, w))
                if fs: S.append((l["page"], True, w))
                if wi == len(s) - 1 and si < k - 1 and not fs: Lf.append((l["page"], True, w))
                elif inner_L: Lf.append((l["page"], False, w)); E.append((l["page"], False, w))
                if le and not fs and not l["last"]: E.append((l["page"], True, w))
    print(f"\n{name}")
    test("AFTER a drawing, first sign, as written", R, init); test("AFTER a drawing, first sign, prefixes undone", R, lambda w: init(core(w)))
    test("AFTER a drawing, two signs, prefixes undone", R, lambda w: init2(core(w))); test("AFTER a drawing, word END", R, fin2)
    test("LINE START, first sign, as written", S, init); test("LINE START, first sign, prefixes undone", S, lambda w: init(core(w)))
    test("LINE START, two signs, prefixes undone", S, lambda w: init2(core(w)))
    test("BEFORE a drawing, last sign, as written", Lf, fin); test("BEFORE a drawing, last sign, y undone", Lf, lambda w: fin(u_y(w)))
    test("BEFORE a drawing, last two signs, y undone", Lf, lambda w: fin2(u_y(w))); test("BEFORE a drawing, word START, prefixes undone", Lf, lambda w: init(core(w)))
    test("LINE END, last sign, y undone", E, lambda w: fin(u_y(w)))
    if name == "ZL":
        for tag, rows, f in (("before drawing (y undone)", Lf, lambda w: fin(u_y(w))), ("line end (y undone)", E, lambda w: fin(u_y(w))), ("after drawing (prefixes undone)", R, lambda w: init(core(w))), ("line start (prefixes undone)", S, lambda w: init(core(w)))):
            A = collections.Counter(f(w) for _, s, w in rows if s); B = collections.Counter(f(w) for _, s, w in rows if not s); a, b = sum(A.values()), sum(B.values())
            print("   ", tag, "| " + "  ".join(f"{k} {A[k]/a:.0%}/{B[k]/b:.0%}" for k, _ in (A + B).most_common(11)))
