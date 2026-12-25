"""How local is word reuse?

For two lines a given distance apart, the chance that a word from one and a word
from the other are identical, or differ by exactly one edit. Reported relative to
a far baseline (lines 150-400 lines apart in the running text), so 1.0 means "no
more alike than distant text".

  - Copy-and-alter production predicts a sharp peak over the nearest few lines.
  - Subject matter predicts a plateau across a page or section.

    python -I src/locality.py
"""
from __future__ import annotations

import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # scripts run with python -I

import controls  # noqa: E402
import generators  # noqa: E402
import tournament  # noqa: E402
from fingerprint import reflow, within_one_edit  # noqa: E402

BANDS = [(1, 1), (2, 2), (3, 3), (4, 5), (6, 9), (10, 19), (20, 39), (40, 79), (80, 149)]
FAR = (150, 400)
MAX_PAIRS = 1500        # line pairs sampled per band


def rates(lines, lo: int, hi: int, rng) -> tuple[float, float]:
    """(identical rate, one-edit-but-not-identical rate) for line pairs lo..hi apart."""
    n = len(lines)
    cand = [(i, i + d) for i in range(n) for d in range(lo, hi + 1) if i + d < n]
    if len(cand) > MAX_PAIRS:
        cand = rng.sample(cand, MAX_PAIRS)
    same = near = total = 0
    for i, j in cand:
        for a in lines[i]:
            for b in lines[j]:
                total += 1
                if a == b:
                    same += 1
                elif within_one_edit(a, b):
                    near += 1
    return same / total, near / total


def profile(lines, seed: int = 0) -> dict:
    rng = random.Random(seed)
    lines = [ln for ln in lines if len(ln) >= 3]
    far_same, far_near = rates(lines, *FAR, rng)
    out = {"far": (far_same, far_near)}
    for lo, hi in BANDS:
        s, n = rates(lines, lo, hi, rng)
        out[f"{lo}-{hi}" if lo != hi else str(lo)] = (s / far_same, n / far_near)
    return out


def main() -> None:
    rows = tournament.rows()
    fit, held = tournament.split(rows)
    template = [len(r.tokens) for r in rows]
    by_lang = {"A": [r.tokens for r in rows if r.page in A_PAGES], "B": [r.tokens for r in rows if r.page in B_PAGES]}
    texts = {
        "real, whole text": [r.tokens for r in rows],
        "real, language A only": by_lang["A"],
        "real, language B only": by_lang["B"],
        "latin (Pliny), same layout": reflow(controls.pliny(), template),
        "latin (Caesar)": reflow(controls.caesar(), template),
        "german": reflow(controls.german(), template),
        "naibbe (of Pliny)": reflow(controls.naibbe_greshko(), template),
        "self-citation (published)": controls.self_citation(1),
        "wheel, no message": generators.wheel_counted_pos(fit, tournament.layout(rows), random.Random(1))[0],
    }
    res = {}
    cols = [f"{lo}-{hi}" if lo != hi else str(lo) for lo, hi in BANDS]
    for kind, k in (("identical words", 0), ("one edit apart", 1)):
        print(f"\n{kind}: rate relative to distant text, by distance in lines   (far = absolute rate at {FAR[0]}-{FAR[1]} lines)")
        print(f"{'':28s}" + "".join(f"{c:>8s}" for c in cols) + f"{'far':>9s}")
        for name, lines in texts.items():
            p = res.get(name) or profile(lines)
            res[name] = p
            print(f"{name:28s}" + "".join(f"{p[c][k]:8.2f}" for c in cols) + f"{p['far'][k]:9.4f}")
    (tournament.RESULTS / "locality.json").write_text(json.dumps(res, indent=1))


def _lang_pages() -> tuple[set, set]:
    import corpus
    a, b = set(), set()
    for ln in corpus.primary_lines():
        (a if ln.language == "A" else b if ln.language == "B" else set()).add(ln.page)
    return a, b


A_PAGES, B_PAGES = _lang_pages()

if __name__ == "__main__":
    main()
