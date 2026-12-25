"""Cut labelled glyphs out of the page images; compare twin forms and scribes.

Uses the aligned words (results/ink/aligned.json). For a word containing exactly
one glyph of a pair (say one k and no t), the glyph's place inside the word is
worked out from the learned glyph widths, a patch around it is cut from the
flattened, straightened page and brought to one size. Patches are then nudged a
few pixels each so they line up with the average of their kind.

Writes picture sheets to results/ink/ and prints:
  - how well the two forms of a pair can be told apart from the pictures alone;
  - how well scribe 2 and scribe 3 can be told apart from pictures of one glyph,
    against the same test on two random halves of one scribe.

    python src/glyph_cut.py
"""
from __future__ import annotations

import json
import random
import re
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))

import ink  # noqa: E402

OUT = ink.OUT
_G = re.compile(r"c[ktpf]h|[cs]h|.")
PAIRS = [("k", "t"), ("ch", "sh"), ("l", "r")]
TALL = {"k", "t", "ch", "sh"}
W, H = 72, 96            # final patch size
MX, MY = 12, 8           # room for nudging
HANDS = {"3": "f10", "2": "f7"}      # folio prefixes of the measured pages of each scribe


def raw_patches() -> dict[tuple[str, str], list]:
    """(hand, glyph) -> list of (oversized patch 0..1, word text)."""
    aligned = json.loads((OUT / "aligned.json").read_text())
    gw = json.loads((OUT / "glyph_widths.json").read_text())["widths"]
    default = float(np.mean(list(gw.values())))
    by_folio = defaultdict(list)
    for ln in aligned:
        by_folio[ln["folio"]].append(ln)
    wanted = {g for p in PAIRS for g in p}
    out: dict = defaultdict(list)
    for folio, lines in sorted(by_folio.items()):
        hand = next((h for h, pre in HANDS.items() if folio.startswith(pre)), None)
        if not hand:
            continue
        res = ink.analyse(folio)
        norm, pitch = res["_norm"], res["pitch"]
        for ln in lines:
            for w in ln["words"]:
                gl = _G.findall(w["text"])
                hits = [g for g in gl if g in wanted]
                if len(hits) != 1 or w["fit"] > 0.2:
                    continue
                g = hits[0]
                partner = next(b if a == g else a for a, b in PAIRS if g in (a, b))
                if partner in gl:
                    continue
                widths = [gw.get(x, default) for x in gl]
                k = gl.index(g)
                span = w["x1"] - w["x0"]
                x0 = w["x0"] + span * sum(widths[:k]) / sum(widths)
                x1 = w["x0"] + span * sum(widths[:k + 1]) / sum(widths)
                # the cut is sized by the line spacing, so writing of different sizes compares fairly
                half_w = 0.62 * pitch
                cx = (x0 + x1) / 2
                top = w["y"] - (1.0 if g in TALL else 0.75) * pitch
                bot = w["y"] + 0.6 * pitch
                sx = (W + 2 * MX) / W
                box = (int(cx - half_w * sx), int(top - MY / H * (bot - top)), int(cx + half_w * sx),
                       int(bot + MY / H * (bot - top)))
                if box[0] < 0 or box[1] < 0 or box[2] >= norm.shape[1] or box[3] >= norm.shape[0]:
                    continue
                crop = Image.fromarray(np.clip(norm[box[1]:box[3], box[0]:box[2]] * 255, 0, 255).astype(np.uint8))
                arr = np.asarray(crop.resize((W + 2 * MX, H + 2 * MY), Image.LANCZOS), dtype=np.float32) / 255
                out[(hand, g)].append((arr, w["text"]))
    return out


def centre(a: np.ndarray, dx: int = 0, dy: int = 0) -> np.ndarray:
    return a[MY + dy: MY + dy + H, MX + dx: MX + dx + W]


def line_up(big: list[np.ndarray], rounds: int = 3) -> list[np.ndarray]:
    """Nudge each patch (up to MX, MY pixels) to best match the average of the set."""
    cur = [centre(a) for a in big]
    for _ in range(rounds):
        mean = np.mean(cur, axis=0)
        m = mean - mean.mean()
        new = []
        for a in big:
            best, arg = -1e9, (0, 0)
            for dy in range(-MY, MY + 1, 2):
                for dx in range(-MX, MX + 1, 2):
                    c = centre(a, dx, dy)
                    s = float(((c - c.mean()) * m).sum())
                    if s > best:
                        best, arg = s, (dx, dy)
            new.append(centre(a, *arg))
        cur = new
    return cur


def tell_apart(xa: list, xb: list, rng: random.Random, reps: int = 30) -> float:
    """How often a picture is closer to the average of its own set (learned on other pictures).

    Each picture is first rescaled to the same average brightness and contrast, so
    that darker ink on one scribe's pages cannot do the telling apart: only shape can.
    """
    def unit(p):
        v = p.ravel() - p.mean()
        return v / (np.linalg.norm(v) + 1e-9)
    a = np.array([unit(p) for p in xa])
    b = np.array([unit(p) for p in xb])
    acc = []
    for _ in range(reps):
        ia, ib = list(range(len(a))), list(range(len(b)))
        rng.shuffle(ia)
        rng.shuffle(ib)
        ha, hb = len(a) // 2, len(b) // 2
        ca, cb = a[ia[:ha]].mean(0), b[ib[:hb]].mean(0)
        ta, tb = a[ia[ha:]], b[ib[hb:]]
        ra = (np.linalg.norm(ta - ca, axis=1) < np.linalg.norm(ta - cb, axis=1)).mean()
        rb = (np.linalg.norm(tb - cb, axis=1) < np.linalg.norm(tb - ca, axis=1)).mean()
        acc.append((ra + rb) / 2)
    return float(np.mean(acc))


def tile(arr: np.ndarray) -> Image.Image:
    return Image.fromarray(np.clip(arr * 255, 0, 255).astype(np.uint8)).convert("RGB")


def diff_tile(a: np.ndarray, b: np.ndarray) -> Image.Image:
    """Red where the first has more ink, blue where the second has more."""
    s = np.clip((b - a) * 4, -1, 1)
    rgb = np.ones((H, W, 3), dtype=np.float32)
    rgb[..., 1] -= np.abs(s)
    rgb[..., 2] -= np.clip(s, 0, 1)
    rgb[..., 0] -= np.clip(-s, 0, 1)
    return Image.fromarray((rgb * 255).astype(np.uint8))


def main() -> None:
    rng = random.Random(0)
    raw = raw_patches()
    lined = {}
    for key, items in raw.items():
        if len(items) >= 12:
            lined[key] = (line_up([a for a, _ in items]), [t for _, t in items])
    print("patches: " + ", ".join(f"hand {h} {g}: {len(v[0])}" for (h, g), v in sorted(lined.items())))
    res: dict = {"counts": {f"{h}/{g}": len(v[0]) for (h, g), v in lined.items()}}

    # one overview sheet: for each hand and pair, the two averages, their difference, and examples
    rows = [(h, a, b) for h in HANDS for a, b in PAIRS if (h, a) in lined and (h, b) in lined]
    n_ex = 9
    sheet = Image.new("RGB", ((3 + 2 * n_ex) * (W + 4) + 70, len(rows) * (H + 18) + 4), (255, 255, 255))
    d = ImageDraw.Draw(sheet)
    print("\nTwin forms told apart from the pictures alone (50% would be guessing):")
    for r, (h, a, b) in enumerate(rows):
        pa, pb = lined[(h, a)][0], lined[(h, b)][0]
        y = r * (H + 18) + 14
        d.text((2, y + 30), f"hand {h}\n{a} | {b}", fill=(0, 0, 0))
        tiles = [tile(np.mean(pa, axis=0)), tile(np.mean(pb, axis=0)), diff_tile(np.mean(pa, axis=0), np.mean(pb, axis=0))]
        tiles += [tile(p) for p in pa[:n_ex]] + [tile(p) for p in pb[:n_ex]]
        labels = [f"avg {a}", f"avg {b}", "difference"] + [a] * n_ex + [b] * n_ex
        for c, (t, lab) in enumerate(zip(tiles, labels)):
            sheet.paste(t, (70 + c * (W + 4), y))
            d.text((70 + c * (W + 4) + 2, y - 12), lab, fill=(0, 60, 200))
        acc = tell_apart(pa, pb, rng)
        res[f"forms hand {h} {a}/{b}"] = acc
        print(f"  hand {h}  {a}/{b}: {acc:.0%}   ({len(pa)} and {len(pb)} pictures)")
    sheet.save(OUT / "glyph_twins.jpg", quality=90)

    # scribes told apart from pictures of one glyph, against two random halves of one scribe
    print("\nScribe 2 against scribe 3, from pictures of a single glyph (50% would be guessing):")
    tiles, labels = [], []
    for g in [x for p in PAIRS for x in p]:
        if ("2", g) in lined and ("3", g) in lined:
            p2, p3 = lined[("2", g)][0], lined[("3", g)][0]
            # line both sets up against one common average so the comparison is fair
            both = line_up([a for a, _ in raw[("2", g)]] + [a for a, _ in raw[("3", g)]])
            q2, q3 = both[:len(p2)], both[len(p2):]
            acc = tell_apart(q2, q3, rng)
            sh = q3[:]
            rng.shuffle(sh)
            control = tell_apart(sh[: len(sh) // 2], sh[len(sh) // 2:], rng)
            res[f"scribes {g}"] = {"told_apart": acc, "same_scribe_control": control, "n2": len(q2), "n3": len(q3)}
            print(f"  {g:3s}: {acc:.0%}   two halves of scribe 3: {control:.0%}   ({len(q2)} and {len(q3)} pictures)")
            tiles += [tile(np.mean(q2, axis=0)), tile(np.mean(q3, axis=0)), diff_tile(np.mean(q2, axis=0), np.mean(q3, axis=0))]
            labels += [f"{g} hand 2", f"{g} hand 3", "difference"]
    if tiles:
        s2 = Image.new("RGB", (len(tiles) * (W + 4), H + 16), (255, 255, 255))
        d2 = ImageDraw.Draw(s2)
        for c, (t, lab) in enumerate(zip(tiles, labels)):
            s2.paste(t, (c * (W + 4), 14))
            d2.text((c * (W + 4) + 2, 1), lab, fill=(0, 60, 200))
        s2.save(OUT / "glyph_scribes.jpg", quality=90)
    (OUT / "glyph_cut.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
