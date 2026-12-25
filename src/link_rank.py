"""How many independent rules would it take to describe the word-to-word link?

Builds the table of (core of word t, core of word t+1) for the 30 commonest
cores, interior words only, and takes its standardised departure from chance
(chance = interior words shuffled within their line). The singular values of
that table say how the departure splits into independent patterns. A pattern
counts as real if its singular value beats the largest one seen in 95% of
shuffled texts.

A single habit gives one real pattern. A message spelled through an arbitrary
key gives many.

    python -I src/link_rank.py
"""
from __future__ import annotations

import json
import math
import random
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # scripts run with python -I

import cipher  # noqa: E402
import generators  # noqa: E402
import habit_rule  # noqa: E402
import slot_order as S  # noqa: E402
import tournament  # noqa: E402

K = 30
N_NULL = 60


def singular_values(mat: list[list[float]], n: int = 10) -> list[float]:
    """Top singular values by power iteration with deflation (stdlib only)."""
    k = len(mat)
    a = [[sum(mat[r][i] * mat[r][j] for r in range(k)) for j in range(k)] for i in range(k)]  # M^T M
    rng = random.Random(0)
    out = []
    for _ in range(n):
        v = [rng.random() for _ in range(k)]
        lam = 0.0
        for _ in range(300):
            w = [sum(a[i][j] * v[j] for j in range(k)) for i in range(k)]
            norm = math.sqrt(sum(x * x for x in w))
            if norm < 1e-12:
                break
            v = [x / norm for x in w]
            lam = norm
        out.append(math.sqrt(max(lam, 0.0)))
        for i in range(k):
            for j in range(k):
                a[i][j] -= lam * v[i] * v[j]
    return out


def analyse(lines, seed: int = 0) -> dict:
    code = S.capped(lines, lambda w: S.sig(w, cipher.CORE), K)
    inner = [[code(w) for w in ln[1:-1]] for ln in lines if len(ln) >= 5]
    cats = [c for c, _ in Counter(x for ln in inner for x in ln if x != "other").most_common(K)]
    idx = {c: i for i, c in enumerate(cats)}

    def table(c):
        t = [[0.0] * len(cats) for _ in cats]
        for ln in c:
            for x, y in zip(ln, ln[1:]):
                if x in idx and y in idx:
                    t[idx[x]][idx[y]] += 1
        return t

    rng = random.Random(seed)
    shuffled = [table([rng.sample(ln, len(ln)) for ln in inner]) for _ in range(N_NULL)]
    k = len(cats)
    exp = [[sum(s[i][j] for s in shuffled) / N_NULL for j in range(k)] for i in range(k)]

    def resid(t):
        return [[(t[i][j] - exp[i][j]) / math.sqrt(exp[i][j] + 0.5) for j in range(k)] for i in range(k)]

    rmat = resid(table(inner))
    real = singular_values(rmat)
    # leading pattern: which cores of word t (u) go with which cores of word t+1 (v)
    v = [1.0] * k
    for _ in range(300):
        u = [sum(rmat[i][j] * v[j] for j in range(k)) for i in range(k)]
        w = [sum(rmat[i][j] * u[i] for i in range(k)) for j in range(k)]
        norm = math.sqrt(sum(x * x for x in w))
        v = [x / norm for x in w]
    u = [sum(rmat[i][j] * v[j] for j in range(k)) for i in range(k)]
    un = math.sqrt(sum(x * x for x in u))
    u = [x / un for x in u]
    name = lambda c: "".join(c) or "-"  # noqa: E731
    lead = {"word_t": sorted(((round(x, 2), name(c)) for x, c in zip(u, cats)), reverse=True),
            "word_t1": sorted(((round(x, 2), name(c)) for x, c in zip(v, cats)), reverse=True)}
    null_top = sorted(singular_values(resid(s), 1)[0] for s in shuffled)
    cut = null_top[int(0.95 * N_NULL) - 1]
    total = sum(x * x for row in resid(table(inner)) for x in row)
    null_total = sum(sum(x * x for row in resid(s) for x in row) for s in shuffled) / N_NULL
    return {
        "singular_values": real, "null_95": cut,
        "real_patterns": sum(v > cut for v in real),
        "excess_chi2": total - null_total,
        "share_top1": real[0] ** 2 / total, "share_top3": sum(x * x for x in real[:3]) / total,
        "top1_sq": real[0] ** 2, "leading_pattern": lead,
    }


def main() -> None:
    fit, held = tournament.split(tournament.rows())
    slots = tournament.layout(held)
    texts = {
        "real, held half": [r.tokens for r in held],
        "real, fit half": [r.tokens for r in fit],
        "wheel, no rule": generators.wheel_counted_pos(fit, slots, random.Random(1))[0],
        "wheel + switch rule": habit_rule.make_rule("switch", 0.3)(fit, slots, random.Random(1))[0],
        "cipher: core, Latin": cipher.ENTRIES["cipher: core"](fit, slots, random.Random(1))[0],
        "cipher: core, random": cipher.ENTRIES["cipher: core, random"](fit, slots, random.Random(1))[0],
    }
    res = {}
    print(f"{'':24s}{'real patterns':>14s}{'noise cut':>11s}   largest singular values")
    for name, lines in texts.items():
        r = analyse(lines)
        res[name] = r
        print(f"{name:24s}{r['real_patterns']:14d}{r['null_95']:11.2f}   "
              + " ".join(f"{v:5.2f}" for v in r["singular_values"][:8]))
    print("\nleading pattern in the real text (loadings; same sign on both sides = favoured neighbours)")
    for half in ("real, held half", "real, fit half"):
        lp = res[half]["leading_pattern"]
        for side in ("word_t", "word_t1"):
            top = "  ".join(f"{c} {x:+.2f}" for x, c in lp[side][:6])
            bot = "  ".join(f"{c} {x:+.2f}" for x, c in lp[side][-6:])
            print(f"  {half:16s} {side:8s} + {top}   |   - {bot}")
    print("\nexcess chi-square over shuffled text, and the leading pattern's square")
    for name, r in res.items():
        print(f"  {name:24s} excess {r['excess_chi2']:7.0f}   leading {r['top1_sq']:6.0f}")
    (tournament.RESULTS / "link_rank.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
