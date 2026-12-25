"""Measure ink and layout on high-resolution page images (Yale / Beinecke scans).

Needs Pillow and NumPy. Images are expected at data/raw/beinecke/f<folio>.jpg.

For one page this:
  1. flattens the lighting: every pixel is divided by the vellum brightness
     around it, so shading near the binding does not read as ink;
  2. removes the page tilt;
  3. finds text lines from the row profile and cuts them into words at gaps;
  4. gives each word an ink density from its darkest stroke pixels.

    python src/ink.py f103r            # prints a summary, writes results/ink/f103r.json
    python src/ink.py f103r --overlay  # also writes an annotated crop for checking by eye
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "data" / "raw" / "beinecke"
OUT = ROOT / "results" / "ink"

INK_LEVEL = 0.80        # a pixel counts as ink if it is darker than 80% of the local vellum
STROKE_LEVEL = 0.70     # stricter level used to find lines and word gaps (ignores show-through)
WORD_GAP = 16           # px of empty columns (in the line's centre band) that split two words
BLOCK = 48              # px, block size for the vellum-brightness map


def luminance(path: Path) -> np.ndarray:
    rgb = np.asarray(Image.open(path).convert("RGB"), dtype=np.float32)
    return 0.299 * rgb[..., 0] + 0.587 * rgb[..., 1] + 0.114 * rgb[..., 2]


def flatten(lum: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Return (lum / local vellum brightness, mask of pixels that are on the page)."""
    h, w = lum.shape
    hb, wb = h // BLOCK, w // BLOCK
    blocks = lum[: hb * BLOCK, : wb * BLOCK].reshape(hb, BLOCK, wb, BLOCK).transpose(0, 2, 1, 3).reshape(hb, wb, -1)
    coarse = np.percentile(blocks, 80, axis=2).astype(np.float32)
    pad = np.pad(coarse, 1, mode="edge")                      # light 3x3 smoothing
    coarse = sum(pad[i:i + hb, j:j + wb] for i in range(3) for j in range(3)) / 9
    bg = np.asarray(Image.fromarray(coarse).resize((w, h), Image.BILINEAR), dtype=np.float32)
    on_page = bg > 110
    return np.where(on_page, lum / np.maximum(bg, 1), 1.0), on_page


def deskew(norm: np.ndarray, ink: np.ndarray) -> tuple[np.ndarray, np.ndarray, float]:
    """Shear the page so that text lines are horizontal. Returns (norm, ink, shear)."""
    h, w = ink.shape
    strips = np.array_split(np.arange(w), 60)
    xs = np.array([s.mean() for s in strips]) - w / 2
    prof = np.stack([ink[:, s].sum(axis=1) for s in strips])          # strips x rows
    centre = slice(int(0.15 * len(strips)), int(0.85 * len(strips)))
    best, best_v = 0.0, -1.0
    for s in np.arange(-0.09, 0.0901, 0.002):
        total = np.zeros(h)
        for p, x in zip(prof[centre], xs[centre]):
            total += np.roll(p, -int(round(s * x)))
        v = total.var()
        if v > best_v:
            best, best_v = float(s), v
    out_n, out_i = np.ones_like(norm), np.zeros_like(ink)
    for s_ in np.array_split(np.arange(w), 240):
        shift = -int(round(best * (s_.mean() - w / 2)))
        out_n[:, s_] = np.roll(norm[:, s_], shift, axis=0)
        out_i[:, s_] = np.roll(ink[:, s_], shift, axis=0)
    return out_n, out_i, best


def find_lines(ink: np.ndarray, x0: int, x1: int) -> tuple[list[int], int]:
    prof = ink[:, x0:x1].sum(axis=1).astype(np.float32)
    k = np.ones(9) / 9
    sm = np.convolve(prof, k, mode="same")
    level = 0.25 * np.percentile(sm, 90)

    def peaks(half: int) -> list[int]:
        out = []
        for y in range(half, len(sm) - half):
            if sm[y] >= level and sm[y] == sm[y - half:y + half + 1].max() and (not out or y - out[-1] > half):
                out.append(y)
        return out

    first = peaks(18)
    gaps = np.diff(first)
    pitch = int(np.median(gaps)) if len(gaps) else 55
    return peaks(int(0.42 * pitch)), pitch


def text_columns(ink: np.ndarray) -> tuple[int, int]:
    h, w = ink.shape
    col = ink[int(0.05 * h):int(0.95 * h)].sum(axis=0).astype(np.float32)
    sm = np.convolve(col, np.ones(21) / 21, mode="same")
    med = np.median(sm[int(0.35 * w):int(0.65 * w)])
    ok = sm > 0.3 * med
    run = np.convolve(ok.astype(int), np.ones(40, dtype=int), mode="valid") == 40
    idx = np.flatnonzero(run)
    return (int(idx[0]), int(idx[-1]) + 40) if len(idx) else (0, w - 1)


def track(stroke: np.ndarray, ys: list[int], pitch: int, xa: int, xb: int, n_strips: int = 12) -> np.ndarray:
    """Follow each line across the page. Lines sag or rise near the binding, so the
    height of each line is found separately in vertical strips, working outwards
    from the middle. Returns an array [line, x] of the line's centre row."""
    edges = np.linspace(xa, xb, n_strips + 1).astype(int)
    centres = (edges[:-1] + edges[1:]) / 2
    k = np.ones(9) / 9
    profs = [np.convolve(stroke[:, a:b].sum(axis=1).astype(np.float32), k, mode="same") for a, b in zip(edges, edges[1:])]
    reach = int(0.3 * pitch)
    out = np.zeros((len(ys), stroke.shape[1]), dtype=np.int32)
    mid = n_strips // 2
    for i, y in enumerate(ys):
        local = np.zeros(n_strips)
        for order in (range(mid, n_strips), range(mid - 1, -1, -1)):
            prev = float(y)
            for j in order:
                if j == mid - 1:
                    prev = local[mid]
                lo, hi = int(prev) - reach, int(prev) + reach + 1
                seg = profs[j][max(lo, 0):hi]
                # stay put where the strip has no text on this line
                local[j] = max(lo, 0) + int(seg.argmax()) if seg.size and seg.max() > 0.15 * profs[j].max() else prev
                prev = local[j]
        out[i] = np.round(np.interp(np.arange(stroke.shape[1]), centres, local)).astype(np.int32)
    return out


def words_in_line(norm, ink, stroke, yx: np.ndarray, pitch: int, xa: int, xb: int) -> list[dict]:
    half = pitch // 2
    xs = np.arange(xa, xb)
    rows = np.clip(yx[xs][None, :] + np.arange(-half, half)[:, None], 0, norm.shape[0] - 1)
    b_norm, b_ink, b_stroke = norm[rows, xs[None, :]], ink[rows, xs[None, :]], stroke[rows, xs[None, :]]
    c = int(0.22 * pitch)
    core = b_stroke[half - c: half + c + 1].sum(axis=0) >= 2
    runs, start, last_end = [], None, None
    for k, on in enumerate(np.append(core, False)):
        if on and start is None:
            start = k
        elif not on and start is not None:
            if runs and start - last_end - 1 < WORD_GAP:
                runs[-1][1] = k - 1
            else:
                runs.append([start, k - 1])
            last_end, start = k - 1, None

    def density(v):
        return float(1 - np.sort(v)[: max(6, v.size // 4)].mean()) if v.size >= 30 else None

    out = []
    for a, b in runs:
        if b - a < 10:
            continue
        vals = b_norm[:, a:b + 1][b_ink[:, a:b + 1]]
        if vals.size < 60:
            continue
        cut = a + max(12, (b - a) // 3)          # the word's opening third against the rest
        # how high the word's strokes sit in the centre band, relative to the tracked line
        rr, _ = np.nonzero(b_stroke[half - c: half + c + 1, a:b + 1])
        out.append({"x0": xa + a, "x1": xa + b, "y": int(yx[xa + (a + b) // 2]), "density": density(vals),
                    "ink_px": int(vals.size), "height": float(rr.mean() - c) if rr.size else 0.0,
                    "open": density(b_norm[:, a:cut][b_ink[:, a:cut]]),
                    "rest": density(b_norm[:, cut:b + 1][b_ink[:, cut:b + 1]])})
    return out


def analyse(folio: str, adaptive: bool = False) -> dict:
    """adaptive=True sets the ink levels from how dark this page's ink is, for
    faded pages. The fixed levels are kept as the default so earlier results
    stay reproducible."""
    lum = luminance(IMG / f"{folio}.jpg")
    norm, on_page = flatten(lum)
    stroke_level, ink_level = STROKE_LEVEL, INK_LEVEL
    if adaptive:
        dark = np.percentile(norm[on_page], 2.5)            # typical stroke core on this page
        stroke_level = float(np.clip(0.5 + 0.5 * dark, 0.62, 0.86))
        ink_level = min(stroke_level + 0.08, 0.92)
    stroke = (norm < stroke_level) & on_page
    norm, stroke, shear = deskew(norm, stroke)
    ink = norm < ink_level
    xl, xr = text_columns(stroke)
    xa, xb = max(0, xl - 70), min(ink.shape[1], xr + 40)
    # lines are found in the middle third of the text block, where they bend least
    ys, pitch = find_lines(stroke, xl + (xr - xl) // 3, xr - (xr - xl) // 3)
    ys = [y for y in ys if pitch <= y < ink.shape[0] - pitch]
    yx = track(stroke, ys, pitch, xa, xb)
    lines = []
    for i, y in enumerate(ys):
        ws = words_in_line(norm, ink, stroke, yx[i], pitch, xa, xb)
        if len(ws) >= 3:
            lines.append({"y": int(y), "words": ws})
    # left margin: straight line through the most word starts (first three words of each line)
    cand = [(w["x0"], ln["y"]) for ln in lines for w in ln["words"][:3]]
    best = (-1, 0.0, 0.0)
    for b in np.arange(-0.05, 0.0501, 0.004):
        keys = np.round((np.array([x for x, _ in cand]) - b * np.array([y for _, y in cand])) / 10).astype(int)
        vals, counts = np.unique(keys, return_counts=True)
        i = counts.argmax()
        if counts[i] > best[0]:
            best = (int(counts[i]), float(b), float(vals[i] * 10))
    _, mb, ma = best
    for ln in lines:
        m = ma + mb * ln["y"]
        i = next((k for k, w in enumerate(ln["words"]) if w["x0"] > m - 25), 0)
        ln["margin_mark"] = i > 0                      # something sat left of the margin (a star, usually)
        ln["words"] = ln["words"][i:]
        ln["indent"] = ln["words"][0]["x0"] - m if ln["words"] else 0.0
    lines = [ln for ln in lines if len(ln["words"]) >= 3]
    return {"folio": folio, "shear": shear, "pitch": pitch, "margin": [ma, mb], "size": list(lum.shape[::-1]),
            "lines": lines, "_norm": norm}


def overlay(res: dict, box=(250, 250, 1500, 1150)) -> Path:
    """Annotated crop of the flattened, straightened page for checking by eye."""
    norm = res["_norm"]
    img = Image.fromarray(np.clip(norm * 255, 0, 255).astype(np.uint8)).convert("RGB")
    d = ImageDraw.Draw(img)
    p = res["pitch"]
    for ln in res["lines"]:
        for k, w in enumerate(ln["words"]):
            d.rectangle([w["x0"], w["y"] - p // 2, w["x1"], w["y"] + p // 2], outline=(220, 0, 0) if k == 0 else (0, 70, 220))
            d.text((w["x0"], w["y"] - p // 2 - 11), f"{w['density'] * 100:.0f}", fill=(0, 110, 0))
    out = OUT / f"{res['folio']}_overlay.jpg"
    img.crop(box).save(out, quality=88)
    return out


def main() -> None:
    folio = sys.argv[1]
    res = analyse(folio, adaptive="--adaptive" in sys.argv)
    res["adaptive"] = "--adaptive" in sys.argv
    OUT.mkdir(parents=True, exist_ok=True)
    if "--overlay" in sys.argv:
        print("overlay:", overlay(res))
    res.pop("_norm")
    (OUT / f"{folio}.json").write_text(json.dumps(res))
    n = [len(ln["words"]) for ln in res["lines"]]
    dens = [w["density"] for ln in res["lines"] for w in ln["words"]]
    print(f"{folio}: shear {res['shear']:+.3f}, line pitch {res['pitch']} px, {len(n)} lines, "
          f"{sum(n)} words (median {int(np.median(n))} per line), density median {np.median(dens):.3f} "
          f"(10th-90th pct {np.percentile(dens, 10):.3f}-{np.percentile(dens, 90):.3f})")
    print("  gaps between lines:", " ".join(str(b["y"] - a["y"]) for a, b in zip(res["lines"], res["lines"][1:])))


if __name__ == "__main__":
    main()
