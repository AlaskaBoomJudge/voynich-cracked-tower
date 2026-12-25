"""Option C sensitivity: how strong would a word-drawing link have to be for the
largest-|z| test to find it at p < 0.01?

Takes the real frozen codes, and in the A / hand 1 stratum rewrites one binary
drawing feature so that it follows one word with a chosen fidelity: the feature
is present on that share of pages carrying the word, and on the feature's real
base rate elsewhere. Reports how often the test fires.

    python -I src/option_c_power.py
"""
from __future__ import annotations

import json
import random
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # scripts run with python -I

import option_c_test as T  # noqa: E402

REPS = 12
N_NULL = 150
PLANT = {"root": ("fibrous", "thick"), "leaf_shape": ("lobed", "entire"), "blue_paint": ("yes", "no")}


def main() -> None:
    pages = T.load_pages()
    codes = T.load_codes(T.OUT / "codes_frozen_2026-11-19.csv")
    toks = T.page_tokens()
    names = [p["page"] for p in pages]
    words = [set(toks[n]) for n in names]
    a_pages = [p["page"] for p in pages if (p["language"], p["hand"]) == ("A", "1")]
    freq = Counter(w for n in a_pages for w in set(toks[n]))
    rng = random.Random(3)
    orders = {"permute": T.null_orders(pages, "permute", N_NULL, rng)}
    out = {}
    print(f"{'word on N pages':>16s}{'fidelity':>10s}{'detected at p<0.01':>20s}{'median z of planted pair':>26s}")
    for span, lo, hi in (("8-12", 8, 12), ("15-25", 15, 25)):
        pool = [w for w, c in freq.items() if lo <= c <= hi]
        for fidelity in (0.5, 0.6, 0.7, 0.8, 0.9):
            found, zs = 0, []
            for _ in range(REPS):
                word = rng.choice(pool)
                feat = rng.choice(list(PLANT))
                yes, no = PLANT[feat]
                base = sum(codes[n][feat] == yes for n in a_pages) / len(a_pages)
                planted = {n: dict(c) for n, c in codes.items()}
                for n in a_pages:
                    p = fidelity if word in toks[n] else base
                    planted[n][feat] = yes if rng.random() < p else no
                r = T.p2(pages, planted, words, orders)
                found += r["p_max_permute"] < 0.01
                z = next((abs(t[0]) for t in r["top"] if t[2] == word), 0.0)
                zs.append(z)
            zs.sort()
            out[f"{span}/{fidelity}"] = {"detected": found / REPS, "median_z": zs[len(zs) // 2]}
            print(f"{span:>16s}{fidelity:10.1f}{found / REPS:20.0%}{zs[len(zs) // 2]:26.2f}")
    (T.OUT / "power.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
