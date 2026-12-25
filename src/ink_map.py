"""One ink signature per page.

For each page image: flatten the lighting, keep the pixels that are thin dark
strokes inside text-like texture (so painted areas and bare vellum drop out),
and summarise the darkest of them.

  density   how dark the stroke cores are against the vellum around them (0-1)
  red, blue how much red and blue light the ink lets through relative to green;
            iron-gall inks differ in how brown they are
  vellum    the page's own colour, for controls

    python src/ink_map.py <folder> [width]     # measure every f*.jpg in the folder
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
BLOCK_AT_FULL = 48          # px at 2,700 px page width; scaled for smaller images
FULL_WIDTH = 2700


def box_mean(a: np.ndarray, win: int) -> np.ndarray:
    """Mean of `a` over a win x win window around each pixel (integral image)."""
    pad = win // 2
    p = np.pad(a.astype(np.float32), pad, mode="edge")
    c = np.cumsum(np.cumsum(p, axis=0), axis=1)
    c = np.pad(c, ((1, 0), (1, 0)))
    h, w = a.shape
    return (c[win:win + h, win:win + w] - c[:h, win:win + w] - c[win:win + h, :w] + c[:h, :w]) / (win * win)


def signature(img: Image.Image) -> dict:
    rgb = np.asarray(img.convert("RGB"), dtype=np.float32)
    h, w, _ = rgb.shape
    scale = w / FULL_WIDTH
    block = max(12, int(BLOCK_AT_FULL * scale))
    hb, wb = h // block, w // block
    norm = np.empty_like(rgb)
    vellum = np.empty((hb, wb, 3), dtype=np.float32)
    for c in range(3):
        blocks = rgb[: hb * block, : wb * block, c].reshape(hb, block, wb, block).transpose(0, 2, 1, 3).reshape(hb, wb, -1)
        coarse = np.percentile(blocks, 80, axis=2).astype(np.float32)
        pad = np.pad(coarse, 1, mode="edge")
        coarse = sum(pad[i:i + hb, j:j + wb] for i in range(3) for j in range(3)) / 9
        vellum[..., c] = coarse
        bg = np.asarray(Image.fromarray(coarse).resize((w, h), Image.BILINEAR), dtype=np.float32)
        norm[..., c] = rgb[..., c] / np.maximum(bg, 1)
    lum_bg = 0.299 * vellum[..., 0] + 0.587 * vellum[..., 1] + 0.114 * vellum[..., 2]
    on_page = np.asarray(Image.fromarray((lum_bg > 110).astype(np.uint8) * 255).resize((w, h), Image.NEAREST)) > 0
    lum = 0.299 * norm[..., 0] + 0.587 * norm[..., 1] + 0.114 * norm[..., 2]
    stroke = (lum < 0.72) & on_page
    # text-like texture: a modest share of dark pixels nearby (bare vellum has none, paint has many)
    win = max(15, int(60 * scale)) | 1
    share = box_mean(stroke, win)
    # brown ink only: green and blue paint fail the colour test
    rg = norm[..., 0] / np.maximum(norm[..., 1], 1e-3)
    bg_ = norm[..., 2] / np.maximum(norm[..., 1], 1e-3)
    brown = (rg > 1.04) & (rg < 1.35) & (bg_ > 0.70) & (bg_ < 0.96)
    # stay clear of the page edges and the stack of other leaves showing around them
    ys, xs = np.nonzero(on_page)
    y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    my, mx = int(0.06 * (y1 - y0)), int(0.07 * (x1 - x0))
    inner = np.zeros_like(on_page)
    inner[y0 + my:y1 - my, x0 + mx:x1 - mx] = True
    texty = stroke & brown & inner & (share > 0.06) & (share < 0.30)
    if texty.sum() < 2000:
        return {"ok": False}
    vals = lum[texty]
    core = texty & (lum <= np.percentile(vals, 30))
    r, g, b = (float(norm[..., c][core].mean()) for c in range(3))
    page_px = on_page & ~stroke
    if "--mask" in sys.argv:
        signature.last_mask = texty
    return {"ok": True, "density": 1 - float(lum[core].mean()), "red": r / g, "blue": b / g,
            "ink_px": int(texty.sum()), "text_share": float(texty.sum() / max(on_page.sum(), 1)),
            "vellum": [float(rgb[..., c][page_px].mean()) for c in range(3)]}


def main() -> None:
    folder = Path(sys.argv[1])
    width = int(sys.argv[2]) if len(sys.argv) > 2 else None
    out = {}
    for f in sorted(folder.glob("f*.jpg")):
        img = Image.open(f)
        if width and img.width > width:
            img = img.resize((width, int(img.height * width / img.width)), Image.LANCZOS)
        out[f.stem] = signature(img)
        s = out[f.stem]
        if s["ok"]:
            print(f"{f.stem:8s} density {s['density']:.3f}  red {s['red']:.3f}  blue {s['blue']:.3f}  "
                  f"text {s['text_share']:.1%}  vellum {s['vellum'][0]:.0f}/{s['vellum'][1]:.0f}/{s['vellum'][2]:.0f}")
        else:
            print(f"{f.stem:8s} too little text-like ink")
    name = f"ink_map_{folder.name}{'_' + str(width) if width else ''}.json"
    (ROOT / "results" / "ink" / name).write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
