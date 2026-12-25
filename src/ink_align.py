"""Tie measured words on a page image to transliterated words.

Two passes.
  1. Strict: a line is accepted only if image and transliteration agree on the
     number of words and the measured widths track the expected ones (r >= 0.85).
     These few sure lines are used to learn how wide each glyph is in pixels.
  2. Tolerant: with those glyph widths, each image line is laid against each
     nearby text line, allowing the image to have merged two words or split one.
     A line is accepted when most of its words pair off one-to-one with a close
     width match; only those one-to-one pairs are kept.

    python src/ink_align.py        # writes results/ink/aligned.json and prints a check
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

import voynich  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
INK = ROOT / "results" / "ink"
_G = re.compile(r"c[ktpf]h|[cs]h|.")
ROUGH = {"i": 0.55, "n": 0.8, "e": 0.75, "c": 0.8, "h": 0.8, "l": 0.85, "r": 0.85, "k": 1.3, "t": 1.3,
         "p": 1.35, "f": 1.35, "m": 1.25, "q": 0.9}


def rough(word: str) -> float:
    return sum(ROUGH.get(g, 1.0) for g in word)


def strict_lines(pages: dict, txt: dict) -> list[tuple[str, float]]:
    """(word text, measured width) from lines that agree in count and width profile."""
    out = []
    for folio, res in pages.items():
        tl = txt.get(folio, [])
        for i, ln in enumerate(res["lines"]):
            widths = np.array([w["x1"] - w["x0"] for w in ln["words"]], dtype=float)
            best = (0.85, None)
            for j in range(max(0, i - 8), min(len(tl), i + 9)):
                for flag in (True, False):
                    words = tl[j].words(flag)
                    if len(words) == len(widths) >= 5:
                        r = np.corrcoef(widths, [rough(w) for w in words])[0, 1]
                        if r > best[0]:
                            best = (r, words)
            if best[1]:
                out += list(zip(best[1], widths))
    return out


def learn_widths(samples: list[tuple[str, float]]) -> dict[str, float]:
    """Least-squares pixel width of each glyph from sure word matches."""
    glyphs = sorted({g for w, _ in samples for g in _G.findall(w)})
    idx = {g: k for k, g in enumerate(glyphs)}
    a = np.zeros((len(samples), len(glyphs)))
    for r, (w, _) in enumerate(samples):
        for g in _G.findall(w):
            a[r, idx[g]] += 1
    y = np.array([px for _, px in samples])
    # ridge toward the average width keeps rare glyphs sensible
    mean = y.sum() / a.sum()
    lam = 3.0
    sol = np.linalg.solve(a.T @ a + lam * np.eye(len(glyphs)), a.T @ y + lam * mean)
    return {g: float(max(sol[k], 0.3 * mean)) for g, k in idx.items()}


def width_of(word: str, gw: dict, default: float) -> float:
    return sum(gw.get(g, default) for g in _G.findall(word))


def lay(img_words: list[dict], words: list[str], gw: dict, default: float, gap: float):
    """Best monotone pairing of image words with text words. Returns (cost per text word, pairs)."""
    w = [m["x1"] - m["x0"] for m in img_words]
    g = [b["x0"] - a["x1"] for a, b in zip(img_words, img_words[1:])]
    e = [width_of(t, gw, default) for t in words]
    n, m = len(w), len(e)
    INF = 1e9
    cost = np.full((n + 1, m + 1), INF)
    back = {}
    cost[0, 0] = 0.0
    for i in range(n + 1):
        for j in range(m + 1):
            c = cost[i, j]
            if c >= INF:
                continue
            steps = []
            if i < n and j < m:
                steps.append((i + 1, j + 1, abs(w[i] - e[j]) / e[j], "one"))
            if i < n and j + 1 < m:                                     # image merged two words
                tot = e[j] + gap + e[j + 1]
                steps.append((i + 1, j + 2, abs(w[i] - tot) / tot + 0.35, "merge"))
            if i + 1 < n and j < m:                                     # image split one word
                tot = w[i] + g[i] + w[i + 1]
                steps.append((i + 2, j + 1, abs(tot - e[j]) / e[j] + 0.35, "split"))
            if i < n:
                steps.append((i + 1, j, 0.9, "skip image"))
            if j < m:
                steps.append((i, j + 1, 0.9, "skip text"))
            for ni, nj, add, kind in steps:
                if c + add < cost[ni, nj]:
                    cost[ni, nj] = c + add
                    back[(ni, nj)] = (i, j, kind, add)
    pairs, i, j = [], n, m
    while (i, j) != (0, 0):
        pi, pj, kind, add = back[(i, j)]
        if kind == "one" and add < 0.3:
            pairs.append((pi, pj, add))
        i, j = pi, pj
    return cost[n, m] / max(m, 1), pairs[::-1]


def main() -> None:
    txt: dict[str, list[voynich.Line]] = {}
    for ln in voynich.load():
        if ln.kind == "P":
            txt.setdefault(ln.page, []).append(ln)
    pages = {}
    for f in sorted(INK.glob("f*.json")):
        res = json.loads(f.read_text())
        if "lines" in res:
            res["lines"] = [ln for ln in res["lines"] if len(ln["words"]) >= 4]
            pages[res["folio"]] = res
    # pass 1
    samples = strict_lines(pages, txt)
    print(f"strict pass: {len(samples)} sure words")
    by_scale: dict[str, list] = {}
    out = []
    for folio, res in pages.items():
        # glyph widths scale with the image; learn them per image size class
        key = "full" if res["size"][0] > 2000 else "half"
        by_scale.setdefault(key, [])
    gw_full = learn_widths(samples)
    default = float(np.mean(list(gw_full.values())))
    gaps = [b["x0"] - a["x1"] for res in pages.values() for ln in res["lines"] for a, b in zip(ln["words"], ln["words"][1:])]
    gap = float(np.median(gaps))
    print("glyph widths (px): " + "  ".join(f"{g} {v:.0f}" for g, v in sorted(gw_full.items(), key=lambda kv: -kv[1])[:14])
          + f"   word gap {gap:.0f}")
    # pass 2
    for folio, res in pages.items():
        tl = [ln for ln in txt.get(folio, []) if len(ln.words(False)) >= 3]
        img = res["lines"]
        n, m = len(img), len(tl)
        score = np.full((n, m), -1.0)
        keep = {}
        for i in range(n):
            for j in range(max(0, i - 8), min(m, i + 9)):
                words = tl[j].words(False)
                c, pairs = lay(img[i]["words"], words, gw_full, default, gap)
                frac = len(pairs) / len(words)
                if c < 0.35 and frac >= 0.6:
                    score[i, j] = frac - c
                    keep[(i, j)] = (words, pairs)
        best = np.zeros((n + 1, m + 1))
        for i in range(1, n + 1):
            for j in range(1, m + 1):
                take = best[i - 1, j - 1] + score[i - 1, j - 1] if score[i - 1, j - 1] > 0 else -1e9
                best[i, j] = max(best[i - 1, j], best[i, j - 1], take)
        i, j, lines = n, m, []
        while i and j:
            if score[i - 1, j - 1] > 0 and best[i, j] == best[i - 1, j - 1] + score[i - 1, j - 1]:
                words, pairs = keep[(i - 1, j - 1)]
                lines.append({"folio": folio, "locus": tl[j - 1].locus, "para_start": tl[j - 1].para_start,
                              "y": img[i - 1]["y"], "n_text_words": len(words),
                              "words": [{"text": words[b], "index": b, "fit": float(c), **img[i - 1]["words"][a]}
                                        for a, b, c in pairs]})
                i -= 1
                j -= 1
            elif best[i, j] == best[i - 1, j]:
                i -= 1
            else:
                j -= 1
        out += lines[::-1]
        print(f"{folio}: image lines {n}, text lines {m}, accepted {len(lines)} lines, "
              f"{sum(len(ln['words']) for ln in lines)} of {sum(ln['n_text_words'] for ln in lines)} words paired")
    (INK / "aligned.json").write_text(json.dumps(out))
    w = np.array([x["x1"] - x["x0"] for ln in out for x in ln["words"]], dtype=float)
    e = np.array([width_of(x["text"], gw_full, default) for ln in out for x in ln["words"]])
    print(f"\naccepted lines {len(out)}, words paired {len(w)}; measured against expected width: r = {np.corrcoef(w, e)[0, 1]:.2f}")
    (INK / "glyph_widths.json").write_text(json.dumps({"widths": gw_full, "gap": gap}, indent=1))


if __name__ == "__main__":
    main()
