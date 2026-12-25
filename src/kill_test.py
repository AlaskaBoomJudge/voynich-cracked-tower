"""Attempts to explain away the core-to-core link.

Part 1: stricter nulls on the real text. If the link vanishes once more of the
        surrounding words is held fixed, that names the channel it flows through.
Part 2: which feature of the core carries the link.

    python -I src/kill_test.py
"""
from __future__ import annotations

import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # scripts run with python -I

import cipher  # noqa: E402
import generators  # noqa: E402
import slot_order as S  # noqa: E402
import tournament  # noqa: E402

NULLS = {
    "boundary": S.cell_boundary,
    "+ position": S.cell_position,
    "+ length": S.cell_length,
    "whole tail": S.cell_tail,
    "rest of word t": S.cell_rest,
    "all but cores": S.cell_all_but_cores,
}


def gallows(w):
    return next((u.strip("ch") for u in S.sig(w, cipher.CORE) if u.strip("ch") in "ktpf" and u.strip("ch")), "-")


def bench(w):
    return next((u for u in S.sig(w, cipher.CORE) if u in ("ch", "sh")), "-")


def e_run(w):
    return next((len(u) for u in S.sig(w, cipher.CORE) if u[0] == "e"), 0)


def shape(w):
    return (gallows(w) != "-", bench(w) != "-")


def coarse(w):
    return (gallows(w), bench(w))


FEATURES = {"gallows": gallows, "bench": bench, "e-run": e_run, "shape (2 bits)": shape,
            "gallows+bench": coarse}


def texts():
    fit, held = tournament.split(tournament.rows())
    slots = tournament.layout(held)
    hp = [sl.page for sl in slots]
    out = {
        "real, held half": ([r.tokens for r in held], hp),
        "real, fit half": ([r.tokens for r in fit], [r.page for r in fit]),
        "wheel, no message": (generators.wheel_counted_pos(fit, slots, random.Random(1))[0], hp),
    }
    for name in ("cipher: core", "cipher: prefix+core"):
        out[name] = (cipher.ENTRIES[name](fit, slots, random.Random(1))[0], hp)
    return out


def main() -> None:
    tx = texts()
    results: dict = {"nulls": {}, "features": {}}

    print("Part 1. core > core link under stricter nulls: bits (z) [share of pairs swappable]")
    print(f"{'':22s}" + "".join(f"{n:>24s}" for n in NULLS))
    for name, (lines, pages) in tx.items():
        row = {}
        for n, cell in NULLS.items():
            row[n] = S.bypass(lines, pages, cell=cell)
        results["nulls"][name] = row
        print(f"{name:22s}" + "".join(f"{row[n][0]:9.3f} ({row[n][1]:3.0f}) [{row[n][2]:4.0%}] " for n in NULLS))

    print("\nPart 2. which feature of the core carries it (boundary null): bits (z)")
    print(f"{'':22s}" + "".join(f"{n:>18s}" for n in FEATURES))
    for name, (lines, pages) in tx.items():
        row = {}
        for n, fn in FEATURES.items():
            row[n] = S.bypass(lines, pages, code=fn)
        results["features"][name] = row
        print(f"{name:22s}" + "".join(f"{row[n][0]:10.3f} ({row[n][1]:3.0f}) " for n in FEATURES))

    (tournament.RESULTS / "kill_test.json").write_text(json.dumps(results, indent=1))


if __name__ == "__main__":
    main()
