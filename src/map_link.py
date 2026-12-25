"""Where in the manuscript does the word-to-word link live?

Splits the primary paragraph text by hand, section and Currier language (as
recorded in the transliteration file's page headers) and measures, per unit:

  link     lag-1 core-to-core link, interior words, within-line null (bits, z)
  link@N   the same on random subsamples of equal size, so units can be compared
  asym     how far x>y differs from y>x (bits, z)
  alt      bench-word next to gallows-word, observed / expected (z)
  same     bench next to bench or gallows next to gallows, observed / expected (z)
  grad     among adjacent gallows words with different e-counts, share where the
           e-count falls (lag 1 | lag 3), with binomial z for lag 1
  sh>G     among adjacent {sh-word, gallows-word} pairs, share with sh first

    python -I src/map_link.py
"""
from __future__ import annotations

import json
import math
import random
import statistics
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # scripts run with python -I

import cipher  # noqa: E402
import corpus  # noqa: E402
import kill_test as K  # noqa: E402
import slot_order as S  # noqa: E402
import tournament  # noqa: E402
import voynich  # noqa: E402

SECTION = {"H": "herbal", "P": "pharma", "B": "bio", "S": "stars", "T": "text"}
EQUAL_N = 1200          # interior adjacent pairs per subsample
N_SUB = 20


def shape(w: str) -> str:
    g, b = K.gallows(w) != "-", K.bench(w) != "-"
    return "X" if g and b else "G" if g else "B" if b else "N"


def interior(lines):
    return [ln[1:-1] for ln in lines if len(ln) >= 5]


def n_pairs(lines) -> int:
    return sum(len(ln) - 1 for ln in interior(lines))


def subsample(lines, target: int, rng) -> list:
    pool = [ln for ln in lines if len(ln) >= 5]
    rng.shuffle(pool)
    out, n = [], 0
    for ln in pool:
        if n >= target:
            break
        out.append(ln)
        n += len(ln) - 3
    return out


def alternation(lines, seed: int = 0, n_shuffle: int = 200):
    """Observed / expected counts of bench-gallows neighbours and same-class neighbours."""
    inner = [[shape(w) for w in ln] for ln in interior(lines)]

    def count(c):
        alt = same = 0
        for ln in c:
            for x, y in zip(ln, ln[1:]):
                if {x, y} == {"B", "G"}:
                    alt += 1
                elif x == y and x in "BG":
                    same += 1
        return alt, same

    obs = count(inner)
    rng = random.Random(seed)
    draws = [count([rng.sample(ln, len(ln)) for ln in inner]) for _ in range(n_shuffle)]
    out = []
    for j in (0, 1):
        vals = [d[j] for d in draws]
        mu, sd = statistics.mean(vals), statistics.stdev(vals)
        out.append((obs[j] / mu if mu else 0.0, (obs[j] - mu) / sd if sd else 0.0))
    return out


def direction(lines, lag: int):
    """(falls, rises) of e-count among gallows-only neighbours; (sh first, gallows first)."""
    fall = rise = sh_first = g_first = 0
    for ln in interior(lines):
        for a, b in zip(ln, ln[lag:]):
            sa, sb = shape(a), shape(b)
            if sa == "G" and sb == "G":
                ea, eb = K.e_run(a), K.e_run(b)
                fall += ea > eb
                rise += ea < eb
            if sa == "B" and sb == "G" and K.bench(a) == "sh":
                sh_first += 1
            if sa == "G" and sb == "B" and K.bench(b) == "sh":
                g_first += 1
    return fall, rise, sh_first, g_first


def share(a: int, b: int) -> tuple[float, float]:
    n = a + b
    return (a / n, (a - b) / math.sqrt(n)) if n else (0.0, 0.0)


def measure(lines) -> dict:
    lp = S.lag_profile(lines, lags=(1, 2))
    rng = random.Random(0)
    subs = [S.lag_profile(subsample(lines, EQUAL_N, rng), lags=(1,), n_shuffle=40)[1][0] for _ in range(N_SUB)]
    alt, same = alternation(lines)
    f1, r1, s1, g1 = direction(lines, 1)
    f3, r3, s3, g3 = direction(lines, 3)
    return {
        "pairs": n_pairs(lines),
        "link": lp[1], "lag2": lp[2], "asym": lp["asym"],
        "link_equal_n": (statistics.mean(subs), statistics.stdev(subs)),
        "alt": alt, "same": same,
        "grad": share(f1, r1), "grad_lag3": share(f3, r3), "grad_n": f1 + r1,
        "sh_first": share(s1, g1), "sh_first_lag3": share(s3, g3), "sh_n": s1 + g1,
    }


def units() -> dict[str, list[list[str]]]:
    by: dict[tuple, list] = {}
    for ln in corpus.primary_lines():
        toks = [w for w in ln.tokens if voynich.is_clean(w)]
        if toks:
            by.setdefault((ln.section, ln.language, ln.hand), []).append(toks)

    def pick(pred):
        return [ln for k, v in by.items() if pred(*k) for ln in v]

    out = {
        "whole text": pick(lambda s, l, h: True),
        "language A": pick(lambda s, l, h: l == "A"),
        "language B": pick(lambda s, l, h: l == "B"),
        "hand 1": pick(lambda s, l, h: h == "1"),
        "hand 2": pick(lambda s, l, h: h == "2"),
        "hand 3": pick(lambda s, l, h: h == "3"),
    }
    for (s, l, h), v in sorted(by.items(), key=lambda kv: -len(kv[1])):
        if s in SECTION and n_pairs(v) >= 1200:
            out[f"{SECTION[s]} {l}, hand {h}"] = v
    return out


def main() -> None:
    res = {}
    print(f"{'':20s}{'pairs':>6s}{'link (z)':>13s}{'link@N':>14s}{'lag 2':>8s}{'asym (z)':>13s}"
          f"{'alt (z)':>12s}{'same (z)':>12s}{'grad l1|l3 (z)':>19s}{'sh>G l1|l3 (z)':>19s}")
    for name, lines in units().items():
        m = measure(lines)
        res[name] = m
        print(f"{name:20s}{m['pairs']:6d}"
              f"{m['link'][0]:8.3f} ({m['link'][1]:2.0f})"
              f"{m['link_equal_n'][0]:8.3f}±{m['link_equal_n'][1]:.3f}"
              f"{m['lag2'][0]:8.3f}"
              f"{m['asym'][0]:8.3f} ({m['asym'][1]:2.0f})"
              f"{m['alt'][0]:7.2f} ({m['alt'][1]:2.0f})"
              f"{m['same'][0]:7.2f} ({m['same'][1]:2.0f})"
              f"{m['grad'][0]:7.2f}|{m['grad_lag3'][0]:.2f} ({m['grad'][1]:2.0f})"
              f"{m['sh_first'][0]:7.2f}|{m['sh_first_lag3'][0]:.2f} ({m['sh_first'][1]:2.0f})")
    (tournament.RESULTS / "map_link.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
