"""A word space for the manuscript, and what organises it.

Each of the 200 commonest words gets a vector describing the company it keeps:
which of those same words appear within two places of it on the same line
(weighted by positive pointwise mutual information). Two questions:

1. Do words that keep the same company also LOOK alike? For each word, its three
   nearest neighbours in the space are checked for spelling similarity, against
   the rate among all word pairs. In a homophonic cipher, interchangeable spellings
   of one letter keep the same company without looking alike. In a copy-and-alter
   text, or one where spelling tracks function, they look alike.

2. What are the main axes? The leading directions of the space are found, and for
   each we ask how much of it is predictable from spelling alone (first glyph,
   last glyph, length), and list the words at each extreme.

    python -I src/word_space.py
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
from fingerprint import reflow  # noqa: E402

N_WORDS = 200
WINDOW = 2
N_AXES = 4


def edit_distance(a: str, b: str, cap: int = 3) -> int:
    if abs(len(a) - len(b)) >= cap:
        return cap
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return min(prev[-1], cap)


def build(lines):
    freq = Counter(w for ln in lines for w in ln)
    words = [w for w, _ in freq.most_common(N_WORDS)]
    idx = {w: i for i, w in enumerate(words)}
    k = len(words)
    co = [[0.0] * k for _ in range(k)]
    for ln in lines:
        ids = [idx.get(w) for w in ln]
        for i, a in enumerate(ids):
            if a is None:
                continue
            for j in range(max(0, i - WINDOW), min(len(ids), i + WINDOW + 1)):
                b = ids[j]
                if j != i and b is not None:
                    co[a][b] += 1
    row = [sum(r) for r in co]
    col = [sum(co[i][j] for i in range(k)) for j in range(k)]
    total = sum(row)
    ppmi = [[max(0.0, math.log2(co[i][j] * total / (row[i] * col[j]))) if co[i][j] else 0.0
             for j in range(k)] for i in range(k)]
    return words, ppmi


def cosine_matrix(m):
    norms = [math.sqrt(sum(x * x for x in r)) or 1.0 for r in m]
    k = len(m)
    return [[sum(a * b for a, b in zip(m[i], m[j])) / (norms[i] * norms[j]) if i != j else -1.0
             for j in range(k)] for i in range(k)]


def neighbour_spelling(words, cos) -> dict:
    """Share of top-3 neighbours within 1 or 2 edits, against all pairs."""
    k = len(words)
    near1 = near2 = n = 0
    for i in range(k):
        top = sorted(range(k), key=lambda j: -cos[i][j])[:3]
        for j in top:
            d = edit_distance(words[i], words[j])
            near1 += d <= 1
            near2 += d <= 2
            n += 1
    base1 = base2 = m = 0
    for i in range(k):
        for j in range(i + 1, k):
            d = edit_distance(words[i], words[j])
            base1 += d <= 1
            base2 += d <= 2
            m += 1
    return {"nn_within1": near1 / n, "all_within1": base1 / m, "nn_within2": near2 / n, "all_within2": base2 / m}


def axes(m, n_axes: int = N_AXES):
    """Leading directions of the centred space (power iteration on the Gram matrix)."""
    k = len(m)
    means = [sum(m[i][j] for i in range(k)) / k for j in range(k)]
    c = [[m[i][j] - means[j] for j in range(k)] for i in range(k)]
    gram = [[sum(a * b for a, b in zip(c[i], c[j])) for j in range(k)] for i in range(k)]
    total = sum(gram[i][i] for i in range(k))
    rng = random.Random(0)
    out = []
    for _ in range(n_axes):
        v = [rng.random() - 0.5 for _ in range(k)]
        lam = 0.0
        for _ in range(150):
            w = [sum(g * x for g, x in zip(gram[i], v)) for i in range(k)]
            lam = math.sqrt(sum(x * x for x in w))
            v = [x / lam for x in w]
        out.append((v, lam / total))
        for i in range(k):
            gi, vi = gram[i], v[i]
            for j in range(k):
                gi[j] -= lam * vi * v[j]
    return out


def eta_squared(values, groups) -> float:
    """Share of variance in `values` explained by a grouping (one-way)."""
    mean = sum(values) / len(values)
    by: dict = {}
    for v, g in zip(values, groups):
        by.setdefault(g, []).append(v)
    between = sum(len(v) * (sum(v) / len(v) - mean) ** 2 for v in by.values())
    total = sum((v - mean) ** 2 for v in values)
    # small groups inflate the figure: subtract what a random grouping of this shape gives
    chance = (len(by) - 1) / (len(values) - 1)
    return max(0.0, (between / total - chance) / (1 - chance)) if total else 0.0


def analyse(lines) -> dict:
    words, ppmi = build(lines)
    res = neighbour_spelling(words, cosine_matrix(ppmi))
    ax = axes(ppmi)
    res["axes"] = []
    for v, share in ax:
        order = sorted(range(len(words)), key=lambda i: v[i])
        res["axes"].append({
            "variance_share": share,
            "by_first": eta_squared(v, [w[0] for w in words]),
            "by_last": eta_squared(v, [w[-1] for w in words]),
            "by_length": eta_squared(v, [min(len(w), 8) for w in words]),
            "low": [words[i] for i in order[:8]], "high": [words[i] for i in order[-8:]],
        })
    res["coords"] = {w: [round(ax[0][0][i], 4), round(ax[1][0][i], 4)] for i, w in enumerate(words)}
    return res


def main() -> None:
    rows = tournament.rows()
    fit, _ = tournament.split(rows)
    template = [len(r.tokens) for r in rows]
    texts = {
        "real manuscript": [r.tokens for r in rows],
        "latin (Pliny)": reflow(controls.pliny(), template),
        "german": reflow(controls.german(), template),
        "italian": reflow(controls.italian(), template),
        "naibbe (of Pliny)": reflow(controls.naibbe_greshko(), template),
        "self-citation (published)": controls.self_citation(1),
        "wheel, no message": generators.wheel_counted_pos(fit, tournament.layout(rows), random.Random(1))[0],
    }
    res = {}
    print("1. Do words that keep the same company look alike?")
    print(f"{'':28s}{'neighbours within 1 edit':>26s}{'all pairs':>11s}{'lift':>7s}{'within 2 edits':>17s}{'all pairs':>11s}{'lift':>7s}")
    for name, lines in texts.items():
        r = analyse(lines)
        res[name] = r
        print(f"{name:28s}{r['nn_within1']:26.3f}{r['all_within1']:11.3f}{r['nn_within1'] / r['all_within1'] if r['all_within1'] else 0:7.1f}"
              f"{r['nn_within2']:17.3f}{r['all_within2']:11.3f}{r['nn_within2'] / r['all_within2'] if r['all_within2'] else 0:7.1f}")
    print("\n2. Leading axes: share of the space, and how much spelling alone predicts each (0 to 1)")
    for name, r in res.items():
        print(f"  {name}")
        for i, a in enumerate(r["axes"], 1):
            print(f"    axis {i}: {a['variance_share']:.1%} of space | first glyph {a['by_first']:.2f}  last glyph {a['by_last']:.2f}  length {a['by_length']:.2f}"
                  f" | {' '.join(a['low'][:6])}  <->  {' '.join(a['high'][-6:])}")
    (tournament.RESULTS / "word_space.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
