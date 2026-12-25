"""Does the ink follow the sheets, and does it move together with the text habits?

Uses results/ink/ink_map_beinecke_half.json (one ink signature per page) and the
transliteration's page headers (quire, sheet, section, dialect, hand).

  A. Controls: left/right page effect; how much the ink reading follows the
     vellum's own colour.
  B. Ink distance between pages by how they are related physically.
  C. Among pages on DIFFERENT sheets: do pages with similar ink also have similar
     glyph make-up? Shared vellum cannot explain that, a shared clock can.

    python -I src/ink_map_tests.py     (needs NumPy, so run without -I if NumPy is in user site)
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

import bifolio  # noqa: E402
import generators  # noqa: E402
import tournament  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
FEATS = ("density", "red", "blue")
KINDS = ["two sides of one leaf", "same sheet, same face", "same sheet, opposite face",
         "facing pages, different sheets", "same quire, otherwise", "different quire"]


def kind(a: dict, b: dict, pa: str, pb: str) -> str:
    if a["folio"] == b["folio"]:
        return KINDS[0]
    if a["sheet"] == b["sheet"]:
        return KINDS[1] if pa[-1] != pb[-1] else KINDS[2]      # recto of one leaf faces verso of its partner
    if a["quire"] == b["quire"]:
        return KINDS[3] if abs(a["pos"] - b["pos"]) == 1 else KINDS[4]
    return KINDS[5]


def main() -> None:
    sig = json.loads((ROOT / "results" / "ink" / "ink_map_beinecke_half.json").read_text())
    meta = bifolio.page_meta()
    pages = [p for p in sig if sig[p]["ok"] and p in meta and meta[p]["group"][2]]
    X = np.array([[sig[p][f] for f in FEATS] for p in pages])
    V = np.array([sig[p]["vellum"] for p in pages])
    side = np.array([1.0 if p.endswith("r") else 0.0 for p in pages])
    Z = (X - X.mean(0)) / X.std(0)
    print(f"{len(pages)} pages with ink signature and page data")
    res: dict = {}

    # A. controls
    print("\nA. Controls")
    for j, f in enumerate(FEATS):
        d = Z[side == 1, j].mean() - Z[side == 0, j].mean()
        design = np.column_stack([np.ones(len(pages)), (V - V.mean(0)) / V.std(0), side])
        coef, *_ = np.linalg.lstsq(design, Z[:, j], rcond=None)
        r2 = 1 - ((Z[:, j] - design @ coef) ** 2).sum() / (Z[:, j] ** 2).sum()
        res[f"control {f}"] = {"recto_minus_verso_sd": float(d), "explained_by_vellum_and_side": float(r2)}
        print(f"  {f:8s} recto minus verso: {d:+.2f} sd    share explained by vellum colour and page side: {r2:.0%}")
    design = np.column_stack([np.ones(len(pages)), (V - V.mean(0)) / V.std(0), side])
    R = Z - design @ np.linalg.lstsq(design, Z, rcond=None)[0]        # ink with vellum and side taken out
    R = R / R.std(0)
    Vz = (V - V.mean(0)) / V.std(0)

    idx = {p: i for i, p in enumerate(pages)}

    def table(M: np.ndarray, label: str) -> dict:
        by: dict[str, list[float]] = {k: [] for k in KINDS}
        for i, a in enumerate(pages):
            for j in range(i + 1, len(pages)):
                b = pages[j]
                if meta[a]["group"] != meta[b]["group"]:
                    continue
                by[kind(meta[a], meta[b], a, b)].append(float(np.linalg.norm(M[i] - M[j])))
        print(f"\n{label}: mean distance between pages (same section, dialect and hand)")
        out = {}
        for k in KINDS:
            v = by[k]
            if len(v) >= 3:
                out[k] = {"n": len(v), "mean": float(np.mean(v)), "se": float(np.std(v) / np.sqrt(len(v)))}
                print(f"  {k:32s}{len(v):6d}   {np.mean(v):.3f} ± {np.std(v) / np.sqrt(len(v)):.3f}")
        return out

    # B. physical relations
    res["vellum"] = table(Vz, "B0. Vellum colour (should follow the sheet: it is one piece of skin)")
    res["ink_raw"] = table(Z, "B1. Ink signature as measured")
    res["ink_resid"] = table(R, "B2. Ink signature with vellum colour and page side taken out")

    # is "same sheet, other leaf" closer than "same quire, otherwise"? shuffle sheets within quire and group
    def sheet_gap(M, sheet_of):
        s_, o_ = [], []
        for i, a in enumerate(pages):
            for j in range(i + 1, len(pages)):
                b = pages[j]
                ma, mb = meta[a], meta[b]
                if ma["group"] != mb["group"] or ma["quire"] != mb["quire"] or ma["folio"] == mb["folio"]:
                    continue
                (s_ if sheet_of[ma["folio"]] == sheet_of[mb["folio"]] else o_).append(float(np.linalg.norm(M[i] - M[j])))
        return np.mean(o_) - np.mean(s_)
    folios = {meta[p]["folio"]: (meta[p]["quire"], meta[p]["sheet"]) for p in pages}
    true_sheet = {f: s for f, (_, s) in folios.items()}
    rng = random.Random(0)
    for name, M in (("vellum", Vz), ("ink as measured", Z), ("ink, vellum taken out", R)):
        obs = sheet_gap(M, true_sheet)
        null = []
        for _ in range(300):
            sh = dict(true_sheet)
            byq: dict = {}
            for f, (q, _) in folios.items():
                byq.setdefault(q, []).append(f)
            for q, fs in byq.items():
                vals = [true_sheet[f] for f in fs]
                rng.shuffle(vals)
                for f, v in zip(fs, vals):
                    sh[f] = v
            null.append(sheet_gap(M, sh))
        z = (obs - np.mean(null)) / np.std(null)
        res[f"sheet effect {name}"] = {"gap": float(obs), "z": float(z)}
        print(f"  sheet effect, {name:24s}: other leaves of the quire are farther by {obs:+.3f} (z {z:.1f} against shuffled sheets)")

    # C. ink against text habits, pages on different sheets
    toks: dict[str, list[str]] = {}
    for r in tournament.rows():
        toks.setdefault(r.page, []).extend(r.tokens)
    prof = {}
    for p in pages:
        if len(toks.get(p, [])) >= 30 and not re.search(r"\d[rv]\d", p):
            c = Counter(u for w in toks[p] for _, u in generators.wheel_parse(w))
            n = sum(c.values())
            prof[p] = {u: v / n for u, v in c.items()}
    tp = [p for p in pages if p in prof]

    def cos_dist(a, b):
        dot = sum(v * b.get(k, 0.0) for k, v in a.items())
        return 1 - dot / (np.sqrt(sum(v * v for v in a.values())) * np.sqrt(sum(v * v for v in b.values())))

    print("\nC. Pages on different sheets: does similar ink go with similar glyph make-up?")
    for name, M in (("ink as measured", Z), ("ink, vellum taken out", R), ("vellum colour", Vz)):
        for scope in ("different sheets", "different quires"):
            pairs = []
            for i, a in enumerate(tp):
                for b in tp[i + 1:]:
                    ma, mb = meta[a], meta[b]
                    if ma["group"] != mb["group"] or ma["sheet"] == mb["sheet"]:
                        continue
                    if scope == "different quires" and ma["quire"] == mb["quire"]:
                        continue
                    pairs.append((a, b))
            td = np.array([cos_dist(prof[a], prof[b]) for a, b in pairs])
            def corr(order):
                d = np.array([np.linalg.norm(M[idx[order[a]]] - M[idx[order[b]]]) for a, b in pairs])
                return float(np.corrcoef(d, td)[0, 1])
            obs = corr({p: p for p in tp})
            null = []
            groups: dict = {}
            for p in tp:
                groups.setdefault(meta[p]["group"], []).append(p)
            for _ in range(200):
                order = {}
                for g, ps in groups.items():
                    sh = ps[:]
                    rng.shuffle(sh)
                    order.update(dict(zip(ps, sh)))
                null.append(corr(order))
            z = (obs - np.mean(null)) / np.std(null)
            res[f"ink vs text / {name} / {scope}"] = {"r": obs, "z": float(z), "pairs": len(pairs)}
            print(f"  {name:24s} {scope:17s} r = {obs:+.3f} (z {z:.1f}, {len(pairs)} pairs)")
    (ROOT / "results" / "ink" / "ink_map_tests.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
