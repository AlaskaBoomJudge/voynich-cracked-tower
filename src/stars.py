"""Find the paragraph stars in the left margin of the recipe pages and measure them.

For each page: find connected blobs of ink or red paint in the left part of the
page, keep the star-sized ones that sit in the star column (a line fitted through
the unmistakable red ones, then through all), and record for each star its place,
size, how much of it is red paint, and how many points it has (counted from the
outline's distance from the centre). Writes results/ink/stars.json and a numbered
picture sheet results/ink/stars_sheet.jpg for checking by eye.

    python src/stars.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))

import ink  # noqa: E402

OUT = ink.OUT
PAGES = ["f103r", "f103v", "f104r", "f104v", "f105r", "f105v", "f106r", "f106v", "f107r", "f107v"]


def components(mask: np.ndarray) -> list[np.ndarray]:
    """Connected blobs (8-neighbour) as arrays of (y, x)."""
    h, w = mask.shape
    lab = np.zeros((h, w), dtype=np.int32)
    parent = [0]

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    ys, xs = np.nonzero(mask)
    for y, x in zip(ys.tolist(), xs.tolist()):
        near = []
        if y:
            for dx in (-1, 0, 1):
                if 0 <= x + dx < w and lab[y - 1, x + dx]:
                    near.append(lab[y - 1, x + dx])
        if x and lab[y, x - 1]:
            near.append(lab[y, x - 1])
        if not near:
            parent.append(len(parent))
            lab[y, x] = len(parent) - 1
        else:
            roots = {find(int(n)) for n in near}
            r = min(roots)
            lab[y, x] = r
            for o in roots:
                parent[o] = r
    roots = np.array([find(i) for i in range(len(parent))])
    lab = roots[lab]
    out = {}
    for y, x in zip(ys.tolist(), xs.tolist()):
        out.setdefault(int(lab[y, x]), []).append((y, x))
    return [np.array(v) for v in out.values()]


def points(blob_mask: np.ndarray) -> int:
    """Number of points: peaks in the outline's distance from the centre, going round."""
    ys, xs = np.nonzero(blob_mask)
    cy, cx = ys.mean(), xs.mean()
    ang = np.arctan2(ys - cy, xs - cx)
    rad = np.hypot(ys - cy, xs - cx)
    bins = 72
    prof = np.zeros(bins)
    k = ((ang + np.pi) / (2 * np.pi) * bins).astype(int) % bins
    np.maximum.at(prof, k, rad)
    sm = np.convolve(np.concatenate([prof[-3:], prof, prof[:3]]), np.ones(3) / 3, mode="same")[3:-3]
    thr = 0.5 * (sm.max() + np.median(sm))
    peaks = 0
    for i in range(bins):
        window = [sm[(i + d) % bins] for d in range(-3, 4)]
        if sm[i] == max(window) and sm[i] > 0.75 * thr and sm[i] > sm[(i - 4) % bins] + 1 and sm[i] > sm[(i + 4) % bins] + 1:
            peaks += 1
    return peaks


def find_stars(folio: str) -> tuple[list[dict], Image.Image]:
    im = Image.open(ink.IMG / f"{folio}.jpg").convert("RGB")
    w, h = im.size
    strip = im.crop((0, 0, int(w * 0.34), h))
    small = strip.resize((strip.width // 2, strip.height // 2), Image.LANCZOS)
    rgb = np.asarray(small, dtype=np.float32)
    lum = 0.299 * rgb[..., 0] + 0.587 * rgb[..., 1] + 0.114 * rgb[..., 2]
    hb, wb = lum.shape[0] // 24, lum.shape[1] // 24
    coarse = np.percentile(lum[: hb * 24, : wb * 24].reshape(hb, 24, wb, 24).transpose(0, 2, 1, 3).reshape(hb, wb, -1), 80, axis=2)
    bg = np.asarray(Image.fromarray(coarse.astype(np.float32)).resize(lum.shape[::-1], Image.BILINEAR), dtype=np.float32)
    on_page = bg > 110
    norm = np.where(on_page, lum / np.maximum(bg, 1), 1.0)
    red = ((rgb[..., 0] - rgb[..., 1]) / (rgb.sum(-1) + 1) > 0.17) & on_page & (rgb[..., 0] > 90)
    dark = (norm < 0.80) & on_page
    mask = dark | red
    # close 1-px breaks so an outline stays one blob
    pad = np.pad(mask, 1)
    grown = np.zeros_like(mask)
    for dy in range(3):
        for dx in range(3):
            grown |= pad[dy:dy + mask.shape[0], dx:dx + mask.shape[1]]
    cands = []
    for pts in components(grown):
        y0, x0 = pts.min(0)
        y1, x1 = pts.max(0)
        hh, ww = y1 - y0 + 1, x1 - x0 + 1
        if not (26 <= hh <= 115 and 26 <= ww <= 100 and 0.45 <= ww / hh <= 1.8):
            continue
        sub = np.zeros((hh, ww), dtype=bool)
        sub[pts[:, 0] - y0, pts[:, 1] - x0] = True
        redshare = float(red[y0:y1 + 1, x0:x1 + 1].mean())
        cy, cx, q = (y0 + y1) // 2, (x0 + x1) // 2, max(4, min(hh, ww) // 5)
        centre_red = float(red[cy - q:cy + q + 1, cx - q:cx + q + 1].mean())
        cands.append({"y": float((y0 + y1) / 2 * 2), "x": float((x0 + x1) / 2 * 2), "h": int(hh * 2), "w": int(ww * 2),
                      "fill": float(len(pts) / (hh * ww)), "red": redshare, "centre_red": centre_red, "points": points(sub)})
    # the star column: the straight, nearly upright line that passes closest to the most star-shaped blobs
    good = [c for c in cands if 5 <= c["points"] <= 10 or c["centre_red"] > 0.3 or c["red"] > 0.2]
    best = (-1, 0.0, 0.0)
    for i, p in enumerate(good):
        for q in good[i + 1:]:
            if abs(q["y"] - p["y"]) < 300:
                continue
            b = (q["x"] - p["x"]) / (q["y"] - p["y"])
            if abs(b) > 0.07:
                continue
            a = p["x"] - b * p["y"]
            n = sum(abs(c["x"] - (a + b * c["y"])) < 35 for c in good)
            if n > best[0]:
                best = (n, a, b)
    _, a, b = best
    stars = [c for c in cands if abs(c["x"] - (a + b * c["y"])) < 55]
    if len(stars) >= 3:
        b, a = np.polyfit([c["y"] for c in stars], [c["x"] for c in stars], 1)
        stars = [c for c in cands if abs(c["x"] - (a + b * c["y"])) < 50]
    stars.sort(key=lambda c: c["y"])
    return stars, im, (float(a), float(b))


def main() -> None:
    res = {}
    strips = []
    for folio in PAGES:
        stars, im, (a, b) = find_stars(folio)
        res[folio] = {"column": [a, b], "stars": stars}
        print(f"{folio}: {len(stars)} stars; red (whole, centre): " + " ".join(f"{s['red']:.2f}/{s['centre_red']:.2f}" for s in stars))
        # a strip along the star column, cut in three and laid side by side, with the stars numbered
        w, h = im.size
        segs = []
        for k in range(3):
            y0, y1 = k * h // 3, (k + 1) * h // 3
            xc = a + b * (y0 + y1) / 2
            seg = im.crop((int(xc - 150), y0, int(xc + 330), y1))
            d = ImageDraw.Draw(seg)
            for n, s in enumerate(stars):
                if y0 <= s["y"] < y1:
                    d.text((4, s["y"] - y0 - 8), str(n + 1), fill=(0, 0, 255))
                    d.rectangle([s["x"] - s["w"] / 2 - (xc - 150), s["y"] - s["h"] / 2 - y0, s["x"] + s["w"] / 2 - (xc - 150), s["y"] + s["h"] / 2 - y0], outline=(0, 0, 255))
            segs.append(seg)
        strip = Image.new("RGB", (3 * 484, h // 3 + 22), (255, 255, 255))
        for k, seg in enumerate(segs):
            strip.paste(seg, (k * 484, 22))
        ImageDraw.Draw(strip).text((4, 4), folio, fill=(0, 0, 0))
        strip = strip.resize((int(strip.width * 0.5), int(strip.height * 0.5)), Image.LANCZOS)
        strip.save(OUT / f"stars_strip_{folio}.jpg", quality=88)
    (OUT / "stars.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
