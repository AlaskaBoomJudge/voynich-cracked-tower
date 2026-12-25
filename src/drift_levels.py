"""How much of the page-to-page difference in glyph make-up sits at each level?

Each page is described by the relative frequencies of its glyph units. The
spread of pages around the overall average is split, level inside level:

    Currier language > hand > section > sheet > page

Small pages differ by chance alone, so the sheet and page levels are compared
with simulated pages made of whole words drawn from their section's word pool
(same sizes, no real drift). What is left after subtracting that is real drift.

Order matters where levels overlap: language A is entirely hand 1, so whatever
they share is credited to language.

    python -I src/drift_levels.py
"""
from __future__ import annotations

import json
import random
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # scripts run with python -I

import bifolio  # noqa: E402
import generators  # noqa: E402
import tournament  # noqa: E402

LEVELS = ["language", "hand", "section", "sheet", "page"]
N_SIM = 100


def keys(m: dict) -> list[tuple]:
    sec, lang, hand = m["group"]
    return [(lang,), (lang, hand), (lang, hand, sec), (lang, hand, sec, m["sheet"])]


def decompose(pages: list[str], vec: dict[str, dict], meta: dict) -> dict[str, float]:
    units = sorted({u for p in pages for u in vec[p]})

    def mean(ps):
        return [sum(vec[p].get(u, 0.0) for p in ps) / len(ps) for u in units]

    groups: list[dict] = [{} for _ in range(4)]
    for p in pages:
        for lvl, k in enumerate(keys(meta[p])):
            groups[lvl].setdefault(k, []).append(p)
    means = [{k: mean(ps) for k, ps in g.items()} for g in groups]
    grand = mean(pages)
    ss = dict.fromkeys(LEVELS, 0.0)
    for p in pages:
        chain = [grand] + [means[lvl][k] for lvl, k in enumerate(keys(meta[p]))]
        chain.append([vec[p].get(u, 0.0) for u in units])
        for name, a, b in zip(LEVELS, chain, chain[1:]):
            ss[name] += sum((y - x) ** 2 for x, y in zip(a, b))
    return ss


def main() -> None:
    meta = bifolio.page_meta()
    toks: dict[str, list[str]] = {}
    for r in tournament.rows():
        toks.setdefault(r.page, []).extend(r.tokens)
    pages = [p for p in toks if p in meta and len(toks[p]) >= 30 and not re.search(r"\d[rv]\d", p)
             and meta[p]["group"][1] in ("A", "B") and meta[p]["group"][2]]
    counts = {p: Counter(u for w in toks[p] for _, u in generators.wheel_parse(w)) for p in pages}
    size = {p: sum(c.values()) for p, c in counts.items()}
    vec = {p: {u: c / size[p] for u, c in counts[p].items()} for p in pages}
    real = decompose(pages, vec, meta)

    # chance: every page made of whole words drawn from its section's word pool, same
    # number of words. Drawing whole words keeps the units of a word together, as in
    # the real text; drawing units one by one would understate chance variation.
    pool: dict[tuple, list[str]] = {}
    for p in pages:
        pool.setdefault(keys(meta[p])[2], []).extend(toks[p])
    parsed = {}
    rng = random.Random(0)
    null = dict.fromkeys(LEVELS, 0.0)
    for _ in range(N_SIM):
        sim = {}
        for p in pages:
            draw: Counter = Counter()
            for w in rng.choices(pool[keys(meta[p])[2]], k=len(toks[p])):
                if w not in parsed:
                    parsed[w] = [u for _, u in generators.wheel_parse(w)]
                draw.update(parsed[w])
            n = sum(draw.values())
            sim[p] = {u: v / n for u, v in draw.items()}
        for k, v in decompose(pages, sim, meta).items():
            null[k] += v / N_SIM

    print(f"{len(pages)} pages, {len({keys(meta[p])[3] for p in pages})} sheets")
    total = sum(real.values())
    drift = {k: real[k] - (null[k] if k in ("sheet", "page") else 0.0) for k in LEVELS}
    signal = sum(drift.values())
    print(f"{'level':10s}{'raw share':>11s}{'chance alone':>14s}{'real drift share':>18s}")
    for k in LEVELS:
        chance = null[k] / total if k in ("sheet", "page") else 0.0
        print(f"{k:10s}{real[k] / total:11.1%}{chance:14.1%}{drift[k] / signal:18.1%}")
    (tournament.RESULTS / "drift_levels.json").write_text(json.dumps(
        {"raw": real, "chance": null, "drift_share": {k: drift[k] / signal for k in LEVELS},
         "n_pages": len(pages)}, indent=1))


if __name__ == "__main__":
    main()
