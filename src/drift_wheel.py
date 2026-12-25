"""Local reuse without copying: a wheel whose preferences drift from page to page.

The echo (echo_wheel.py) reproduces the manuscript's reuse of identical words in
nearby lines but destroys its wealth of one-off words, because a copied word is
never a new word. This tries the other explanation of local reuse: nothing is
copied, but each page has its own taste. On each page every glyph unit of the
wheel is made somewhat more or less likely than usual, by a random factor. Words
on a page then resemble each other because they are built with the same
favourites, while still being freshly built.

One parameter: `spread`, how far a page's tastes stray from the average
(0 = no drift). It is set from the FIT half's reuse figures and everything is
scored on the HELD half.

    python -I src/drift_wheel.py
"""
from __future__ import annotations

import copy
import json
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # scripts run with python -I

import echo_wheel  # noqa: E402
import generators  # noqa: E402
import habit_rule  # noqa: E402
import locality  # noqa: E402
import map_link as M  # noqa: E402
import slot_order as S  # noqa: E402
import tournament  # noqa: E402


def tilt(sampler, mult):
    """A copy of a sampler with each unit's weight multiplied by that unit's factor."""
    weights = {}
    prev = 0
    for item, c in zip(sampler.items, sampler.cum):
        weights[item] = (c - prev) * mult.get(item, 1.0)
        prev = c
    return generators.Sampler(weights)


def page_model(model, rng, spread: float):
    """The wheel as one page would use it."""
    units = {ev for s in model.samplers.values() for ev in s.items if ev != generators.SPACE}
    # log-normal factors with mean 1
    mult = {u: math.exp(rng.gauss(-spread * spread / 2, spread)) for u in units}
    m = copy.copy(model)
    m.samplers = {k: tilt(s, mult) for k, s in model.samplers.items()}
    m.start = tilt(model.start, mult)
    return m


def make(spread: float, pair_rule: float = 0.5, per: str = "page", block: int = 8):
    def gen(fit, slots, rng):
        base = generators.WheelModel(fit, positional=True, linked=True, count_cap=5)
        out = []
        model, key = base, None
        for n, sl in enumerate(slots):
            k = sl.page if per == "page" else (sl.page, n // block)
            if k != key:
                key = k
                model = page_model(base, rng, spread) if spread > 0 else base
            state, prev_bench_e = "^", False
            line = []
            for i in range(sl.n_tokens):
                pc = model.cls(i, sl.n_tokens)
                for _ in range(20):
                    w, nxt = model.word(rng, pc, state)
                    if not (pair_rule and prev_bench_e and not habit_rule.gallows_first(w) and rng.random() < pair_rule):
                        break
                line.append(w)
                state = nxt
                prev_bench_e = M.shape(w) == "B" and M.K.e_run(w) > 0
            out.append(line)
        return out, base.n_params + 2

    return gen


def main() -> None:
    rows = tournament.rows()
    fit, held = tournament.split(rows)
    slots = tournament.layout(held)
    target = echo_wheel.reuse([r.tokens for r in fit])
    print(f"fit-half reuse 1-3 lines apart: identical x{target[0]:.2f}, near-copy x{target[1]:.2f}")
    print("\ncalibration (one seed): identical / near-copy reuse by spread of page tastes")
    best, best_err = 0.0, 1e9
    for spread in (0.0, 0.3, 0.5, 0.7, 0.9, 1.1, 1.4):
        r = echo_wheel.reuse(make(spread)(fit, slots, random.Random(5))[0])
        err = abs(r[0] - target[0]) + abs(r[1] - target[1])
        flag = ""
        if err < best_err:
            best, best_err, flag = spread, err, " *"
        print(f"  spread {spread:.1f}:  x{r[0]:.2f} / x{r[1]:.2f}{flag}")
    print(f"chosen spread: {best}")

    entries = {
        "oracle (real text)": generators.oracle,
        "wheel + habit": habit_rule.make_rule("pair", 0.5),
        "wheel + habit + drift": make(best),
        "wheel + drift, no habit": make(best, pair_rule=0.0),
    }
    board = tournament.evaluate(entries, out_name="round8")

    cols = [f"{lo}-{hi}" if lo != hi else str(lo) for lo, hi in locality.BANDS]
    print("\nreuse by distance in lines, relative to distant text (identical | near-copy)")
    print(f"{'':24s}" + "".join(f"{c:>12s}" for c in cols[:8]))
    texts = {"real, held half": [r.tokens for r in held]}
    for name in ("wheel + habit", "wheel + habit + drift"):
        texts[name] = entries[name](fit, slots, random.Random(1))[0]
    extra = {}
    for name, lines in texts.items():
        p = locality.profile(lines)
        link = S.lag_profile(lines, lags=(1, 2))
        extra[name] = {"profile": p, "link": link[1], "lag2": link[2]}
        print(f"{name:24s}" + "".join(f"  {p[c][0]:4.2f}|{p[c][1]:4.2f} " for c in cols[:8]))
    print("\nword-to-word link in the core (bits, z):")
    for name, e in extra.items():
        print(f"  {name:24s} {e['link'][0]:.3f} ({e['link'][1]:.0f})   two apart {e['lag2'][0]:.3f}")
    (tournament.RESULTS / "drift_wheel.json").write_text(json.dumps(
        {"spread": best, "target": target, "extra": extra,
         "passed": {k: v["passed"] for k, v in board.items()}}, indent=1))


if __name__ == "__main__":
    main()
