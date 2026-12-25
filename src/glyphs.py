"""The glyphs themselves: where each one sits, what surrounds it, which ones are
interchangeable, and whether a glyph's shape predicts its behaviour.

Glyphs are EVA letters, with the bench forms (ch, sh) and benched gallows
(cth, ckh, cph, cfh) counted as single glyphs.

Shape classes are my own reading of how each glyph starts when written:
  curve   starts with the small c-shaped stroke:  e ch sh o a y d s g
  line    starts with the short slanted stroke:   i n m r l
  gallows tall looped glyphs:                     k t p f (and the benched forms)
  other   q and rare glyphs
The idea that shape governs placement is Cham and Jackson's "curve-line system"
(2014); the class lists here are not theirs.

    python -I src/glyphs.py
"""
from __future__ import annotations

import json
import math
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # scripts run with python -I

import tournament  # noqa: E402
from fingerprint import entropy, mutual_information  # noqa: E402

_G = re.compile(r"c[ktpf]h|[cs]h|.")
CURVE = set("e o a y d s g".split()) | {"ch", "sh"}
LINE = set("i n m r l".split())
GALLOWS = {"k", "t", "p", "f", "cth", "ckh", "cph", "cfh"}


def split(word: str) -> list[str]:
    return _G.findall(word)


def shape(g: str) -> str:
    return "curve" if g in CURVE else "line" if g in LINE else "gallows" if g in GALLOWS else "other"


def js(p: Counter, q: Counter) -> float:
    """Jensen-Shannon divergence in bits (0 = same distribution, 1 = nothing in common)."""
    np_, nq = sum(p.values()), sum(q.values())
    out = 0.0
    for k in set(p) | set(q):
        a, b = p[k] / np_, q[k] / nq
        m = (a + b) / 2
        if a:
            out += a / 2 * math.log2(a / m)
        if b:
            out += b / 2 * math.log2(b / m)
    return out


def main() -> None:
    rows = tournament.rows()
    words = [w for r in rows for w in r.tokens]
    freq = Counter(words)
    types = set(freq)
    seqs = [split(w) for w in words]
    count = Counter(g for s in seqs for g in s)
    glyphs = [g for g, c in count.most_common() if c >= 150]
    res: dict = {}

    # 1. inventory ---------------------------------------------------------
    start, end, alone = Counter(), Counter(), Counter()
    before, after = defaultdict(Counter), defaultdict(Counter)
    for s in seqs:
        start[s[0]] += 1
        end[s[-1]] += 1
        for a, b in zip(["^"] + s, s + ["$"]):
            if a != "^":
                after[a][b] += 1
            if b != "$":
                before[b][a] += 1
    total = sum(count.values())
    print(f"{len(words)} words, {total} glyphs, {len(count)} distinct; {len(glyphs)} occur 150 times or more\n")
    print("1. Inventory")
    print(f"  {'glyph':6s}{'shape':8s}{'count':>7s}{'share':>7s}{'starts word':>13s}{'ends word':>11s}   commonest before | after")
    res["inventory"] = {}
    for g in glyphs:
        b = ", ".join(f"{x} {c / count[g]:.0%}" for x, c in before[g].most_common(3))
        a = ", ".join(f"{x} {c / count[g]:.0%}" for x, c in after[g].most_common(3))
        res["inventory"][g] = {"count": count[g], "start": start[g] / count[g], "end": end[g] / count[g]}
        print(f"  {g:6s}{shape(g):8s}{count[g]:7d}{count[g] / total:7.1%}{start[g] / count[g]:13.0%}{end[g] / count[g]:11.0%}   {b} | {a}")

    # 2. interchangeability -------------------------------------------------
    # swap one occurrence of x for y: how often is the result a word that exists?
    swap = defaultdict(lambda: [0, 0])
    for w, c in freq.items():
        s = split(w)
        for i, x in enumerate(s):
            if x not in glyphs:
                continue
            for y in glyphs:
                if y == x:
                    continue
                cand = "".join(s[:i] + [y] + s[i + 1:])
                swap[(x, y)][1] += c
                if cand in types:
                    swap[(x, y)][0] += c
    rate = {k: v[0] / v[1] for k, v in swap.items() if v[1] >= 200}
    overall = sum(v[0] for v in swap.values()) / sum(v[1] for v in swap.values())
    pair = {}
    for (x, y), r in rate.items():
        if (y, x) in rate and x < y:
            pair[(x, y)] = math.sqrt(r * rate[(y, x)])
    top = sorted(pair.items(), key=lambda kv: -kv[1])[:14]
    print(f"\n2. Interchangeable glyphs: swap one for the other and the result is an existing word (any swap: {overall:.0%})")
    print("  " + "   ".join(f"{x}/{y} {r:.0%}" for (x, y), r in top))
    res["swap_overall"] = overall
    res["swap_top"] = {f"{x}/{y}": r for (x, y), r in top}

    # 3. who behaves like whom (same neighbours before and after) ----------
    def ctx(g):
        c = Counter()
        for x, n in before[g].items():
            c[("b", x)] += n
        for x, n in after[g].items():
            c[("a", x)] += n
        return c
    cx = {g: ctx(g) for g in glyphs}
    dist = {(x, y): js(cx[x], cx[y]) for x in glyphs for y in glyphs if x != y}
    print("\n3. Nearest neighbour by behaviour (0 = identical surroundings, 1 = nothing in common)")
    line = []
    for g in glyphs:
        y = min((h for h in glyphs if h != g), key=lambda h: dist[(g, h)])
        line.append(f"{g}~{y} {dist[(g, y)]:.2f}")
    print("  " + "   ".join(line))
    res["nearest"] = line

    # 4. does shape predict behaviour? --------------------------------------
    same = [d for (x, y), d in dist.items() if x < y and shape(x) == shape(y)]
    diff = [d for (x, y), d in dist.items() if x < y and shape(x) != shape(y)]
    obs = sum(diff) / len(diff) - sum(same) / len(same)
    rng = random.Random(0)
    labels = [shape(g) for g in glyphs]
    null = []
    for _ in range(2000):
        sh = labels[:]
        rng.shuffle(sh)
        lab = dict(zip(glyphs, sh))
        s_ = [d for (x, y), d in dist.items() if x < y and lab[x] == lab[y]]
        d_ = [d for (x, y), d in dist.items() if x < y and lab[x] != lab[y]]
        null.append(sum(d_) / len(d_) - sum(s_) / len(s_))
    p = (1 + sum(v >= obs for v in null)) / (1 + len(null))
    print("\n4. Do glyphs of the same shape class behave alike?")
    print(f"  behaviour distance: same class {sum(same) / len(same):.3f}, different class {sum(diff) / len(diff):.3f}; "
          f"difference {obs:+.3f}, p = {p:.3f} against shuffled class labels")
    res["shape_vs_behaviour"] = {"same": sum(same) / len(same), "diff": sum(diff) / len(diff), "p": p}

    # 5. what follows what, by shape ----------------------------------------
    pairs = Counter()
    for s in seqs:
        for a, b in zip(s, s[1:]):
            pairs[(a, b)] += 1
    cls_pairs = Counter()
    for (a, b), c in pairs.items():
        cls_pairs[(shape(a), shape(b))] += c
    classes = ["curve", "line", "gallows", "other"]
    row_tot = {a: sum(cls_pairs[(a, b)] for b in classes) for a in classes}
    col_tot = {b: sum(cls_pairs[(a, b)] for a in classes) for b in classes}
    n = sum(row_tot.values())
    print("\n5. Inside words: which shape follows which (observed / chance)")
    print(f"  {'':10s}" + "".join(f"{b:>10s}" for b in classes))
    res["shape_follow"] = {}
    for a in classes:
        cells = []
        for b in classes:
            e = row_tot[a] * col_tot[b] / n
            cells.append(cls_pairs[(a, b)] / e if e else 0.0)
        res["shape_follow"][a] = cells
        print(f"  {a:10s}" + "".join(f"{x:10.2f}" for x in cells))
    full = mutual_information(pairs)
    by_shape = mutual_information(Counter({(shape(a), b): 0 for a, b in pairs}) + Counter(
        {k: v for k, v in _regroup(pairs, lambda a, b: (shape(a), b)).items()}))
    both = mutual_information(_regroup(pairs, lambda a, b: (shape(a), shape(b))))
    print(f"  what the previous glyph tells you about the next: {full:.3f} bits; knowing only its shape class: "
          f"{by_shape:.3f} bits ({by_shape / full:.0%}); shape class of both: {both:.3f} bits")
    res["information"] = {"full": full, "prev_shape": by_shape, "both_shapes": both}

    # 6. the two pairs that differ only in the closing stroke ----------------
    print("\n6. What follows the twins (share of the time, inside words)")
    for x, y, note in (("o", "a", "o closes with a curve, a with a line"), ("e", "i", "the two base strokes"),
                       ("s", "r", "same hook, curve base vs line base"), ("ch", "sh", "bench, without and with the plume"),
                       ("k", "t", "the two commonest gallows")):
        rowx, rowy = after[x], after[y]
        tx, ty = sum(rowx.values()), sum(rowy.values())
        fx = Counter()
        fy = Counter()
        for g, c in rowx.items():
            fx["end of word" if g == "$" else shape(g)] += c
        for g, c in rowy.items():
            fy["end of word" if g == "$" else shape(g)] += c
        cats = ["curve", "line", "gallows", "end of word"]
        print(f"  {x:3s}: " + "  ".join(f"{c} {fx[c] / tx:.0%}" for c in cats)
              + f"\n  {y:3s}: " + "  ".join(f"{c} {fy[c] / ty:.0%}" for c in cats) + f"    ({note})")
        res[f"twins {x}/{y}"] = {"x": {c: fx[c] / tx for c in cats}, "y": {c: fy[c] / ty for c in cats}}
    (tournament.RESULTS / "glyphs.json").write_text(json.dumps(res, indent=1, default=str))


def _regroup(pairs: Counter, fn) -> Counter:
    out: Counter = Counter()
    for (a, b), c in pairs.items():
        out[fn(a, b)] += c
    return out


if __name__ == "__main__":
    main()
