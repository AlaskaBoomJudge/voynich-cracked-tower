"""Second pass of the hidden-mark search, confined to the glyph itself.

The first pass (glyph_forms.py) compared whole cut-outs. Two problems showed up:
the unsupervised split could not rediscover ch/sh or k/t, and "first line of
paragraph" glyphs differed mainly in the empty space above them. Here every
comparison uses only a box round the glyph:

  body box   the middle columns, from just above the letter tops to just below
             the baseline (keeps out the line above and the neighbours)
  tall box   the same columns, reaching higher (where a plume or a loop would be)

Search: on the main directions of variation inside the box, find the single
direction along which the pictures most clearly fall into two groups.

    python src/glyph_forms2.py
"""
from __future__ import annotations

import json
import random
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

import glyph_forms as GF  # noqa: E402

OUT = GF.OUT
COLS = (20, 52)
BODY = (32, 72)       # rows: letter tops to just under the baseline (baseline is row 60)
TALL = (14, 72)
LINED = OUT / "glyph_lined.npz"


def box(p: np.ndarray, rows) -> np.ndarray:
    v = p[:, rows[0]:rows[1], COLS[0]:COLS[1]]
    v = v - v.mean((1, 2), keepdims=True)
    v = v.reshape(len(p), -1)
    return v / (np.linalg.norm(v, axis=1, keepdims=True) + 1e-9)


def cut_share(v: np.ndarray) -> tuple[float, float]:
    """Best cut of a list of numbers into two groups: share of spread removed, and where."""
    s = np.sort(v)
    n = len(s)
    tot = ((s - s.mean()) ** 2).sum()
    c1, c2 = np.cumsum(s), np.cumsum(s ** 2)
    lo = max(8, n // 20)
    k = np.arange(lo, n - lo)
    within = (c2[k - 1] - c1[k - 1] ** 2 / k) + ((c2[-1] - c2[k - 1]) - (c1[-1] - c1[k - 1]) ** 2 / (n - k))
    j = int(within.argmin())
    return 1 - within[j] / tot, (s[k[j] - 1] + s[k[j]]) / 2


_NULL: dict[int, tuple[float, float]] = {}


def null_share(n: int, rng) -> tuple[float, float]:
    key = round(n, -1)
    if key not in _NULL:
        v = [cut_share(rng.normal(size=n))[0] for _ in range(300)]
        _NULL[key] = (float(np.mean(v)), float(np.std(v)))
    return _NULL[key]


def most_two_kinded(f: np.ndarray, rng, k: int = 12):
    """Among the k main directions of variation, the one that most clearly has two groups.
    Returns (which direction, z against a smooth single group, labels)."""
    x = f - f.mean(0)
    u, s, _ = np.linalg.svd(x, full_matrices=False)
    mu, sd = null_share(len(f), rng)
    best = (-9.0, 0, None)
    for j in range(min(k, len(s))):
        sc = u[:, j] * s[j]
        share, thr = cut_share(sc)
        z = (share - mu) / sd
        if z > best[0]:
            best = (z, j, sc > thr)
    return best[1], best[0], best[2]


def balanced(lab, truth) -> float:
    a = (lab[truth].mean() + (~lab[~truth]).mean()) / 2
    return float(max(a, 1 - a))


def main() -> None:
    big = np.load(GF.CACHE)["p"].astype(np.float32)
    meta = json.loads((OUT / "glyph_patches.json").read_text())
    rng = np.random.default_rng(0)
    prng = random.Random(0)
    idx = defaultdict(list)
    for i, m in enumerate(meta):
        idx[(m["hand"], m["g"])].append(i)
    store = dict(np.load(LINED)) if LINED.exists() else {}

    def get(hand, glyphs):
        key = hand + "|" + "+".join(glyphs)
        ii = [i for g in glyphs for i in idx[(hand, g)]]
        if key not in store:
            store[key] = GF.line_up(big[ii]).astype(np.uint8)
        return store[key].astype(np.float32), ii

    res: dict = {}
    print("Calibration: two known forms pooled, labels hidden; search confined to the glyph.")
    print(f"  {'pool':16s}{'box':>6s}{'pictures':>10s}{'direction':>11s}{'z':>7s}{'smaller group':>15s}{'matches the true forms':>24s}"
          f"{'  best any direction could do':>30s}")
    rows = []
    for hand, a, b in (("3", "ch", "sh"), ("2", "ch", "sh"), ("3", "k", "t"), ("2", "k", "t"), ("3", "l", "r"), ("3", "o", "a"), ("3", "e", "o")):
        p, ii = get(hand, (a, b))
        truth = np.array([meta[i]["g"] == b for i in ii])
        for name, rws in (("body", BODY), ("tall", TALL)):
            f = box(p, rws)
            j, z, lab = most_two_kinded(f, rng)
            # ceiling: the best the top directions could do if we knew which to look at
            x = f - f.mean(0)
            u, s, _ = np.linalg.svd(x, full_matrices=False)
            ceil = max(balanced(u[:, q] > cut_share(u[:, q])[1], truth) for q in range(12))
            res[f"calib hand {hand} {a}+{b} {name}"] = {"n": len(ii), "direction": j + 1, "z": z, "match": balanced(lab, truth), "ceiling": ceil}
            print(f"  hand {hand} {a + '+' + b:9s}{name:>6s}{len(ii):10d}{j + 1:11d}{z:7.1f}{min(lab.mean(), 1 - lab.mean()):15.0%}"
                  f"{balanced(lab, truth):24.0%}{ceil:30.0%}")
            if name == "tall":
                rows.append((f"hand {hand} {a}+{b}\nz {z:.1f}", p[~lab], p[lab]))
    GF.sheet(rows, OUT / "forms2_calibration.jpg")

    print("\nSearch: one glyph at a time, confined to the glyph. z above about 3 would be worth a look.")
    print(f"  {'glyph':10s}{'pictures':>9s}" + "".join(f"{b + ': z':>10s}{'smaller':>9s}" for b in ("body", "tall"))
          + "   tall-box split accounted for by: " + f"{'left':>6s}{'right':>7s}{'page':>7s}{'1st line':>10s}{'1st word':>10s}")
    rows = []
    for hand in ("3", "2"):
        for g in ("e", "o", "y", "a", "i", "d", "ch", "k", "l", "r", "q", "n", "t", "sh"):
            if len(idx[(hand, g)]) < 120:
                continue
            p, ii = get(hand, (g,))
            ms = [meta[i] for i in ii]
            out = [f"  hand {hand} {g:4s}{len(ii):9d}"]
            for name, rws in (("body", BODY), ("tall", TALL)):
                j, z, lab = most_two_kinded(box(p, rws), rng)
                out.append(f"{z:10.1f}{min(lab.mean(), 1 - lab.mean()):9.0%}")
                res[f"search hand {hand} {g} {name}"] = {"n": len(ii), "z": z, "minor": float(min(lab.mean(), 1 - lab.mean()))}
            ties = [GF.tie(lab, [m[k] for m in ms], prng) for k in ("left", "right", "folio", "para")]
            ties.append(GF.tie(lab, [m["word"] == 0 for m in ms], prng))
            res[f"search hand {hand} {g} tall"]["ties"] = dict(zip(("left", "right", "page", "first_line", "first_word"), ties))
            print("".join(out) + f"{'':36s}{ties[0]:6.0%}{ties[1]:7.0%}{ties[2]:7.0%}{ties[3]:10.0%}{ties[4]:10.0%}")
            rows.append((f"hand {hand} {g}\nz {z:.1f}", p[~lab], p[lab]))
    GF.sheet(rows, OUT / "forms2_search.jpg")

    print("\nMarked places, glyph body only (50% is guessing; control = random groups of the same sizes from elsewhere).")
    print(f"  {'glyph':10s}{'first line of paragraph':>26s}{'control':>9s}{'n':>6s}{'first word of line':>22s}{'control':>9s}{'n':>6s}")
    for hand in ("3", "2"):
        for g in ("e", "o", "y", "a", "i", "d", "ch", "k", "l"):
            if len(idx[(hand, g)]) < 150:
                continue
            p, ii = get(hand, (g,))
            f = box(p, BODY)
            out = [f"  hand {hand} {g:4s}"]
            for name, flag, wdt in (("first_line", np.array([meta[i]["para"] for i in ii]), 26),
                                    ("first_word", np.array([meta[i]["word"] == 0 for i in ii]), 22)):
                n = int(flag.sum())
                if n < 12:
                    out.append(f"{'too few':>{wdt}s}{'':9s}{n:6d}")
                    continue
                acc = GF.tell_apart(f[flag], f[~flag], prng)
                rest = f[~flag]
                ctl = []
                for _ in range(8):
                    perm = rng.permutation(len(rest))
                    ctl.append(GF.tell_apart(rest[perm[:n]], rest[perm[n:]], prng, reps=10))
                res[f"place hand {hand} {g} {name}"] = {"n": n, "told_apart": acc, "control": float(np.mean(ctl)), "control_sd": float(np.std(ctl))}
                out.append(f"{acc:{wdt}.0%}{np.mean(ctl):6.0%}±{np.std(ctl):3.0%}{n:5d}")
            print("".join(out))
    np.savez_compressed(LINED, **store)
    (OUT / "glyph_forms2.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
