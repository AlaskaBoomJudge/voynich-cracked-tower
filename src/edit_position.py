"""When nearby words are near-copies of each other, WHERE do they differ?

Takes pairs of words exactly one edit apart and sorts them by where the edit
sits: at the start of the word, in the middle, or at the end. For each place it
compares how common such pairs are between neighbouring lines (1-3 apart) with
how common they are between distant lines (150-400 apart).

  - A language that builds words as stem + ending predicts the local excess at
    the END (the same stem recurring with different endings).
  - Copy-and-alter production predicts an excess wherever the alteration rules
    act, with no special role for the end.

    python -I src/edit_position.py
"""
from __future__ import annotations

import json
import random
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # scripts run with python -I

import controls  # noqa: E402
import locality  # noqa: E402
import tournament  # noqa: E402
from fingerprint import reflow, within_one_edit  # noqa: E402

PLACES = ("start", "middle", "end")
MAX_PAIRS = 4000


def place(a: str, b: str) -> str | None:
    """Where two words one edit apart differ; None if identical or ambiguous."""
    if a == b:
        return None
    pre = 0
    while pre < min(len(a), len(b)) and a[pre] == b[pre]:
        pre += 1
    suf = 0
    while suf < min(len(a), len(b)) - pre and a[-1 - suf] == b[-1 - suf]:
        suf += 1
    if pre == 0 and suf == 0:
        return None
    return "start" if pre == 0 else "end" if suf == 0 else "middle"


def tally(lines, lo: int, hi: int, rng) -> tuple[Counter, int]:
    n = len(lines)
    cand = [(i, i + d) for i in range(n) for d in range(lo, hi + 1) if i + d < n]
    if len(cand) > MAX_PAIRS:
        cand = rng.sample(cand, MAX_PAIRS)
    c: Counter = Counter()
    total = 0
    for i, j in cand:
        for a in lines[i]:
            for b in lines[j]:
                total += 1
                if a != b and within_one_edit(a, b):
                    p = place(a, b)
                    if p:
                        c[p] += 1
    return c, total


def main() -> None:
    rows = tournament.rows()
    template = [len(r.tokens) for r in rows]
    texts = {
        "real, whole text": [r.tokens for r in rows],
        "real, language A only": [r.tokens for r in rows if r.page in locality.A_PAGES],
        "real, language B only": [r.tokens for r in rows if r.page in locality.B_PAGES],
        "self-citation (published)": controls.self_citation(1),
        "latin (Pliny), same layout": reflow(controls.pliny(), template),
        "latin (Caesar)": reflow(controls.caesar(), template),
        "italian": reflow(controls.italian(), template),
        "german": reflow(controls.german(), template),
    }
    res = {}
    print("pairs one edit apart: share by place among distant lines, and local excess (near rate / far rate)")
    print(f"{'':28s}" + "".join(f"{p + ' share':>14s}" for p in PLACES) + "".join(f"{p + ' excess':>15s}" for p in PLACES))
    for name, lines in texts.items():
        lines = [ln for ln in lines if len(ln) >= 3]
        rng = random.Random(0)
        near, n_near = tally(lines, 1, 3, rng)
        far, n_far = tally(lines, 150, 400, rng)
        tot_far = sum(far.values())
        share = {p: far[p] / tot_far for p in PLACES}
        excess = {p: (near[p] / n_near) / (far[p] / n_far) if far[p] else 0.0 for p in PLACES}
        res[name] = {"share": share, "excess": excess, "near_counts": dict(near), "far_counts": dict(far)}
        print(f"{name:28s}" + "".join(f"{share[p]:14.2f}" for p in PLACES) + "".join(f"{excess[p]:15.2f}" for p in PLACES)
              + f"   (near counts {near['start']}/{near['middle']}/{near['end']})")
    (tournament.RESULTS / "edit_position.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
