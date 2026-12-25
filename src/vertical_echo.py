"""Was the text made by copying words from the line above?

The self-citation hypothesis (Timm & Schinner) says a scribe produced each word
by copying a nearby earlier word, usually from a line or two above, and altering
it slightly. If so, a word should resemble the word sitting directly above it
more than it resembles the other words of that line.

For each word (not first or last in its line) and each horizontal offset, this
measures how often the word `d` lines up and `offset` words across is within one
edit of it. Chance is the same count after shuffling the upper line's words
among themselves, which keeps what the line contains and removes only where each
word sits.

    python -I src/vertical_echo.py
"""
from __future__ import annotations

import json
import random
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # scripts run with python -I

import controls  # noqa: E402
import generators  # noqa: E402
import tournament  # noqa: E402
from fingerprint import reflow, within_one_edit  # noqa: E402

OFFSETS = (-3, -2, -1, 0, 1, 2, 3)
N_SHUFFLE = 200


def paragraphs(rows) -> list[list[list[str]]]:
    """Lines grouped into paragraphs (same page, broken at each paragraph start)."""
    out, cur, page = [], [], None
    for r in rows:
        if r.page != page or r.para_start:
            if cur:
                out.append(cur)
            cur, page = [], r.page
        cur.append(r.tokens)
    if cur:
        out.append(cur)
    return out


def echo(paras, depth: int = 1, seed: int = 0, exact: bool = False) -> dict[int, tuple[float, float, float]]:
    """offset -> (observed rate, chance rate, z)."""
    pairs = [(p[i], p[i - depth]) for p in paras for i in range(depth, len(p))
             if len(p[i]) >= 3 and len(p[i - depth]) >= 3]
    same = (lambda a, b: a == b) if exact else within_one_edit

    def count(uppers):
        hit = {o: 0 for o in OFFSETS}
        n = {o: 0 for o in OFFSETS}
        for (low, _), up in zip(pairs, uppers):
            for i in range(1, len(low) - 1):
                for o in OFFSETS:
                    j = i + o
                    if 1 <= j < len(up) - 1:
                        n[o] += 1
                        hit[o] += same(low[i], up[j])
        return {o: hit[o] / n[o] if n[o] else 0.0 for o in OFFSETS}

    obs = count([up for _, up in pairs])
    rng = random.Random(seed)
    draws = []
    for _ in range(N_SHUFFLE):
        draws.append(count([[up[0]] + rng.sample(up[1:-1], len(up) - 2) + [up[-1]] for _, up in pairs]))
    out = {}
    for o in OFFSETS:
        v = [d[o] for d in draws]
        mu, sd = statistics.mean(v), statistics.stdev(v)
        out[o] = (obs[o], mu, (obs[o] - mu) / sd if sd else 0.0)
    return out


def as_rows(lines, template_rows):
    """Give generated or control lines the page/paragraph layout of the real rows."""
    return [tournament.Row(r.page, r.para_start, ln) for r, ln in zip(template_rows, lines)]


def main() -> None:
    rows = tournament.rows()
    fit, held = tournament.split(rows)
    slots = tournament.layout(held)
    template = [len(r.tokens) for r in rows]
    texts = {
        "real, whole text": paragraphs(rows),
        "real, fit half": paragraphs(fit),
        "real, held half": paragraphs(held),
        "latin (Pliny), same layout": paragraphs(as_rows(reflow(controls.pliny(), template), rows)),
        "naibbe, same layout": paragraphs(as_rows(reflow(controls.naibbe_greshko(), template), rows)),
        "wheel, no message": paragraphs(as_rows(generators.wheel_counted_pos(fit, slots, random.Random(1))[0], held)),
        # self-citation has its own lines and no pages: treat every 12 lines as a paragraph
        "self-citation (published)": [controls.self_citation(1)[i:i + 12]
                                      for i in range(0, len(controls.self_citation(1)), 12)],
    }
    res = {}
    for label, depth, exact in (("line directly above, within one edit", 1, False),
                                ("two lines above, within one edit", 2, False),
                                ("line directly above, identical word", 1, True)):
        print(f"\n{label}: observed rate / chance (z), by horizontal offset in words")
        print(f"{'':28s}" + "".join(f"{o:>+18d}" for o in OFFSETS))
        for name, paras in texts.items():
            e = echo(paras, depth=depth, exact=exact)
            res.setdefault(label, {})[name] = {str(o): v for o, v in e.items()}
            print(f"{name:28s}" + "".join(f"  {e[o][0]:.3f}/{e[o][1]:.3f} ({e[o][2]:3.0f})" for o in OFFSETS))
    (tournament.RESULTS / "vertical_echo.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
