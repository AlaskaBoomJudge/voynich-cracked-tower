"""Can a meaningless wheel with a richer link between words reproduce the
manuscript's word-to-word order in the core?

All figures: interior words only, against a shuffle of interior words within
their own line (see slot_order.lag_profile).

    python -I src/kill_generators.py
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

WHEELS = ("wheel, no message", "wheel, end carried", "wheel, tail carried", "wheel, core carried")
SEEDS = (1, 2, 3)


def tail(w):
    return S.sig(w, cipher.TAIL)


def measure(lines) -> dict[str, tuple[float, float]]:
    r = S.lag_profile(lines, lags=(1, 2))
    return {"lag 1": r[1], "lag 2": r[2], "asym lag 1": r["asym"],
            "given end": S.conditional_link(lines, S.last_unit),
            "given tail": S.conditional_link(lines, tail)}


def main() -> None:
    fit, held = tournament.split(tournament.rows())
    slots = tournament.layout(held)
    rows: dict[str, dict] = {
        "real, held half": measure([r.tokens for r in held]),
        "real, fit half": measure([r.tokens for r in fit]),
    }
    for name in WHEELS:
        runs = [measure(generators.ROUND5[name](fit, slots, random.Random(s))[0]) for s in SEEDS]
        rows[name] = {k: (sum(r[k][0] for r in runs) / len(runs), sum(r[k][1] for r in runs) / len(runs))
                      for k in runs[0]}
    rows["cipher: core"] = measure(cipher.ENTRIES["cipher: core"](fit, slots, random.Random(1))[0])

    cols = list(rows["real, held half"])
    print("core > core link: excess bits (z). Wheels are means of %d seeds." % len(SEEDS))
    print(f"{'':22s}" + "".join(f"{c:>16s}" for c in cols))
    for name, r in rows.items():
        print(f"{name:22s}" + "".join(f"{r[c][0]:9.3f} ({r[c][1]:4.0f})" for c in cols))
    (tournament.RESULTS / "kill_generators.json").write_text(json.dumps(rows, indent=1))


if __name__ == "__main__":
    main()
