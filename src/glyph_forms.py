"""Look for visible marks the transliteration does not record.

A thin message hidden in habitual text needs something a reader can see that says
"this one counts". Two searches, both on the labelled glyph cut-outs:

  1. Hidden sub-forms. For each common glyph, do its pictures fall into two kinds?
     Calibrated on known twins with the labels hidden: can the same search find
     that "ch" and "sh" (one extra stroke) are two kinds?
  2. Marked places. Are glyphs in the first line of a paragraph, or in the first
     word of a line (the first column), shaped differently from the same glyph
     elsewhere?

    python src/glyph_forms.py            # cuts (cached) and runs both
    python src/glyph_forms.py --recut    # redo the cutting
"""
from __future__ import annotations

import json
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))

import ink  # noqa: E402

OUT = ink.OUT
_G = re.compile(r"c[ktpf]h|[cs]h|.")
W, H = 72, 96
MX, MY = 12, 8
HANDS = {"3": "f10", "2": "f7"}
CACHE = OUT / "glyph_patches.npz"
WIN = np.exp(-((np.arange(W) - W / 2) ** 2) / (2 * (0.24 * W) ** 2))[None, :] * np.ones((H, 1))


def cut_all():
    aligned = json.loads((OUT / "aligned.json").read_text())
    gw = json.loads((OUT / "glyph_widths.json").read_text())["widths"]
    default = float(np.mean(list(gw.values())))
    by_folio = defaultdict(list)
    for ln in aligned:
        by_folio[ln["folio"]].append(ln)
    patches, meta = [], []
    for folio, lines in sorted(by_folio.items()):
        hand = next((h for h, pre in HANDS.items() if folio.startswith(pre)), None)
        if not hand:
            continue
        res = ink.analyse(folio)
        norm, pitch = res["_norm"], res["pitch"]
        for ln in lines:
            for w in ln["words"]:
                if w["fit"] > 0.2:
                    continue
                gl = _G.findall(w["text"])
                widths = [gw.get(x, default) for x in gl]
                span = w["x1"] - w["x0"]
                for k, g in enumerate(gl):
                    cx = w["x0"] + span * (sum(widths[:k]) + widths[k] / 2) / sum(widths)
                    half_w = 0.62 * pitch
                    top, bot = w["y"] - 1.0 * pitch, w["y"] + 0.6 * pitch
                    sx = (W + 2 * MX) / W
                    box = (int(cx - half_w * sx), int(top - MY / H * (bot - top)), int(cx + half_w * sx),
                           int(bot + MY / H * (bot - top)))
                    if box[0] < 0 or box[1] < 0 or box[2] >= norm.shape[1] or box[3] >= norm.shape[0]:
                        continue
                    crop = Image.fromarray(np.clip(norm[box[1]:box[3], box[0]:box[2]] * 255, 0, 255).astype(np.uint8))
                    patches.append(np.asarray(crop.resize((W + 2 * MX, H + 2 * MY), Image.LANCZOS), dtype=np.uint8))
                    meta.append({"hand": hand, "folio": folio, "locus": ln["locus"], "para": bool(ln["para_start"]),
                                 "word": w["index"], "g": g, "left": gl[k - 1] if k else "^",
                                 "right": gl[k + 1] if k + 1 < len(gl) else "$", "text": w["text"]})
    np.savez_compressed(CACHE, p=np.array(patches))
    (OUT / "glyph_patches.json").write_text(json.dumps(meta))


def centre(a, dx=0, dy=0):
    return a[MY + dy: MY + dy + H, MX + dx: MX + dx + W]


def line_up(big: np.ndarray, rounds: int = 3) -> np.ndarray:
    """Nudge each cut-out to match the set's average, judged on the middle of the picture."""
    shifts = [(dx, dy) for dy in range(-MY, MY + 1, 2) for dx in range(-MX, MX + 1, 2)]
    cur = np.array([centre(a) for a in big])
    for _ in range(rounds):
        m = cur.mean(0)
        m = (m - m.mean()) * WIN
        new = []
        for a in big:
            stack = np.array([centre(a, dx, dy) for dx, dy in shifts])
            s = ((stack - stack.mean((1, 2), keepdims=True)) * m).sum((1, 2))
            new.append(stack[int(s.argmax())])
        cur = np.array(new)
    return cur


def feats(p: np.ndarray) -> np.ndarray:
    """Each picture: same brightness and contrast, middle of the picture weighted most."""
    v = (p - p.mean((1, 2), keepdims=True)) * np.sqrt(WIN)
    v = v.reshape(len(p), -1)
    return v / (np.linalg.norm(v, axis=1, keepdims=True) + 1e-9)


def two_means(x: np.ndarray, rng: np.random.Generator, restarts: int = 8):
    best = (-1.0, None)
    tot = ((x - x.mean(0)) ** 2).sum()
    for _ in range(restarts):
        c = x[rng.choice(len(x), 2, replace=False)]
        for _ in range(40):
            lab = ((x - c[0]) ** 2).sum(1) > ((x - c[1]) ** 2).sum(1)
            if lab.all() or not lab.any():
                break
            c2 = np.array([x[~lab].mean(0), x[lab].mean(0)])
            if np.allclose(c, c2):
                break
            c = c2
        if lab.all() or not lab.any():
            continue
        within = ((x[~lab] - x[~lab].mean(0)) ** 2).sum() + ((x[lab] - x[lab].mean(0)) ** 2).sum()
        r = 1 - within / tot
        if r > best[0]:
            best = (r, lab.copy())
    return best


def split_search(f: np.ndarray, rng: np.random.Generator, k: int = 8):
    """Split into two kinds on the main directions of variation. Returns
    (share of variation the split takes, z against a one-kind cloud of the same spread, labels)."""
    x = f - f.mean(0)
    u, s, _ = np.linalg.svd(x, full_matrices=False)
    sc = u[:, :k] * s[:k]
    r, lab = two_means(sc, rng)
    null = [two_means(rng.normal(size=sc.shape) * sc.std(0), rng, restarts=3)[0] for _ in range(20)]
    return r, (r - np.mean(null)) / (np.std(null) + 1e-9), lab


def tie(lab, other, rng, n=30) -> float:
    """Share of the split's own uncertainty that another label accounts for, beyond chance."""
    def mi(a, b):
        n_ = len(a)
        ca, cb, cab = Counter(a), Counter(b), Counter(zip(a, b))
        return sum(v / n_ * np.log2(v * n_ / (ca[x] * cb[y])) for (x, y), v in cab.items())
    a = [bool(v) for v in lab]
    p = sum(a) / len(a)
    h = -(p * np.log2(p) + (1 - p) * np.log2(1 - p)) if 0 < p < 1 else 1e-9
    obs = mi(a, other)
    sh = list(a)
    null = []
    for _ in range(n):
        rng.shuffle(sh)
        null.append(mi(sh, other))
    return max(0.0, obs - float(np.mean(null))) / h


def tell_apart(a: np.ndarray, b: np.ndarray, rng: random.Random, reps: int = 30) -> float:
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


def tile(arr):
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGB")


def diff_tile(a, b):
    s = np.clip((b - a) / 255 * 4, -1, 1)
    rgb = np.ones((H, W, 3), dtype=np.float32)
    rgb[..., 1] -= np.abs(s)
    rgb[..., 2] -= np.clip(s, 0, 1)
    rgb[..., 0] -= np.clip(-s, 0, 1)
    return Image.fromarray((rgb * 255).astype(np.uint8))


def sheet(rows, path, n_ex=8):
    """rows: (label, pictures of kind A, pictures of kind B)."""
    im = Image.new("RGB", ((3 + 2 * n_ex) * (W + 4) + 120, len(rows) * (H + 6) + 4), (255, 255, 255))
    d = ImageDraw.Draw(im)
    for r, (label, pa, pb) in enumerate(rows):
        y = r * (H + 6) + 3
        d.text((2, y + 20), label, fill=(0, 0, 0))
        ts = [tile(pa.mean(0)), tile(pb.mean(0)), diff_tile(pa.mean(0), pb.mean(0))]
        ts += [tile(p) for p in pa[:n_ex]] + [tile(p) for p in pb[:n_ex]]
        for c, t in enumerate(ts):
            im.paste(t, (120 + c * (W + 4) + (8 if c >= 3 else 0) + (8 if c >= 3 + n_ex else 0), y))
    im.save(path, quality=88)


def main() -> None:
    if "--recut" in sys.argv or not CACHE.exists():
        cut_all()
    big = np.load(CACHE)["p"].astype(np.float32)
    meta = json.loads((OUT / "glyph_patches.json").read_text())
    rng = np.random.default_rng(0)
    prng = random.Random(0)
    idx = defaultdict(list)
    for i, m in enumerate(meta):
        idx[(m["hand"], m["g"])].append(i)
    lined: dict = {}

    def get(hand, glyphs):
        key = (hand, tuple(glyphs))
        if key not in lined:
            ii = [i for g in glyphs for i in idx[(hand, g)]]
            lined[key] = (line_up(big[ii]), ii)
        return lined[key]

    res: dict = {}

    # 1a. calibration: known twins pooled with the labels hidden
    print("Calibration: two known forms pooled, labels hidden. Does the search split them?")
    print(f"  {'pool':28s}{'pictures':>9s}{'split takes':>12s}{'z':>7s}{'smaller kind':>14s}{'matches the true forms':>24s}")
    rows = []
    for hand, a, b, keep_b in (("3", "ch", "sh", None), ("3", "k", "t", None), ("3", "l", "r", None),
                               ("3", "ch", "sh", 30), ("2", "ch", "sh", None), ("3", "o", "a", None), ("3", "o", "y", None)):
        if keep_b:
            ii = idx[(hand, a)] + idx[(hand, b)][:keep_b]
            p = line_up(big[ii])
        else:
            p, ii = get(hand, (a, b))
        truth = np.array([meta[i]["g"] == b for i in ii])
        r, z, lab = split_search(feats(p), rng)
        agree = max((lab == truth).mean(), (lab != truth).mean())
        # balanced agreement, so a rare form cannot be "matched" by ignoring it
        bal = max(((lab[truth]).mean() + (~lab[~truth]).mean()) / 2, ((~lab[truth]).mean() + (lab[~truth]).mean()) / 2)
        name = f"hand {hand} {a}+{b}" + (f" ({keep_b} {b} only)" if keep_b else "")
        res[f"calib {name}"] = {"n": len(ii), "split": r, "z": z, "minor": float(min(lab.mean(), 1 - lab.mean())), "agree": float(agree), "balanced": float(bal)}
        print(f"  {name:28s}{len(ii):9d}{r:12.1%}{z:7.1f}{min(lab.mean(), 1 - lab.mean()):14.0%}{bal:24.0%}")
        rows.append((name, p[~lab], p[lab]))
    sheet(rows, OUT / "forms_calibration.jpg")

    # 1b. the search itself, one glyph at a time
    print("\nSearch: one glyph at a time. Does it come in two kinds, and is the split tied to anything?")
    print(f"  {'glyph':10s}{'pictures':>9s}{'split takes':>12s}{'z':>7s}{'smaller kind':>14s}   split accounted for by: "
          f"{'left':>6s}{'right':>7s}{'page':>7s}{'1st line':>10s}{'1st word':>10s}")
    rows = []
    for hand in ("3", "2"):
        for g in ("e", "o", "y", "a", "i", "d", "ch", "k", "l", "r", "q", "n", "t", "sh"):
            if len(idx[(hand, g)]) < 120:
                continue
            p, ii = get(hand, (g,))
            r, z, lab = split_search(feats(p), rng)
            ms = [meta[i] for i in ii]
            ties = [tie(lab, [m[k] for m in ms], prng) for k in ("left", "right", "folio", "para")]
            ties.append(tie(lab, [m["word"] == 0 for m in ms], prng))
            res[f"search hand {hand} {g}"] = {"n": len(ii), "split": r, "z": z, "minor": float(min(lab.mean(), 1 - lab.mean())),
                                              "ties": dict(zip(("left", "right", "page", "first_line", "first_word"), ties))}
            print(f"  hand {hand} {g:4s}{len(ii):9d}{r:12.1%}{z:7.1f}{min(lab.mean(), 1 - lab.mean()):14.0%}{'':27s}"
                  + f"{ties[0]:6.0%}{ties[1]:7.0%}{ties[2]:7.0%}{ties[3]:10.0%}{ties[4]:10.0%}")
            rows.append((f"hand {hand} {g}\nz {z:.0f}", p[~lab], p[lab]))
    sheet(rows, OUT / "forms_search.jpg")

    # 2. marked places: first line of a paragraph, first word of a line
    print("\nMarked places: the same glyph in a special place against elsewhere, told apart by shape (50% is guessing).")
    print("Control: the 'elsewhere' pictures split at random into groups of the same two sizes.")
    print(f"  {'glyph':10s}{'first line of paragraph':>26s}{'control':>9s}{'n':>6s}{'first word of line':>22s}{'control':>9s}{'n':>6s}")
    rows = []
    for hand in ("3", "2"):
        for g in ("e", "o", "y", "a", "i", "d", "ch", "k", "l"):
            if len(idx[(hand, g)]) < 150:
                continue
            p, ii = get(hand, (g,))
            f = feats(p)
            out = [f"  hand {hand} {g:4s}"]
            for name, flag in (("first_line", np.array([meta[i]["para"] for i in ii])),
                               ("first_word", np.array([meta[i]["word"] == 0 for i in ii]))):
                n = int(flag.sum())
                if n < 12:
                    out.append(f"{'too few':>26s}{'':9s}{n:6d}" if name == "first_line" else f"{'too few':>22s}{'':9s}{n:6d}")
                    continue
                acc = tell_apart(f[flag], f[~flag], prng)
                rest = f[~flag]
                ctl = []
                for _ in range(6):
                    perm = rng.permutation(len(rest))
                    ctl.append(tell_apart(rest[perm[:n]], rest[perm[n:]], prng, reps=10))
                res[f"place hand {hand} {g} {name}"] = {"n": n, "told_apart": acc, "control": float(np.mean(ctl)), "control_sd": float(np.std(ctl))}
                wdt = 26 if name == "first_line" else 22
                out.append(f"{acc:{wdt}.0%}{np.mean(ctl):6.0%}±{np.std(ctl):3.0%}{n:5d}")
                if hand == "3":
                    rows.append((f"hand {hand} {g}\n{name}\n(left: there)", p[flag], p[~flag]))
            print("".join(out))
    sheet(rows, OUT / "forms_places.jpg")
    (OUT / "glyph_forms.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
