"""Ink sequence tests on the measured pages (results/ink/f*.json from ink.py).

A quill is dipped, writes darker, and fades until the next dip. If the text was
written straight through in reading order, word-to-word ink density should fall
gently and jump up now and then. If some words were written in a separate pass,
they would sit out of that sequence: dark or pale words isolated between
neighbours that carry on smoothly without them.

    python src/ink_tests.py
"""
from __future__ import annotations

import json
import random
import statistics
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
INK = ROOT / "results" / "ink"


def load() -> list[dict]:
    pages = []
    for f in sorted(INK.glob("f1*.json")):
        if f.stem == "aligned":
            continue
        res = json.loads(f.read_text())
        lines = [ln for ln in res["lines"] if len(ln["words"]) >= 6]
        pages.append({"folio": res["folio"], "side": res["folio"][-1], "pitch": res["pitch"], "lines": lines})
    return pages


def main() -> None:
    pages = load()
    n_lines = sum(len(p["lines"]) for p in pages)
    n_words = sum(len(ln["words"]) for p in pages for ln in p["lines"])
    print(f"{len(pages)} pages, {n_lines} lines, {n_words} words")
    res: dict = {}

    # 1. is page shading gone? density against the line's average, by place in line and page side
    print("\n1. Shading check: density minus line average (x1000), by place in the line")
    print(f"  {'':8s}{'first':>8s}{'second':>8s}{'third':>8s}{'middle':>8s}{'3rd last':>9s}{'2nd last':>9s}{'last':>8s}")
    for side in "rv":
        rows = {k: [] for k in range(7)}
        for p in pages:
            if p["side"] != side:
                continue
            for ln in p["lines"]:
                d = [w["density"] for w in ln["words"]]
                m = statistics.mean(d)
                n = len(d)
                for k, idx in enumerate((0, 1, 2, n // 2, n - 3, n - 2, n - 1)):
                    rows[k].append(d[idx] - m)
        res[f"shading {side}"] = [statistics.mean(v) for v in rows.values()]
        print(f"  {'recto' if side == 'r' else 'verso':8s}" + "".join(
            f"{1000 * statistics.mean(v):8.0f}" if k not in (4, 5) else f"{1000 * statistics.mean(v):9.0f}" for k, v in rows.items()))

    # interior words only from here on (drop two at each end of every line)
    seqs = []
    for p in pages:
        for ln in p["lines"]:
            d = [w["density"] for w in ln["words"]][2:-2]
            px = [w["ink_px"] for w in ln["words"]][2:-2]
            if len(d) >= 4:
                seqs.append((d, px))
    steps = np.array([b - a for d, _ in seqs for a, b in zip(d, d[1:])])
    sd = float(np.std(steps))
    pairs = [(a, b) for d, _ in seqs for a, b in zip(d, d[1:])]
    lag1 = float(np.corrcoef([a for a, _ in pairs], [b for _, b in pairs])[0, 1])
    s_pairs = [(b - a, c - b) for d, _ in seqs for a, b, c in zip(d, d[1:], d[2:])]
    step_ac = float(np.corrcoef([a for a, _ in s_pairs], [b for _, b in s_pairs])[0, 1])
    skew = float(((steps - steps.mean()) ** 3).mean() / sd ** 3)
    # the same after shuffling words within each line: what measurement scatter alone gives
    rng = random.Random(0)
    sh_lag, sh_ac = [], []
    for _ in range(200):
        sp, pp = [], []
        for d, _ in seqs:
            e = rng.sample(d, len(d))
            pp += list(zip(e, e[1:]))
            sp += [(b - a, c - b) for a, b, c in zip(e, e[1:], e[2:])]
        sh_lag.append(np.corrcoef([a for a, _ in pp], [b for _, b in pp])[0, 1])
        sh_ac.append(np.corrcoef([a for a, _ in sp], [b for _, b in sp])[0, 1])
    print("\n2. Is there an ink sequence along the line? (interior words)")
    print(f"  neighbouring words alike: correlation {lag1:.3f}   shuffled within line: {np.mean(sh_lag):.3f} ± {np.std(sh_lag):.3f}")
    print(f"  step-to-step correlation: {step_ac:.3f}   shuffled: {np.mean(sh_ac):.3f} ± {np.std(sh_ac):.3f}   (scatter alone gives -0.5)")
    print(f"  step size sd {sd:.4f}; skew of steps {skew:+.2f} (gentle fades with sudden re-dips give a positive skew)")
    res["sequence"] = {"lag1": lag1, "lag1_shuffled": float(np.mean(sh_lag)), "lag1_shuffled_sd": float(np.std(sh_lag)),
                       "step_ac": step_ac, "step_ac_shuffled": float(np.mean(sh_ac)), "step_sd": sd, "skew": skew}

    # 3. fades and re-dips
    T = 1.5 * sd
    ups, downs = int((steps >= T).sum()), int((steps <= -T).sum())
    print(f"\n3. Big jumps between neighbouring words (more than {T:.3f}): darker {ups}, paler {downs}, of {len(steps)} steps")
    after_up = [c - b for d, _ in seqs for a, b, c in zip(d, d[1:], d[2:]) if b - a >= T]
    after_dn = [c - b for d, _ in seqs for a, b, c in zip(d, d[1:], d[2:]) if b - a <= -T]
    print(f"  step after a jump darker: {np.mean(after_up):+.4f} (n {len(after_up)})   after a jump paler: {np.mean(after_dn):+.4f} (n {len(after_dn)})")
    res["jumps"] = {"T": T, "darker": ups, "paler": downs, "after_darker": float(np.mean(after_up)), "after_paler": float(np.mean(after_dn))}

    # 4. words out of sequence: darker (or paler) than BOTH neighbours by T while the neighbours agree
    def isolated(seq_list):
        dark = pale = total = 0
        for d in seq_list:
            for a, b, c in zip(d, d[1:], d[2:]):
                total += 1
                if abs(a - c) < T / 2:
                    dark += b - max(a, c) >= T
                    pale += min(a, c) - b >= T
        return dark, pale, total
    dark, pale, total = isolated([d for d, _ in seqs])
    sim = [isolated([rng.sample(d, len(d)) for d, _ in seqs]) for _ in range(200)]
    sd_, sp_ = [s[0] for s in sim], [s[1] for s in sim]
    print("\n4. Words out of sequence (stand out from both neighbours, which agree with each other)")
    print(f"  isolated dark: {dark} of {total}   shuffled within line: {np.mean(sd_):.1f} ± {np.std(sd_):.1f}")
    print(f"  isolated pale: {pale} of {total}   shuffled within line: {np.mean(sp_):.1f} ± {np.std(sp_):.1f}")
    res["isolated"] = {"dark": dark, "pale": pale, "total": total, "dark_shuffled": float(np.mean(sd_)),
                       "dark_shuffled_sd": float(np.std(sd_)), "pale_shuffled": float(np.mean(sp_)), "pale_shuffled_sd": float(np.std(sp_))}

    # 5. is measurement scatter tied to word size? (small words are noisier and can fake outliers)
    dev, size = [], []
    for d, px in seqs:
        for a, b, c, n in zip(d, d[1:], d[2:], px[1:]):
            dev.append(abs(b - (a + c) / 2)); size.append(n)
    dev, size = np.array(dev), np.array(size)
    q = np.percentile(size, [33, 67])
    print("\n5. How far a word sits from the average of its neighbours, by word size")
    for name, mask in (("small", size <= q[0]), ("medium", (size > q[0]) & (size <= q[1])), ("large", size > q[1])):
        print(f"  {name:7s} words: {dev[mask].mean():.4f}")
    res["scatter_by_size"] = {"small": float(dev[size <= q[0]].mean()), "large": float(dev[size > q[1]].mean())}

    # 6. the opening third of a word against the rest, first word of the line vs later words
    print("\n6. Opening third of a word minus the rest of it (x1000)")
    for side in "rv":
        first, later = [], []
        for p in pages:
            if p["side"] != side:
                continue
            for ln in p["lines"]:
                for k, w in enumerate(ln["words"]):
                    if w["open"] is not None and w["rest"] is not None:
                        (first if k == 0 else later if 2 <= k < len(ln["words"]) - 2 else []).append(w["open"] - w["rest"])
        print(f"  {'recto' if side == 'r' else 'verso'}: first word of line {1000 * np.mean(first):+.0f} ± {1000 * np.std(first) / np.sqrt(len(first)):.0f} (n {len(first)})"
              f"   mid-line words {1000 * np.mean(later):+.0f} ± {1000 * np.std(later) / np.sqrt(len(later)):.0f} (n {len(later)})")
        res[f"opening {side}"] = {"first": float(np.mean(first)), "later": float(np.mean(later))}

    # 7. line breaks: is the first word of a line darker than the last word of the line before?
    brk = []
    for p in pages:
        for a, b in zip(p["lines"], p["lines"][1:]):
            if 0.7 * p["pitch"] < b["y"] - a["y"] < 1.4 * p["pitch"]:
                brk.append(b["words"][2]["density"] - a["words"][-3]["density"])     # third word vs third-last, clear of the edges
    print(f"\n7. Across a line break (third word of the new line minus third-last of the old): {np.mean(brk):+.4f} ± {np.std(brk) / np.sqrt(len(brk)):.4f} (n {len(brk)})")
    res["line_break"] = float(np.mean(brk))
    # 8. how many stand-out words would measurement scatter alone produce?
    #    Scatter is estimated inside words: the opening third and the remaining two thirds of a
    #    word were written within a second of each other, so their difference is mostly scatter.
    diffs = np.array([w["open"] - w["rest"] for p in pages for ln in p["lines"] for w in ln["words"][2:-2]
                      if w["open"] is not None and w["rest"] is not None])
    sigma = float(np.std(diffs) / np.sqrt(3 + 1.5))        # scatter of a whole-word reading
    nrng = np.random.default_rng(0)
    floor = []
    for _ in range(300):
        e = nrng.normal(0, sigma, (total, 3))
        agree = np.abs(e[:, 0] - e[:, 2]) < T / 2
        floor.append(int((agree & (e[:, 1] - np.maximum(e[:, 0], e[:, 2]) >= T)).sum()))
    print()
    print(f"8. Measurement scatter of one word's reading: {sigma:.4f} (a re-dip step is {T:.3f} or more)")
    print(f"  stand-out words expected from scatter alone, if the true ink were perfectly smooth: "
          f"{np.mean(floor):.1f} ± {np.std(floor):.1f} dark and the same pale; seen {dark} dark, {pale} pale")
    res["scatter_floor"] = {"sigma": sigma, "expected_each": float(np.mean(floor)), "sd": float(np.std(floor))}

    # 9. are the stand-out words also out of line, squeezed, or just small?
    rows = []
    for p in pages:
        for ln in p["lines"]:
            ws = ln["words"][2:-2]
            for a, b, c in zip(ws, ws[1:], ws[2:]):
                da, db, dc = a["density"], b["density"], c["density"]
                kind = "other"
                if abs(da - dc) < T / 2:
                    kind = "dark" if db - max(da, dc) >= T else "pale" if min(da, dc) - db >= T else "other"
                rows.append((kind, b["ink_px"], abs(b["height"] - (a["height"] + c["height"]) / 2),
                             b["x0"] - a["x1"], c["x0"] - b["x1"], b["x1"] - b["x0"]))
    print()
    print("9. Stand-out words compared with the rest (medians)")
    print(f"  {'':10s}{'n':>6s}{'ink pixels':>12s}{'off the line (px)':>19s}{'gap before':>12s}{'gap after':>11s}{'width':>8s}")
    for kind in ("dark", "pale", "other"):
        sel = [r for r in rows if r[0] == kind]
        if sel:
            m = [float(np.median([r[k] for r in sel])) for k in range(1, 6)]
            res[f"standout {kind}"] = {"n": len(sel), "ink_px": m[0], "off_line": m[1], "gap_before": m[2], "gap_after": m[3], "width": m[4]}
            print(f"  {kind:10s}{len(sel):6d}{m[0]:12.0f}{m[1]:19.2f}{m[2]:12.0f}{m[3]:11.0f}{m[4]:8.0f}")
    (INK / "tests.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
