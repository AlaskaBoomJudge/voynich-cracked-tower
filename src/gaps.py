"""Are the spaces between words a hidden channel?

A message could be carried by making some spaces wide and others narrow. Using the
words tied to the transliteration (results/ink/aligned.json), this takes every
space between two neighbouring matched words and asks:

  1. How much of its width is accounted for by the line it is on (lines are
     stretched or squeezed as a whole) and by the two glyphs either side of it?
  2. Do the leftover widths come in two kinds (wide and narrow), as a deliberate
     mark would, or in one smooth spread?
  3. Is the sequence of leftover widths along a line ordered in any way?

    python src/gaps.py
"""
from __future__ import annotations

import json
import random
import re
import sys
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

import ink  # noqa: E402

OUT = ink.OUT
_G = re.compile(r"c[ktpf]h|[cs]h|.")


def load():
    aligned = json.loads((OUT / "aligned.json").read_text())
    pitch = {f.stem: json.loads(f.read_text()).get("pitch") for f in OUT.glob("f*.json")}
    rows = []                                   # (line id, order in line, gap in line spacings, last glyph, first glyph, hand)
    for li, ln in enumerate(aligned):
        p = pitch.get(ln["folio"])
        if not p:
            continue
        ws = sorted(ln["words"], key=lambda w: w["x0"])
        k = 0
        for a, b in zip(ws, ws[1:]):
            if b["index"] != a["index"] + 1 or a["fit"] > 0.25 or b["fit"] > 0.25:
                continue
            g = (b["x0"] - a["x1"]) / p
            if not 0 < g < 1.2:
                continue
            rows.append((li, k, g, _G.findall(a["text"])[-1], _G.findall(b["text"])[0], "3" if ln["folio"].startswith("f10") else "2", p))
            k += 1
    return rows


def two_kinds(x: np.ndarray, rng: np.random.Generator) -> tuple[float, float]:
    """Share of spread removed by the best cut into two groups, and z against a smooth
    one-kind spread with the same skew (a log-normal fitted to the values)."""
    def best_cut(v):
        v = np.sort(v)
        tot = ((v - v.mean()) ** 2).sum()
        c1, c2 = np.cumsum(v), np.cumsum(v ** 2)
        n = len(v)
        k = np.arange(10, n - 10)
        left = c2[k - 1] - c1[k - 1] ** 2 / k
        right = (c2[-1] - c2[k - 1]) - (c1[-1] - c1[k - 1]) ** 2 / (n - k)
        return 1 - (left + right).min() / tot
    obs = best_cut(x)
    shift = x.min() - 0.05
    lg = np.log(x - shift)
    null = [best_cut(np.exp(rng.normal(lg.mean(), lg.std(), len(x))) + shift) for _ in range(200)]
    return obs, (obs - np.mean(null)) / np.std(null)


def main() -> None:
    rows = load()
    rng = np.random.default_rng(0)
    prng = random.Random(0)
    res = {}
    for hand in ("3", "2"):
        rs = [r for r in rows if r[5] == hand]
        if len(rs) < 150:
            continue
        g = np.array([r[2] for r in rs])
        px = float(np.mean([r[6] for r in rs]))
        line = np.array([r[0] for r in rs])
        print(f"\nScribe {hand}: {len(rs)} spaces on {len(set(line))} lines. Line spacing about {px:.0f} px.")
        print(f"  width: median {np.median(g):.2f} of a line spacing ({np.median(g) * px:.0f} px), spread (sd) {g.std():.2f} ({g.std() * px:.0f} px)")
        # 1. line effect, then the glyphs either side
        resid = g.copy()
        for l in set(line):
            m = line == l
            if m.sum() >= 3:
                resid[m] -= g[m].mean()
            else:
                resid[m] = np.nan
        ok = ~np.isnan(resid)
        rs2 = [r for r, o in zip(rs, ok) if o]
        y = resid[ok]
        v_line = 1 - y.var() / g[ok].var()
        cl, cf = Counter(r[3] for r in rs2), Counter(r[4] for r in rs2)
        la = [r[3] if cl[r[3]] >= 10 else "other" for r in rs2]
        fi = [r[4] if cf[r[4]] >= 10 else "other" for r in rs2]
        cols = sorted(set("L" + a for a in la)) + sorted(set("F" + b for b in fi))
        ci = {c: k for k, c in enumerate(cols)}
        x = np.zeros((len(y), len(cols)))
        for k, (a, b) in enumerate(zip(la, fi)):
            x[k, ci["L" + a]] = 1
            x[k, ci["F" + b]] = 1
        beta = np.linalg.lstsq(x.T @ x + 0.5 * np.eye(len(cols)), x.T @ y, rcond=None)[0]
        left = y - x @ beta
        v_gl = 1 - left.var() / y.var()
        print(f"  accounted for by the line as a whole: {v_line:.0%} of the variation; by the two glyphs either side: {v_gl:.0%} of the rest")
        eff = sorted(((beta[ci[c]] * px, c) for c in cols), reverse=True)
        print("  widest after / before: " + ", ".join(f"{'after' if c[0] == 'L' else 'before'} {c[1:]} {e:+.0f}px" for e, c in eff[:4])
              + "   narrowest: " + ", ".join(f"{'after' if c[0] == 'L' else 'before'} {c[1:]} {e:+.0f}px" for e, c in eff[-4:]))
        print(f"  leftover spread: {left.std() * px:.1f} px")
        # 2. two kinds?
        for name, vals in (("as measured", g), ("leftover", left)):
            share, z = two_kinds(vals, rng)
            print(f"  two kinds of space ({name}): best cut removes {share:.0%} of the spread; z against one smooth kind {z:+.1f}")
            res[f"hand {hand} two kinds {name}"] = {"share": share, "z": z}
        hist, edges = np.histogram(left * px, bins=14)
        print("  leftover widths (px): " + "  ".join(f"{(a + b) / 2:+.0f}:{h}" for h, a, b in zip(hist, edges, edges[1:])))
        # 3. order along the line
        lid = np.array([r[0] for r in rs2])
        order = np.array([r[1] for r in rs2])

        def lag_corr(vals, lag):
            a, b = [], []
            for l in set(lid):
                ix = np.where(lid == l)[0]
                ix = ix[np.argsort(order[ix])]
                for i, j in zip(ix, ix[lag:]):
                    if order[j] - order[i] == lag:
                        a.append(vals[i])
                        b.append(vals[j])
            return float(np.corrcoef(a, b)[0, 1]) if len(a) > 20 else float("nan"), len(a)

        for lag in (1, 2):
            obs, n = lag_corr(left, lag)
            null = []
            for _ in range(200):
                sh = left.copy()
                for l in set(lid):
                    ix = np.where(lid == l)[0]
                    sh[ix] = sh[rng.permutation(ix)]
                null.append(lag_corr(sh, lag)[0])
            z = (obs - np.mean(null)) / np.std(null)
            print(f"  neighbouring spaces, {lag} apart: correlation {obs:+.3f} (shuffled within the line {np.mean(null):+.3f}), z {z:+.1f}, {n} pairs")
            res[f"hand {hand} lag {lag}"] = {"corr": obs, "null": float(np.mean(null)), "z": float(z), "n": n}
        res[f"hand {hand}"] = {"n": len(rs), "median": float(np.median(g)), "sd": float(g.std()), "line_share": float(v_line),
                               "glyph_share": float(v_gl), "leftover_px": float(left.std() * px)}
    (OUT / "gaps.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
