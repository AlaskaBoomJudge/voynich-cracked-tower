"""The columns of single glyphs in the margins of f49v, f66r and f76r, and the ring
of single glyphs on f57v (the transliteration calls all of these "key-like").

  A. Is a margin glyph tied to the line of text beside it?
  B. Is the stock of margin glyphs like running text, or like a list of symbols?
  C. Do the sequences repeat themselves?
  D. Does the order of the f57v ring follow the order glyphs take inside words?
  E. Do the columns share neighbours-in-order with the f57v ring?

    python -I src/margin_columns.py
"""
from __future__ import annotations

import json
import random
import re
import statistics
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # scripts run with python -I

import corpus  # noqa: E402
import tournament  # noqa: E402
import voynich  # noqa: E402

_G = re.compile(r"@\d+|c[ktpf]h|[cs]h|.")
_LOCUS = re.compile(r"^<(f\d+[rv]\d?)\.(\d+),([@+*=&~/!-])(\w\w)>\s+(.*)$")


def clean(text: str) -> str:
    text = re.sub(r"<[^>]*>", "", text)
    text = re.sub(r"\[([^\]:]*):[^\]]*\]", r"\1", text)
    return text.replace("{", "").replace("}", "").replace("'", "").replace(";", "").strip()


def page_items(page: str) -> list[tuple[str, str]]:
    """(kind, text) for every locus on a page, in file order."""
    out = []
    for raw in voynich.DEFAULT_PATH.read_text(encoding="utf-8", errors="replace").splitlines():
        m = _LOCUS.match(raw)
        if m and m.group(1) == page:
            out.append((m.group(4), clean(m.group(5))))
    return out


def longest_repeat(seq: list[str]) -> int:
    """Length of the longest run that occurs twice without overlapping."""
    n = len(seq)
    for size in range(n // 2, 0, -1):
        seen = {}
        for i in range(n - size + 1):
            key = tuple(seq[i:i + size])
            if key in seen and i - seen[key] >= size:
                return size
            seen.setdefault(key, i)
    return 0


def spearman(xs, ys) -> float:
    def rank(v):
        order = sorted(range(len(v)), key=lambda i: v[i])
        r = [0.0] * len(v)
        for k, i in enumerate(order):
            r[i] = k
        return r
    rx, ry = rank(xs), rank(ys)
    mx, my = statistics.mean(rx), statistics.mean(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = (sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry)) ** 0.5
    return num / den


def main() -> None:
    rng = random.Random(0)
    res: dict = {}

    # the sequences
    f49 = page_items("f49v")
    pairs49 = [(a[1], b[1]) for a, b in zip(f49, f49[1:]) if a[0] == "L0" and b[0] == "P0"]
    seq49 = [g for g, _ in pairs49]
    f66 = [t for k, t in page_items("f66r") if k == "L0"]
    words66, seq66 = f66[:15], f66[15:]
    f76 = page_items("f76r")
    seq76, blocks76 = [], []
    for k, t in f76:
        if k == "L0":
            seq76.append(t)
            blocks76.append([])
        elif k == "P0" and blocks76:
            blocks76[-1].append(t)
    ring_raw = next(t for k, t in page_items("f57v") if k == "Cc" and t.startswith("o.l."))
    ring_all = [x for x in ring_raw.split(".") if x]
    ring = ring_all[:17]
    print("f49v column:", " ".join(seq49), f"  ({len(seq49)}, one per line of text)")
    print("f66r column:", " ".join(seq66), f"  ({len(seq66)})")
    print("f66r words: ", " ".join(words66))
    print("f76r column:", " ".join(seq76), f"  ({len(seq76)}, one per block of about three lines)")
    print("f57v ring:  ", " ".join(ring), f"  (17 symbols, written {len(ring_all) / 17:.1f} times round)")

    # running text statistics
    lines = [[w for w in ln.tokens if voynich.is_clean(w)] for ln in corpus.primary_lines()]
    glyph = Counter(g for ln in lines for w in ln for g in _G.findall(w))
    total = sum(glyph.values())
    opening = Counter(_G.findall(ln[0])[0] for ln in lines if ln)
    n_open = sum(opening.values())
    vocab = Counter(w for ln in lines for w in ln)

    # A. tied to the line beside it?
    print("\nA. Margin glyph against the line beside it")
    for name, pairs in (("f49v", [(g, t.replace(",", ".").split(".")) for g, t in pairs49]),
                        ("f76r", [(g, ".".join(b).replace(",", ".").split(".")) for g, b in zip(seq76, blocks76)])):
        def score(gs):
            first = sum(_G.findall(ws[0])[0] == g for g, (_, ws) in zip(gs, pairs) if ws and ws[0])
            inside = sum(sum(_G.findall(w).count(g) for w in ws) for g, (_, ws) in zip(gs, pairs))
            return first, inside
        gs = [g for g, _ in pairs]
        obs = score(gs)
        null = [score(rng.sample(gs, len(gs))) for _ in range(5000)]
        for k, label in enumerate(("same as the line's first glyph", "times the glyph occurs in the line")):
            col = [x[k] for x in null]
            p = sum(x >= obs[k] for x in col) / len(col)
            print(f"   {name}: {label:36s} {obs[k]:4d}   glyphs dealt at random to lines: {statistics.mean(col):.1f} ± {statistics.stdev(col):.1f}   p = {p:.2f}")
            res[f"A {name} {label}"] = {"observed": obs[k], "null": statistics.mean(col), "p": p}

    # B. stock of symbols
    print("\nB. What the columns are made of")
    pool = [g for g in seq49 + seq66 + seq76 if len(_G.findall(g)) == 1]
    cnt = Counter(pool)
    rare = [g for g in pool if glyph[g] / total < 0.003]
    exp_rare = len(pool) * sum(v for g, v in glyph.items() if v / total < 0.003) / total
    exp_rare_open = len(pool) * sum(v for g, v in opening.items() if glyph[g] / total < 0.003) / n_open
    print(f"   {len(pool)} single symbols, {len(cnt)} different. Symbols that are rare in running text (under 0.3%): {len(rare)} "
          f"(expected {exp_rare:.1f} if drawn like running text, {exp_rare_open:.1f} if drawn like line openings)")
    print("   commonest in the columns: " + ", ".join(f"{g} {v}" for g, v in cnt.most_common(10)))
    for g in ("a", "ch", "i", "n", "sh", "l", "q"):
        print(f"   {g:3s} in the columns {cnt[g]:2d};  expected like running text {len(pool) * glyph[g] / total:4.1f};  like line openings {len(pool) * opening[g] / n_open:4.1f}")
    res["B"] = {"n": len(pool), "distinct": len(cnt), "rare": len(rare), "expected_rare_text": exp_rare, "expected_rare_openings": exp_rare_open}
    print("   f66r words found elsewhere in the text: " + ", ".join(f"{w} {vocab[w]}" for w in words66))

    # C. repeats
    print("\nC. Longest run that occurs twice in a sequence (chance: the same symbols in random order)")
    for name, seq in (("f49v", seq49), ("f66r", seq66), ("f76r", seq76), ("f57v ring, all four turns", ring_all)):
        obs = longest_repeat(seq)
        null = [longest_repeat(rng.sample(seq, len(seq))) for _ in range(3000)]
        p = sum(x >= obs for x in null) / len(null)
        print(f"   {name:28s} {obs:3d}   random order: {statistics.mean(null):.1f} (largest seen {max(null)})   p = {p:.4f}")
        res[f"C {name}"] = {"observed": obs, "null": statistics.mean(null), "p": p}

    # D. ring order against order inside words
    print("\nD. Order of the f57v ring against where each glyph sits inside words (0 = start, 1 = end)")
    pos: dict[str, list[float]] = {}
    for ln in lines:
        for w in ln:
            gl = _G.findall(w)
            if len(gl) >= 2:
                for k, g in enumerate(gl):
                    pos.setdefault(g, []).append(k / (len(gl) - 1))
    pts = [(i, g, statistics.mean(pos[g])) for i, g in enumerate(ring) if g in pos and len(pos[g]) >= 30]
    print("   " + "  ".join(f"{g}:{m:.2f}" for _, g, m in pts))
    rho = spearman([i for i, _, _ in pts], [m for _, _, m in pts])
    vals = [m for _, _, m in pts]
    null = [spearman(list(range(len(vals))), rng.sample(vals, len(vals))) for _ in range(20000)]
    p = sum(abs(x) >= abs(rho) for x in null) / len(null)
    print(f"   rank correlation over {len(pts)} ordinary glyphs: {rho:+.2f}   p = {p:.2f} (random orders)")
    # the ring is a cycle, so its starting point is arbitrary: best over all starting points, with the same freedom given to chance
    def best_rot(v):
        return max(abs(spearman(list(range(len(v))), v[k:] + v[:k])) for k in range(len(v)))
    b = best_rot(vals)
    nb = [best_rot(rng.sample(vals, len(vals))) for _ in range(4000)]
    print(f"   allowing any starting point on the ring: {b:.2f}   p = {sum(x >= b for x in nb) / len(nb):.2f}")
    res["D"] = {"rho": rho, "p": p, "best_rotation": b, "n": len(pts)}

    # E. shared neighbours with the ring
    print("\nE. Neighbouring pairs in a column that are also neighbours on the f57v ring")
    norm = lambda g: "@169" if g.startswith("@169") else ("f" if g == "p" else g)   # ring writes f, later p, in the same place
    rn = [norm(g) for g in ring]
    ring_pairs = {(a, b) for a, b in zip(rn, rn[1:] + rn[:1])}
    for name, seq in (("f49v", seq49), ("f66r", seq66), ("f76r", seq76)):
        s = [norm(g) for g in seq]
        obs = sum((a, b) in ring_pairs for a, b in zip(s, s[1:]))
        null = []
        for _ in range(5000):
            sh = rng.sample(s, len(s))
            null.append(sum((a, b) in ring_pairs for a, b in zip(sh, sh[1:])))
        p = sum(x >= obs for x in null) / len(null)
        which = [f"{a} {b}" for a, b in zip(s, s[1:]) if (a, b) in ring_pairs]
        print(f"   {name}: {obs} ({', '.join(which) or 'none'})   random order: {statistics.mean(null):.1f}   p = {p:.3f}")
        res[f"E {name}"] = {"observed": obs, "null": statistics.mean(null), "p": p}
    (tournament.RESULTS / "margin_columns.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
