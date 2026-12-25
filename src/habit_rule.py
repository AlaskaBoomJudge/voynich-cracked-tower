"""Can one small habit, added to the meaningless wheel, reproduce the word-to-word link?

Word classes (from the core): N neither, B bench only, G gallows only, X both.

Rules, each with ONE strength parameter r:
  same     if the proposed word has the class of the previous word, re-roll with
           probability r (the generic "avoid the previous word's class")
  bench    if the previous word contains a bench and the proposal is bench-only,
           re-roll with probability r
  switch   as `bench`, but the re-roll insists on a word containing a gallows
  pair     if the previous word is a bench word with an e (che, she, chee ...),
           then with probability r insist that this word's core starts with a
           gallows (the single dominant pattern found by link_rank.py)

r is chosen so the generated text matches one number from the FIT half of the
real manuscript. Everything is then scored against the HELD half.

    python -I src/habit_rule.py
"""
from __future__ import annotations

import json
import random
import statistics
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # scripts run with python -I

import cipher  # noqa: E402
import generators  # noqa: E402
import map_link as M  # noqa: E402
import slot_order as S  # noqa: E402
import tournament  # noqa: E402

CL = "NBGX"
GRID = (0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6)
CELLS = [("B", "B"), ("B", "G"), ("X", "B"), ("X", "X"), ("N", "N"), ("N", "G"), ("G", "G")]


def class_matrix(lines, lag: int = 1, n_shuffle: int = 200, seed: int = 0) -> dict:
    """Observed / expected count per (class of word t, class of word t+lag),
    interior words, expected from shuffling interior words within each line."""
    inner = [[M.shape(w) for w in ln] for ln in M.interior(lines)]

    def count(c):
        p: Counter = Counter()
        for ln in c:
            for x, y in zip(ln, ln[lag:]):
                p[(x, y)] += 1
        return p

    obs = count(inner)
    rng = random.Random(seed)
    draws = [count([rng.sample(ln, len(ln)) for ln in inner]) for _ in range(n_shuffle)]
    out = {}
    for a in CL:
        for b in CL:
            v = [d[(a, b)] for d in draws]
            mu, sd = statistics.mean(v), statistics.stdev(v)
            out[(a, b)] = (obs[(a, b)] / mu if mu else 0.0, (obs[(a, b)] - mu) / sd if sd else 0.0)
    return out


def diagonal(m: dict) -> float:
    return statistics.mean(m[(c, c)][0] for c in CL)


def gallows_first(w: str) -> bool:
    core = S.sig(w, cipher.CORE)
    return bool(core) and core[0].strip("ch") in ("k", "t", "p", "f")


def make_rule(kind: str, r: float):
    """A wheel generator with the given habit."""

    def gen(fit, slots, rng):
        model = generators.WheelModel(fit, positional=True, linked=True, count_cap=5)
        out = []
        for sl in slots:
            state = "^"
            prev = None
            prev_bench_e = False
            line = []
            for i in range(sl.n_tokens):
                pc = model.cls(i, sl.n_tokens)
                w, nxt = model.word(rng, pc, state)
                c = M.shape(w)
                if prev is not None and r > 0:
                    if kind == "same":
                        while c == prev and rng.random() < r:
                            w, nxt = model.word(rng, pc, state)
                            c = M.shape(w)
                    elif kind == "bench":
                        while prev in "BX" and c == "B" and rng.random() < r:
                            w, nxt = model.word(rng, pc, state)
                            c = M.shape(w)
                    elif kind == "switch":
                        if prev in "BX" and c == "B" and rng.random() < r:
                            for _ in range(200):
                                w, nxt = model.word(rng, pc, state)
                                c = M.shape(w)
                                if c in "GX":
                                    break
                    elif kind == "pair":
                        if prev_bench_e and not gallows_first(w) and rng.random() < r:
                            for _ in range(200):
                                w, nxt = model.word(rng, pc, state)
                                if gallows_first(w):
                                    break
                            c = M.shape(w)
                line.append(w)
                state = nxt
                prev = c
                prev_bench_e = c == "B" and M.K.e_run(w) > 0
            out.append(line)
        return out, model.n_params + 1

    return gen


def main() -> None:
    fit, held = tournament.split(tournament.rows())
    slots = tournament.layout(held)
    real_fit = [r.tokens for r in fit]
    real_held = [r.tokens for r in held]
    res: dict = {}

    print("Is the bench pattern specific to neighbours? observed/expected (z) by distance, whole text")
    whole = real_fit + real_held
    for cell in (("B", "B"), ("B", "G"), ("G", "B"), ("N", "G")):
        row = [class_matrix(whole, lag)[cell] for lag in (1, 2, 3)]
        res[f"real lag profile {cell[0]}>{cell[1]}"] = row
        print(f"  {cell[0]} then {cell[1]}: " + "   ".join(f"lag {k + 1}: {v[0]:.2f} ({v[1]:3.0f})" for k, v in enumerate(row)))

    # calibrate each rule's single parameter on the FIT half's real figure
    fit_m = class_matrix(real_fit)
    stat = {"same": diagonal, "bench": lambda m: m[("B", "B")][0], "switch": lambda m: m[("B", "B")][0],
            "pair": lambda m: m[("B", "G")][0]}
    targets = {kind: f(fit_m) for kind, f in stat.items()}
    chosen = {}
    print("\ncalibration on the fit half (target, then generated value per r)")
    for kind, target in targets.items():
        vals = {}
        for r in GRID:
            m = class_matrix(make_rule(kind, r)(fit, slots, random.Random(11))[0], n_shuffle=100)
            vals[r] = stat[kind](m)
        chosen[kind] = min(GRID, key=lambda r: abs(vals[r] - target))
        print(f"  {kind:7s} target {target:.2f}: " + "  ".join(f"r={r:.1f}:{v:.2f}" for r, v in vals.items())
              + f"   -> r = {chosen[kind]}")
    res["chosen_r"] = chosen

    entries = {"wheel, no rule": make_rule("same", 0.0)}
    for kind, r in chosen.items():
        entries[f"wheel + {kind} (r={r})"] = make_rule(kind, r)

    def measure(lines):
        m = class_matrix(lines)
        lp = S.lag_profile(lines, lags=(1, 2))
        alt, same = M.alternation(lines)
        return {"cells": {f"{a}>{b}": m[(a, b)] for a, b in CELLS}, "alt": alt, "same": same,
                "link": lp[1], "lag2": lp[2], "given_end": S.conditional_link(lines, S.last_unit)}

    rows = {"real, held half": measure(real_held), "real, fit half": measure(real_fit)}
    for name, gen in entries.items():
        runs = [measure(gen(fit, slots, random.Random(s))[0]) for s in (1, 2, 3)]
        avg = lambda f: (statistics.mean(f(r)[0] for r in runs), statistics.mean(f(r)[1] for r in runs))  # noqa: E731
        rows[name] = {"cells": {k: avg(lambda r, k=k: r["cells"][k]) for k in runs[0]["cells"]},
                      "alt": avg(lambda r: r["alt"]), "same": avg(lambda r: r["same"]),
                      "link": avg(lambda r: r["link"]), "lag2": avg(lambda r: r["lag2"]),
                      "given_end": avg(lambda r: r["given_end"])}
    res["rows"] = rows

    print("\nscored on the held half (wheels: mean of 3 seeds). Ratios are observed/expected.")
    head = [f"{a}>{b}" for a, b in CELLS]
    print(f"{'':26s}" + "".join(f"{h:>7s}" for h in head) + f"{'alt':>7s}{'same':>7s}{'link (z)':>14s}{'given end':>11s}")
    for name, r in rows.items():
        print(f"{name:26s}" + "".join(f"{r['cells'][h][0]:7.2f}" for h in head)
              + f"{r['alt'][0]:7.2f}{r['same'][0]:7.2f}{r['link'][0]:9.3f} ({r['link'][1]:2.0f}){r['given_end'][0]:11.3f}")

    (tournament.RESULTS / "habit_rule.json").write_text(json.dumps(res, indent=1))

    print("\nbench scores (15 measurements, held half)")
    tournament.evaluate({"oracle (real text)": generators.oracle, **entries}, out_name="round6")


if __name__ == "__main__":
    main()
