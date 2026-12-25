"""Is the sheet, not the page sequence, the unit the text was written in?

A bifolium is one sheet folded to make two leaves (four pages). In a bound quire
the two leaves of a sheet can be far apart in reading order. If the text was
written sheet by sheet, pages on the same sheet should resemble each other more
than pages that merely face each other in the bound book.

Page pairs are compared only within the same section, Currier language and hand.
Similarity: cosine between the pages' glyph-unit frequency profiles, and overlap
of their word types.

    python -I src/bifolio.py
"""
from __future__ import annotations

import json
import math
import re
import statistics
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # scripts run with python -I

import generators  # noqa: E402
import tournament  # noqa: E402
import voynich  # noqa: E402

KINDS = ["same leaf (front/back)", "same sheet, other leaf", "facing pages, different sheets",
         "same quire, otherwise", "different quire"]


def page_meta() -> dict[str, dict]:
    meta, order = {}, []
    for raw in Path(voynich.DEFAULT_PATH).read_text(encoding="latin-1").splitlines():
        m = re.match(r"^<(f\w+)>\s+<!(.*)>", raw)
        if m and re.match(r"f\d+", m.group(1)):
            d = dict(re.findall(r"\$(\w)=(\w+)", m.group(2)))
            folio = re.match(r"f(\d+)", m.group(1)).group(1)
            # the file letters the first-half leaves a, b, c ... and their partners z, y, x ...
            sheet = {"z": "a", "y": "b", "x": "c", "w": "d", "v": "e", "u": "f"}.get(d.get("F"), d.get("F"))
            meta[m.group(1)] = {"quire": d.get("Q"), "sheet": (d.get("Q"), sheet), "folio": folio,
                                "group": (d.get("I"), d.get("L"), d.get("H")), "pos": len(order)}
            order.append(m.group(1))
    return meta


def cosine(a: Counter, b: Counter) -> float:
    dot = sum(v * b.get(k, 0) for k, v in a.items())
    na, nb = math.sqrt(sum(v * v for v in a.values())), math.sqrt(sum(v * v for v in b.values()))
    return dot / (na * nb) if na and nb else 0.0


def kind(a: dict, b: dict) -> str:
    if a["folio"] == b["folio"]:
        return KINDS[0]
    if a["sheet"] == b["sheet"]:
        return KINDS[1]
    if a["quire"] == b["quire"]:
        return KINDS[2] if abs(a["pos"] - b["pos"]) == 1 else KINDS[3]
    return KINDS[4]


def main() -> None:
    meta = page_meta()
    toks: dict[str, list[str]] = {}
    for r in tournament.rows():
        toks.setdefault(r.page, []).extend(r.tokens)
    pages = [p for p in toks if p in meta and len(toks[p]) >= 30 and not re.search(r"\d[rv]\d", p)]   # skip foldout panels
    units = {p: Counter(u for w in toks[p] for u in generators.wheel_parse(w)) for p in pages}
    types = {p: set(toks[p]) for p in pages}

    res = {}
    for label, pick in (("herbal A, hand 1", ("H", "A", "1")), ("all groups pooled", None)):
        by: dict[str, list[tuple[float, float]]] = {k: [] for k in KINDS}
        for i, a in enumerate(pages):
            for b in pages[i + 1:]:
                ma, mb = meta[a], meta[b]
                if ma["group"] != mb["group"] or (pick and ma["group"] != pick):
                    continue
                by[kind(ma, mb)].append((cosine(units[a], units[b]),
                                         len(types[a] & types[b]) / len(types[a] | types[b])))
        print(f"\n{label}")
        print(f"  {'':34s}{'pairs':>7s}{'unit-profile cosine':>22s}{'word-type overlap':>20s}")
        res[label] = {}
        for k in KINDS:
            v = by[k]
            if len(v) < 3:
                continue
            c = [x[0] for x in v]
            j = [x[1] for x in v]
            se = lambda xs: statistics.stdev(xs) / math.sqrt(len(xs))  # noqa: E731
            res[label][k] = {"n": len(v), "cosine": statistics.mean(c), "cosine_se": se(c),
                             "overlap": statistics.mean(j), "overlap_se": se(j)}
            print(f"  {k:34s}{len(v):7d}{statistics.mean(c):14.4f} ±{se(c):.4f}{statistics.mean(j):13.4f} ±{se(j):.4f}")
    (tournament.RESULTS / "bifolio.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
