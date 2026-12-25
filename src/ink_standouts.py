"""Picture sheet of the words whose ink stands out from both neighbours.

Each strip shows a stand-out word (boxed) with the word before and after it, cut
from the flattened, straightened page. Writes results/ink/standouts_dark.jpg and
standouts_pale.jpg.

    python src/ink_standouts.py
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


def main() -> None:
    tests = json.loads((OUT / "tests.json").read_text())
    T = tests["jumps"]["T"]
    strips = {"dark": [], "pale": []}
    for f in sorted(ink.IMG.glob("f1*.jpg")):
        res = ink.analyse(f.stem)
        norm, pitch = res["_norm"], res["pitch"]
        for ln in res["lines"]:
            if len(ln["words"]) < 6:
                continue
            ws = ln["words"][2:-2]
            for a, b, c in zip(ws, ws[1:], ws[2:]):
                da, db, dc = a["density"], b["density"], c["density"]
                if abs(da - dc) >= T / 2:
                    continue
                kind = "dark" if db - max(da, dc) >= T else "pale" if min(da, dc) - db >= T else None
                if not kind:
                    continue
                y0, y1 = b["y"] - int(0.75 * pitch), b["y"] + int(0.75 * pitch)
                x0, x1 = a["x0"] - 8, c["x1"] + 8
                crop = np.clip(norm[max(y0, 0):y1, x0:x1] * 255, 0, 255).astype(np.uint8)
                im = Image.fromarray(crop).convert("RGB")
                d = ImageDraw.Draw(im)
                d.rectangle([b["x0"] - x0, 2, b["x1"] - x0, im.height - 3], outline=(220, 0, 0), width=2)
                d.text((2, 2), f"{f.stem} {da * 100:.0f}/{db * 100:.0f}/{dc * 100:.0f}", fill=(0, 90, 200))
                strips[kind].append(im)
    for kind, ims in strips.items():
        if not ims:
            continue
        cols, w, h = 3, 520, 64
        rows = (len(ims) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * w, rows * h), (255, 255, 255))
        for i, im in enumerate(ims):
            scale = min(w / im.width, h / im.height)
            im2 = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))))
            sheet.paste(im2, ((i % cols) * w, (i // cols) * h))
        sheet.save(OUT / f"standouts_{kind}.jpg", quality=88)
        print(kind, len(ims), "strips ->", OUT / f"standouts_{kind}.jpg", sheet.size)


if __name__ == "__main__":
    main()
