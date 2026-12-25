"""Glyph pairs that behave like one letter with two forms: what decides the form?

For each pair (k/t, ch/sh, p/f, l/r, cth/ckh) every occurrence is a two-way
choice. This measures how much of that choice is settled by:

  frame      the rest of the word (the word with the twin blanked out)
  dialect    Currier A or B
  sheet      which sheet it is on, inside one dialect, hand and section
  place      first / middle / last word of the line, and paragraph-first lines
  previous   the form chosen at the previous occurrence of the pair on the line

Each is given as a share of the choice's own uncertainty, after subtracting what
a random reassignment of the forms would show. What is left over is free.

    python -I src/twins.py
"""
from __future__ import annotations

import json
import random
import statistics
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # scripts run with python -I

import bifolio  # noqa: E402
import corpus  # noqa: E402
import glyphs as G  # noqa: E402
import tournament  # noqa: E402
import voynich  # noqa: E402
from fingerprint import entropy, mutual_information  # noqa: E402

PAIRS = [("k", "t"), ("ch", "sh"), ("p", "f"), ("l", "r"), ("cth", "ckh")]
N_PERM = 40


def excess(xs: list, ys: list, rng, strata: list | None = None) -> float:
    """Information (bits) that ys carry about xs, beyond a random reassignment of xs
    (within strata if given)."""
    obs = mutual_information(Counter(zip(xs, ys)))
    idx: dict = {}
    for i, s in enumerate(strata or [0] * len(xs)):
        idx.setdefault(s, []).append(i)
    null = []
    for _ in range(N_PERM):
        sh = list(xs)
        for ix in idx.values():
            vals = [xs[i] for i in ix]
            rng.shuffle(vals)
            for i, v in zip(ix, vals):
                sh[i] = v
        null.append(mutual_information(Counter(zip(sh, ys))))
    return max(0.0, obs - statistics.mean(null))


def main() -> None:
    meta = bifolio.page_meta()
    rng = random.Random(0)
    res = {}
    lines = []
    for ln in corpus.primary_lines():
        toks = [w for w in ln.tokens if voynich.is_clean(w)]
        m = meta.get(ln.page)
        if toks and m and m["group"][1] in ("A", "B"):
            lines.append((ln, toks, m))
    print(f"{'pair':9s}{'uses':>7s}{'first form':>12s}{'choice (bits)':>15s}   share of the choice settled by ...")
    print(f"{'':43s}{'frame':>8s}{'dialect':>9s}{'sheet':>8s}{'place':>8s}{'previous':>10s}{'  frame+dialect':>16s}")
    for x, y in PAIRS:
        form, frame, lang, sheet, group, place, prev = [], [], [], [], [], [], []
        for ln, toks, m in lines:
            last = "none"
            for i, w in enumerate(toks):
                s = G.split(w)
                for k, g in enumerate(s):
                    if g not in (x, y):
                        continue
                    form.append(g)
                    frame.append("".join(s[:k] + ["_"] + s[k + 1:]))
                    lang.append(m["group"][1])
                    sheet.append(m["sheet"])
                    group.append(m["group"])
                    place.append(("first" if i == 0 else "last" if i == len(toks) - 1 else "mid", ln.para_start))
                    prev.append(last)
                    last = g
        n = len(form)
        h = entropy(Counter(form))
        # frames seen fewer than 5 times are pooled, so one-off words cannot "explain" their own form
        fc = Counter(frame)
        fr = [f if fc[f] >= 5 else "rare" for f in frame]
        out = {
            "frame": excess(form, fr, rng) / h,
            "dialect": excess(form, lang, rng) / h,
            "sheet": excess(form, sheet, rng, strata=group) / h,
            "place": excess(form, place, rng) / h,
            "previous": excess(form, prev, rng) / h,
            "frame+dialect": excess(form, list(zip(fr, lang)), rng) / h,
        }
        res[f"{x}/{y}"] = {"n": n, "share_first": form.count(x) / n, "bits": h, **out}
        print(f"{x + '/' + y:9s}{n:7d}{form.count(x) / n:12.0%}{h:15.2f}   "
              f"{'':3s}{out['frame']:8.1%}{out['dialect']:9.1%}{out['sheet']:8.1%}{out['place']:8.1%}{out['previous']:10.1%}{out['frame+dialect']:16.1%}")
    (tournament.RESULTS / "twins.json").write_text(json.dumps(res, indent=1))

    # how much room is there? free choice per word if the forms carried something
    words = sum(len(t) for _, t, _ in lines)
    room = sum(v["n"] * v["bits"] * (1 - v["frame+dialect"]) for v in res.values()) / words
    print(f"\nunsettled choice left in these five pairs: about {room:.2f} bits per word over {words} words")


def frame_share(lines, x: str, y: str, split, rng) -> tuple[int, float, float]:
    """(uses, bits of choice, share settled by the rest of the word) for any text."""
    form, frame = [], []
    for toks in lines:
        for w in toks:
            sp = split(w)
            for k, g in enumerate(sp):
                if g in (x, y):
                    form.append(g)
                    frame.append("".join(sp[:k] + ["_"] + sp[k + 1:]))
    if len(form) < 300:
        return len(form), 0.0, 0.0
    fc = Counter(frame)
    fr = [f if fc[f] >= 5 else "rare" for f in frame]
    h = entropy(Counter(form))
    return len(form), h, excess(form, fr, rng) / h if h else 0.0


def controls_and_sequence() -> None:
    import controls
    import generators
    from fingerprint import reflow
    rng = random.Random(1)
    rows = tournament.rows()
    template = [len(r.tokens) for r in rows]
    res = json.loads((tournament.RESULTS / "twins.json").read_text())

    print("\nHow much does the rest of the word settle the choice? Voynich twins against real letters")
    print(f"  {'text':22s}{'pair':>8s}{'uses':>8s}{'choice (bits)':>15s}{'settled by the rest of the word':>34s}")
    real = [r.tokens for r in rows]
    wheel = generators.wheel_counted_pos(rows, tournament.layout(rows), random.Random(1))[0]
    out = {}
    for name, lines, split, pairs in (
            ("manuscript", real, G.split, PAIRS[:4]),
            ("wheel, no message", wheel, G.split, PAIRS[:4]),
            ("Latin (Pliny)", reflow(controls.pliny(), template), list, [("m", "n"), ("c", "t"), ("b", "p"), ("d", "t"), ("l", "r"), ("e", "i"), ("a", "o")]),
            ("German", reflow(controls.german(), template), list, [("m", "n"), ("d", "t"), ("l", "r"), ("e", "i"), ("a", "o")]),
            ("Italian", reflow(controls.italian(), template), list, [("m", "n"), ("c", "t"), ("l", "r"), ("e", "i"), ("a", "o")])):
        for x, y in pairs:
            n, h, share = frame_share(lines, x, y, split, rng)
            if n >= 300:
                out[f"{name} {x}/{y}"] = {"n": n, "bits": h, "frame": share}
                print(f"  {name:22s}{x + '/' + y:>8s}{n:8d}{h:15.2f}{share:34.0%}")
    res["frame_controls"] = out

    # the sequence of choices in reading order: any structure beyond a slight tendency to repeat?
    print("\nThe run of choices in reading order, page by page (z against shuffling the choices within each page)")
    print(f"  {'pair':8s}{'choices':>9s}" + "".join(f"{'lag ' + str(k):>8s}" for k in range(1, 9)) + f"{'  4-blocks':>11s}{'5-blocks':>10s}{'8-blocks':>10s}")
    by_page: dict[str, list] = {}
    for r in rows:
        by_page.setdefault(r.page, []).extend(r.tokens)
    seq_out = {}
    for x, y in PAIRS[:2] + [("l", "r")]:
        pages = []
        for toks in by_page.values():
            bits = [1 if g == x else 0 for w in toks for g in G.split(w) if g in (x, y)]
            if len(bits) >= 20:
                pages.append(bits)

        def stats(ps):
            ac = []
            for lag in range(1, 9):
                same = tot = 0
                for b in ps:
                    for u, v in zip(b, b[lag:]):
                        same += u == v
                        tot += 1
                ac.append(same / tot)
            ent = []
            for size in (4, 5, 8):
                c = Counter(tuple(b[i:i + size]) for b in ps for i in range(0, len(b) - size + 1, size))
                ent.append(entropy(c))
            return ac + ent

        obs = stats(pages)
        null = [stats([rng.sample(b, len(b)) for b in pages]) for _ in range(200)]
        z = [(o - statistics.mean(n_)) / statistics.stdev(n_) for o, n_ in zip(obs, zip(*null))]
        seq_out[f"{x}/{y}"] = {"n": sum(map(len, pages)), "z_lags": z[:8], "z_blocks": z[8:], "same_lag1": obs[0],
                               "same_lag1_shuffled": statistics.mean(n[0] for n in null)}
        print(f"  {x + '/' + y:8s}{sum(map(len, pages)):9d}" + "".join(f"{v:8.1f}" for v in z[:8]) + "".join(f"{v:10.1f}" for v in z[8:])
              + f"     (same as previous: {obs[0]:.3f} vs {statistics.mean(n[0] for n in null):.3f})")
    res["sequence"] = seq_out
    (tournament.RESULTS / "twins.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
    controls_and_sequence()
