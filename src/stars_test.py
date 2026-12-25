"""The paragraph stars of the recipe pages: is red-or-plain a message?

The stars were coded by eye from margin strips of the ten pages f103r to f107v
(results/ink/stars_eye_*.jpg): R = painted red (the whole star, or a red dot in
its centre), P = plain (unpainted or with a pale centre). One very small extra
star on f106r is left out.

Tests:
  1. The sequence itself. A message needs the next star to be unpredictable.
     How often does the type simply alternate?
  2. On pages where there are as many stars as paragraphs in the transliteration,
     tie star k to paragraph k and ask whether red-star paragraphs differ from
     plain-star ones in length, opening glyph or glyph make-up. Chance: the same
     types dealt at random within each page.

    python -I src/stars_test.py
"""
from __future__ import annotations

import json
import math
import random
import re
import statistics
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # scripts run with python -I

import tournament  # noqa: E402
import voynich  # noqa: E402

STARS = {
    "f103r": "RPPRPRPPRPPRPRPPRPP",
    "f103v": "RPRPRPRPRPRPRP",
    "f104r": "RPRRPRPRPRPRP",
    "f104v": "RPRPRPRPRPRPR",
    "f105r": "RRPRPRPRPR",
    "f105v": "RPRPRPRPRP",
    "f106r": "RPRPRPRPRPRPRPR",
    "f106v": "PRPRPRPRPRPRPR",
    "f107r": "RPRPRPRPRPRPRPR",
    "f107v": "RPRPRPRPRPRPRPR",
}
_G = re.compile(r"c[ktpf]h|[cs]h|.")


def paragraphs() -> dict[str, list[list[list[str]]]]:
    out: dict[str, list] = {}
    for ln in voynich.load():
        if ln.kind != "P" or ln.page not in STARS:
            continue
        ps = out.setdefault(ln.page, [])
        if ln.para_start or not ps:
            ps.append([])
        ps[-1].append([w for w in ln.words() if voynich.is_clean(w)])
    return out


def cosine(a: Counter, b: Counter) -> float:
    num = sum(v * b[k] for k, v in a.items())
    den = math.sqrt(sum(v * v for v in a.values()) * sum(v * v for v in b.values()))
    return num / den if den else 0.0


def main() -> None:
    rng = random.Random(0)
    res: dict = {}
    n = sum(len(s) for s in STARS.values())
    red = sum(s.count("R") for s in STARS.values())
    print(f"{n} stars on {len(STARS)} pages: {red} red, {n - red} plain")

    # 1. the sequence
    pairs = same = 0
    for page, s in STARS.items():
        k = sum(a == b for a, b in zip(s, s[1:]))
        pairs += len(s) - 1
        same += k
        print(f"  {page}: {s}   {len(s)} stars, {k} place(s) where the type repeats")
    # chance: the same numbers of red and plain per page in random order
    null = []
    for _ in range(20000):
        t = 0
        for s in STARS.values():
            sh = rng.sample(s, len(s))
            t += sum(a == b for a, b in zip(sh, sh[1:]))
        null.append(t)
    mu, sd = statistics.mean(null), statistics.stdev(null)
    print(f"\n1. Neighbouring stars of the same type: {same} of {pairs} ({same / pairs:.0%}). In random order: {mu:.0f} ± {sd:.0f} ({mu / pairs:.0%}); z {(same - mu) / sd:.1f}")
    rest = {p: s for p, s in STARS.items() if p != "f103r"}
    same_r = sum(a == b for s in rest.values() for a, b in zip(s, s[1:]))
    pairs_r = sum(len(s) - 1 for s in rest.values())
    print(f"   Leaving out f103r: {same_r} of {pairs_r}")
    starts = Counter(s[0] for s in STARS.values())
    print(f"   First star of a page: red on {starts['R']} of {len(STARS)} pages")
    pages = list(STARS)
    carry = sum(STARS[a][-1] != STARS[b][0] for a, b in zip(pages, pages[1:]))
    print(f"   Alternation carried over a page turn (last star of one page, first of the next): {carry} of {len(pages) - 1}")
    # bits a reader could get: entropy of the next type given the previous one
    trans = Counter((a, b) for s in STARS.values() for a, b in zip(s, s[1:]))
    h = 0.0
    for a in "RP":
        tot = trans[(a, "R")] + trans[(a, "P")]
        for b in "RP":
            p = trans[(a, b)] / tot if tot else 0
            if p:
                h -= tot / pairs * p * math.log2(p)
    print(f"   Uncertainty about the next star given the one before: {h:.2f} bits (a free yes/no mark would give 1.00)")
    res["sequence"] = {"stars": n, "red": red, "same_pairs": same, "pairs": pairs, "random_mean": mu, "random_sd": sd,
                       "page_starts_red": starts["R"], "carry_over": carry, "bits_next": h}

    # 2. against the paragraphs
    paras = paragraphs()
    print("\n2. Stars against paragraphs in the transliteration")
    items = []                                    # (page, type, paragraph)
    for page, s in STARS.items():
        ps = paras.get(page, [])
        ok = len(ps) == len(s)
        print(f"   {page}: {len(s)} stars, {len(ps)} paragraphs{'' if ok else '   (not matched, left out)'}")
        if ok:
            items += [(page, t, p) for t, p in zip(s, ps)]
    print(f"   matched: {len(items)} paragraphs on {len({i[0] for i in items})} pages")

    def stats(types):
        words = {"R": [], "P": []}
        lines = {"R": [], "P": []}
        prof = {"R": Counter(), "P": Counter()}
        first = Counter()
        for (page, _, p), t in zip(items, types):
            ws = [w for ln in p for w in ln]
            words[t].append(len(ws))
            lines[t].append(len(p))
            for w in ws:
                prof[t].update(_G.findall(w))
            if ws:
                first[(t, _G.findall(ws[0])[0])] += 1
        nn = sum(first.values())
        ct, cg = Counter(), Counter()
        for (t, g), v in first.items():
            ct[t] += v
            cg[g] += v
        mi = sum(v / nn * math.log2(v * nn / (ct[t] * cg[g])) for (t, g), v in first.items())
        return (statistics.mean(words["R"]) - statistics.mean(words["P"]),
                statistics.mean(lines["R"]) - statistics.mean(lines["P"]), mi, 1 - cosine(prof["R"], prof["P"]))

    obs = stats([t for _, t, _ in items])
    by_page: dict[str, list[int]] = {}
    for k, (page, _, _) in enumerate(items):
        by_page.setdefault(page, []).append(k)
    null = []
    for _ in range(2000):
        types = [None] * len(items)
        for ix in by_page.values():
            ts = [items[k][1] for k in ix]
            rng.shuffle(ts)
            for k, t in zip(ix, ts):
                types[k] = t
        null.append(stats(types))
    names = ["words per paragraph, red minus plain", "lines per paragraph, red minus plain",
             "opening glyph tied to star type (bits)", "difference in glyph make-up"]
    for k, name in enumerate(names):
        col = [x[k] for x in null]
        if k < 2:
            p = sum(abs(x) >= abs(obs[k]) for x in col) / len(col)
        else:
            p = sum(x >= obs[k] for x in col) / len(col)
        print(f"   {name:42s} {obs[k]:+8.3f}   random within page: {statistics.mean(col):+.3f} ± {statistics.stdev(col):.3f}   p = {p:.2f}")
        res[name] = {"observed": obs[k], "null_mean": statistics.mean(col), "null_sd": statistics.stdev(col), "p": p}

    # paragraphs one apart (always different types, bar the breaks) against two apart (same type)
    def bag(p):
        return Counter(w for ln in p for w in ln)
    one, two = [], []
    for page in by_page:
        ps = [i[2] for i in items if i[0] == page]
        one += [cosine(bag(a), bag(b)) for a, b in zip(ps, ps[1:])]
        two += [cosine(bag(a), bag(b)) for a, b in zip(ps, ps[2:])]
    print(f"   shared words, paragraphs next to each other (different stars): {statistics.mean(one):.3f}; "
          f"two apart (same star): {statistics.mean(two):.3f}")
    res["neighbours"] = {"one_apart": statistics.mean(one), "two_apart": statistics.mean(two)}
    (tournament.RESULTS / "stars.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
