"""A candidate recipe for how the text could have been made, tested end to end.

Ingredients, all meaningless:
  1. the wheel: word shape, with the start of each word chosen knowing how the
     previous word ended (rounds 2-3);
  2. one habit: after a bench word with `e`, half the time start the next word's
     core with a gallows (round 6);
  3. an echo: now and then the next word is a word from the last few lines,
     written again either unchanged or with one change.

The echo has two rates (copy, copy-with-a-change) and a memory span in lines. They
are set from the FIT half's reuse figures and everything is scored on the HELD
half: the 15-measurement bench, the reuse-by-distance profile, and the
word-to-word link.

    python -I src/echo_wheel.py
"""
from __future__ import annotations

import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # scripts run with python -I

import generators  # noqa: E402
import habit_rule  # noqa: E402
import locality  # noqa: E402
import map_link as M  # noqa: E402
import slot_order as S  # noqa: E402
import tournament  # noqa: E402
from fingerprint import within_one_edit  # noqa: E402


def first_weight(model, pc, state, word) -> float:
    """How readily the wheel would start `word` here (keeps the boundary link for copies)."""
    s = model.samplers.get((pc, state, 0)) or model.samplers.get(("m", state, 0))
    if not s:
        return 1e-4
    ev = generators.wheel_parse(word)[0]
    prev = 0
    for item, c in zip(s.items, s.cum):
        if item == ev:
            return (c - prev) / s.cum[-1] + 1e-4
        prev = c
    return 1e-4


def make(copy: float, alter: float, span: int, pair_rule: float = 0.5):
    """Wheel generator with an echo.

    With probability `copy` the next word is a word from the last `span` lines of
    the page, written again unchanged. With probability `alter` it is such a word
    written with one change (the wheel is asked for words until one comes out a
    single edit away). Otherwise it is a fresh word from the wheel.
    Copying words in proportion to how often they already occur leaves overall
    word frequencies as they were.
    """

    def gen(fit, slots, rng):
        model = generators.WheelModel(fit, positional=True, linked=True, count_cap=5)
        out = []
        recent: list[list[str]] = []
        page = None
        for sl in slots:
            if sl.page != page:
                recent, page = [], sl.page
            before = [w for ln in recent[-span:] for w in ln] if span else []
            state, prev_bench_e = "^", False
            line = []
            for i in range(sl.n_tokens):
                pc = model.cls(i, sl.n_tokens)
                memory = before + line
                for _ in range(20):
                    u = rng.random()
                    if memory and u < copy + alter:
                        cands = rng.sample(memory, min(4, len(memory)))
                        src = rng.choices(cands, [first_weight(model, pc, state, c) for c in cands])[0]
                        w = src
                        if u >= copy:
                            for _ in range(150):
                                prop, _ = model.word(rng, pc, state)
                                if prop != src and within_one_edit(prop, src):
                                    w = prop
                                    break
                        nxt = ("_", generators.wheel_parse(w)[-1])
                    else:
                        w, nxt = model.word(rng, pc, state)
                    if not (pair_rule and prev_bench_e and not habit_rule.gallows_first(w) and rng.random() < pair_rule):
                        break
                line.append(w)
                state = nxt
                prev_bench_e = M.shape(w) == "B" and M.K.e_run(w) > 0
            out.append(line)
            recent.append(line)
        return out, model.n_params + 4

    return gen


def reuse(lines) -> tuple[float, float]:
    """(identical, near-copy) reuse 1-3 lines apart, relative to distant text."""
    rng = random.Random(0)
    lines = [ln for ln in lines if len(ln) >= 3]
    fs, fn = locality.rates(lines, 150, 400, rng)
    s, n = locality.rates(lines, 1, 3, rng)
    return s / fs, n / fn


def main() -> None:
    rows = tournament.rows()
    fit, held = tournament.split(rows)
    slots = tournament.layout(held)
    target = reuse([r.tokens for r in fit])
    print(f"fit-half reuse 1-3 lines apart: identical x{target[0]:.2f}, near-copy x{target[1]:.2f}")

    print("\ncalibration (generated text, one seed): identical / near-copy reuse")
    best, best_err = None, 1e9
    for span in (4, 12):
        for repeat in (0.03, 0.06, 0.10):
            for near in (0.05, 0.10, 0.20):
                r = reuse(make(repeat, near, span)(fit, slots, random.Random(5))[0])
                err = abs(r[0] - target[0]) + abs(r[1] - target[1])
                flag = ""
                if err < best_err:
                    best, best_err, flag = (repeat, near, span), err, " *"
                print(f"  span {span:2d} copy {repeat:4.2f} alter {near:4.2f}:  x{r[0]:.2f} / x{r[1]:.2f}{flag}")
    repeat, near, span = best
    print(f"chosen: copy {repeat}, alter {near}, span {span} lines")

    entries = {
        "oracle (real text)": generators.oracle,
        "wheel only": generators.wheel_counted_pos,
        "wheel + habit": habit_rule.make_rule("pair", 0.5),
        "wheel + echo": make(repeat, near, span, pair_rule=0.0),
        "wheel + habit + echo": make(repeat, near, span),
    }
    board = tournament.evaluate(entries, out_name="round7")

    print("\nreuse by distance in lines, relative to distant text (identical | near-copy)")
    cols = [f"{lo}-{hi}" if lo != hi else str(lo) for lo, hi in locality.BANDS]
    print(f"{'':24s}" + "".join(f"{c:>12s}" for c in cols[:7]))
    texts = {"real, held half": [r.tokens for r in held]}
    for name in ("wheel only", "wheel + echo", "wheel + habit + echo"):
        texts[name] = entries[name](fit, slots, random.Random(1))[0]
    extra = {}
    for name, lines in texts.items():
        p = locality.profile(lines)
        link = S.lag_profile(lines, lags=(1, 2))
        extra[name] = {"profile": p, "link": link[1], "lag2": link[2]}
        print(f"{name:24s}" + "".join(f"  {p[c][0]:4.2f}|{p[c][1]:4.2f} " for c in cols[:7]))
    print("\nword-to-word link in the core (bits, z):")
    for name, e in extra.items():
        print(f"  {name:24s} {e['link'][0]:.3f} ({e['link'][1]:.0f})   two apart {e['lag2'][0]:.3f}")
    (tournament.RESULTS / "echo_wheel.json").write_text(json.dumps(
        {"chosen": {"repeat": repeat, "near": near, "span": span}, "target": target,
         "extra": {k: {"profile": v["profile"], "link": v["link"], "lag2": v["lag2"]} for k, v in extra.items()},
         "passed": {k: v["passed"] for k, v in board.items()}}, indent=1))


if __name__ == "__main__":
    main()
