"""Does the word-building restart on each line, with the first word as a free choice?

Three tests on the transliteration.

  1. Restart. Take two words a fixed number of words apart in reading order. Are
     they more alike when both sit in one line than when a line break lies
     between them? (Words at the line edges are left out, since they are special.)
  2. Seed. Is a word more like the first word of its own line than like the first
     word of the line above or below?
  3. Choice. How varied are first words against words elsewhere, and how much does
     anything written before them tell you about them?

"Alike" is counted two ways: identical, and one edit apart. Every figure is given
relative to pairs of words on the same page five or more lines apart.

    python -I src/line_restart.py
"""
from __future__ import annotations

import json
import math
import random
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # scripts run with python -I

import controls  # noqa: E402
import generators  # noqa: E402
import tournament  # noqa: E402
from fingerprint import reflow, within_one_edit  # noqa: E402


def near(a: str, b: str) -> bool:
    return a != b and within_one_edit(a, b)


class Tally:
    def __init__(self):
        self.n = self.same = self.near = 0

    def add(self, a, b):
        self.n += 1
        if a == b:
            self.same += 1
        elif within_one_edit(a, b):
            self.near += 1


def paragraphs(rows):
    """Lists of consecutive lines (token lists) in one paragraph of one page; also pages."""
    paras, cur, page = [], [], None
    pages: dict[str, list] = {}
    for r in rows:
        if r.page != page or r.para_start:
            if cur:
                paras.append(cur)
            cur, page = [], r.page
        cur.append(r.tokens)
        pages.setdefault(r.page, []).append(r.tokens)
    if cur:
        paras.append(cur)
    return paras, pages


def analyse(rows, rng) -> dict:
    paras, pages = paragraphs(rows)
    base = Tally()
    for lines in pages.values():
        idx = [(i, w) for i, ln in enumerate(lines) for w in ln[1:-1]]
        if len(idx) < 40:
            continue
        for _ in range(600):
            (i, a), (j, b) = rng.sample(idx, 2)
            if abs(i - j) >= 5:
                base.add(a, b)
    out = {"base": (base.same / base.n, base.near / base.n)}
    # 1. restart
    same_line = {d: Tally() for d in range(3, 9)}
    across = {d: Tally() for d in range(3, 9)}
    for lines in paras:
        for li, ln in enumerate(lines):
            n = len(ln)
            for i in range(1, n - 1):
                for j in range(i + 3, min(n - 1, i + 9)):
                    same_line[j - i].add(ln[i], ln[j])
            if li + 1 < len(lines):
                nx = lines[li + 1]
                for i in range(1, n - 1):
                    for j in range(1, len(nx) - 1):
                        d = (n - i) + j
                        if 3 <= d <= 8:
                            across[d].add(ln[i], nx[j])
    out["restart"] = {d: {"same_line": (same_line[d].n, same_line[d].same, same_line[d].near),
                          "across": (across[d].n, across[d].same, across[d].near)} for d in range(3, 9)}
    # 2. seed
    own, other, own_s, other_s = Tally(), Tally(), Tally(), Tally()
    for lines in paras:
        for li, ln in enumerate(lines):
            if len(ln) < 4:
                continue
            for k, w in enumerate(ln[2:-1], start=2):
                own.add(ln[0], w)
                own_s.add(ln[1], w) if k >= 4 else None
                for lj in (li - 1, li + 1):
                    if 0 <= lj < len(lines) and len(lines[lj]) >= 4:
                        other.add(lines[lj][0], w)
                        other_s.add(lines[lj][1], w) if k >= 4 else None
    out["seed"] = {"own_first": (own.n, own.same, own.near), "neighbour_first": (other.n, other.same, other.near),
                   "own_second": (own_s.n, own_s.same, own_s.near), "neighbour_second": (other_s.n, other_s.same, other_s.near)}
    # 3. choice: variety at equal sample size
    first = [ln[0] for lines in paras for ln in lines if len(ln) >= 4]
    second = [ln[1] for lines in paras for ln in lines if len(ln) >= 4]
    mid = [w for lines in paras for ln in lines if len(ln) >= 4 for w in ln[2:-1]]
    last = [ln[-1] for lines in paras for ln in lines if len(ln) >= 4]
    n = min(len(first), 3000)

    def variety(ws):
        ent, types, once = [], [], []
        for _ in range(20):
            c = Counter(rng.sample(ws, n))
            ent.append(-sum(v / n * math.log2(v / n) for v in c.values()))
            types.append(len(c))
            once.append(sum(1 for v in c.values() if v == 1) / len(c))
        return sum(ent) / 20, sum(types) / 20, sum(once) / 20
    out["choice"] = {"n": n, "first": variety(first), "second": variety(second), "middle": variety(mid), "last": variety(last)}
    return out


def ratio(t, base, k):
    return t[k] / t[0] / base[k - 1] if t[0] else float("nan")


def z_diff(a, b, k):
    pa, pb = a[k] / a[0], b[k] / b[0]
    p = (a[k] + b[k]) / (a[0] + b[0])
    se = math.sqrt(p * (1 - p) * (1 / a[0] + 1 / b[0]))
    return (pa - pb) / se if se else 0.0


def show(name: str, r: dict) -> None:
    base = r["base"]
    print(f"\n{name}   (far-apart pairs on a page: identical {base[0]:.2%}, one edit apart {base[1]:.2%})")
    print("  1. Restart: likeness of two interior words, relative to far-apart pairs")
    print(f"     {'words apart':12s}{'same line: identical':>22s}{'one edit':>10s}{'line break between: identical':>32s}{'one edit':>10s}{'z identical':>13s}{'z one edit':>12s}")
    tot_s, tot_a = [0, 0, 0], [0, 0, 0]
    for d, v in r["restart"].items():
        s, a = v["same_line"], v["across"]
        for q in range(3):
            tot_s[q] += s[q]
            tot_a[q] += a[q]
        print(f"     {d:<12d}{ratio(s, base, 1):22.2f}{ratio(s, base, 2):10.2f}{ratio(a, base, 1):32.2f}{ratio(a, base, 2):10.2f}"
              f"{z_diff(s, a, 1):13.1f}{z_diff(s, a, 2):12.1f}")
    print(f"     {'all':12s}{ratio(tot_s, base, 1):22.2f}{ratio(tot_s, base, 2):10.2f}{ratio(tot_a, base, 1):32.2f}{ratio(tot_a, base, 2):10.2f}"
          f"{z_diff(tot_s, tot_a, 1):13.1f}{z_diff(tot_s, tot_a, 2):12.1f}")
    s = r["seed"]
    print("  2. Seed: likeness of a later word in the line to ...")
    for a, b, label in (("own_first", "neighbour_first", "first word"), ("own_second", "neighbour_second", "second word (comparison)")):
        print(f"     its own line's {label:26s} identical {ratio(s[a], base, 1):.2f}, one edit {ratio(s[a], base, 2):.2f}   |   "
              f"the line above or below's: identical {ratio(s[b], base, 1):.2f}, one edit {ratio(s[b], base, 2):.2f}   "
              f"(z {z_diff(s[a], s[b], 1):+.1f}, {z_diff(s[a], s[b], 2):+.1f})")
    c = r["choice"]
    print(f"  3. Choice: variety in samples of {c['n']} words")
    for k in ("first", "second", "middle", "last"):
        print(f"     {k:8s} word of line: {c[k][0]:.2f} bits, {c[k][1]:.0f} different words, {c[k][2]:.0%} of them used once")


def main() -> None:
    rows = tournament.rows()
    rng = random.Random(0)
    res = {}
    template = [len(r.tokens) for r in rows]

    def relaid(text):
        lines = reflow(text, template)
        return [tournament.Row(r.page, r.para_start, ln) for r, ln in zip(rows, lines)]
    wheel = generators.wheel_counted_pos(rows, tournament.layout(rows), random.Random(1))[0]
    texts = [("Manuscript", rows),
             ("Wheel, no message", [tournament.Row(r.page, r.para_start, ln) for r, ln in zip(rows, wheel)]),
             ("Latin (Pliny) on the same layout", relaid(controls.pliny())),
             ("Self-citation (published output) on the same layout", relaid([w for ln in controls.self_citation() for w in ln]))]
    for name, rs in texts:
        r = analyse(rs, rng)
        res[name] = r
        show(name, r)
    (tournament.RESULTS / "line_restart.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
