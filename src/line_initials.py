"""The sequence of line-opening glyph groups: habit or text?

Background: multiword.py found that the first glyph group of a line is linked
to the first group of the next line (0.124 bits), about as strongly as a Latin
acrostic would be. An April 2026 forum thread (voynich.ninja, thread 5644)
had already reported that the first glyph of a line is anomalous and that
removing it leaves an ordinary word.

Tests here (lines after the first of each paragraph):

  A. Replication in two halves of the manuscript.
  B. Is the link only passed along through how the previous line ENDS?
  C. Is the opening glyph an added letter? Does the link live in the added ones?
  D. Does the opening glyph drift from sheet to sheet like everything else, or
     stay put like a message would?
  E. Does real language look like this? Raw Latin, Italian and German letters:
     how often a letter repeats at once, and how often it returns one step later.
  F. Is there anything beyond a one-step rule? Compare with a chain that knows
     only the real line-to-line transition odds.
  G. Are look-alike openings (ch/sh, the gallows) avoided like repeats?

    python -I src/line_initials.py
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
import cipher  # noqa: E402
import controls  # noqa: E402
import multiword as MW  # noqa: E402
import slot_order as S  # noqa: E402
import slot_stability as SS  # noqa: E402
import tournament  # noqa: E402
from fingerprint import entropy, mutual_information  # noqa: E402

N = 300
GALLOWS = {"t", "k", "p", "f", "cth", "ckh", "cph", "cfh"}


def paragraphs_of_rows(rows) -> list[list]:
    out, cur, page = [], [], None
    for r in rows:
        if r.page != page or r.para_start:
            if cur:
                out.append(cur)
            cur, page = [], r.page
        cur.append(r)
    if cur:
        out.append(cur)
    return [p[1:] for p in out if len(p) >= 4]          # drop each paragraph's first line


def rest(word: str) -> str:
    return word[len(MW.first_unit(word)):]


def link(paras, sym, given=None, seed: int = 0) -> tuple[float, float]:
    """Link between sym(line t) and sym(line t+1), beyond shuffling lines within the
    paragraph. With `given`, measured separately for each value of given(line t)."""
    def stat(ps):
        strata: dict = {}
        for p in ps:
            for a, b in zip(p, p[1:]):
                strata.setdefault(given(a) if given else 0, Counter())[(sym(a), sym(b))] += 1
        n = sum(sum(c.values()) for c in strata.values())
        return sum(sum(c.values()) / n * mutual_information(c) for c in strata.values())

    obs = stat(paras)
    rng = random.Random(seed)
    null = [stat([rng.sample(p, len(p)) for p in paras]) for _ in range(N)]
    mu, sd = statistics.mean(null), statistics.stdev(null)
    return obs - mu, (obs - mu) / sd


def main() -> None:
    rows = tournament.rows()
    meta = bifolio.page_meta()
    paras = paragraphs_of_rows(rows)
    lines = [r for p in paras for r in p]
    init = lambda r: MW.first_unit(r.tokens[0])            # noqa: E731
    end = lambda r: S.last_unit(r.tokens[-1])              # noqa: E731
    res: dict = {}
    print(f"{len(paras)} paragraphs, {len(lines)} lines after paragraph-first lines")

    # A ---------------------------------------------------------------
    print("\nA. Replication")
    fit_pages = set(tournament.page_order(rows)[0::2])
    for name, ps in (("all", paras), ("fit half", [p for p in paras if p[0].page in fit_pages]),
                     ("held half", [p for p in paras if p[0].page not in fit_pages])):
        e, z, rep = MW.lagged([[init(r) for r in p] for p in ps], 1)
        res[f"A {name}"] = {"link": e, "z": z, "repeat_ratio": rep}
        print(f"  {name:10s} link {e:.3f} bits (z {z:.0f})   same opening as line above: {rep:.2f}x chance")

    # B ---------------------------------------------------------------
    print("\nB. Does it pass through how the previous line ends?")
    e1 = link(paras, init)
    # link from line t's ending to line t+1's opening
    def end_to_open(ps):
        return mutual_information(Counter((end(a), init(b)) for p in ps for a, b in zip(p, p[1:])))
    obs = end_to_open(paras)
    rng = random.Random(1)
    null = [end_to_open([rng.sample(p, len(p)) for p in paras]) for _ in range(N)]
    mu, sd = statistics.mean(null), statistics.stdev(null)
    e3 = link(paras, init, given=end)
    res["B"] = {"open_to_open": e1, "end_to_open": (obs - mu, (obs - mu) / sd), "open_to_open_given_end": e3}
    print(f"  opening > next opening:                    {e1[0]:.3f} bits (z {e1[1]:.0f})")
    print(f"  line ending > next opening:                {obs - mu:.3f} bits (z {(obs - mu) / sd:.0f})")
    print(f"  opening > next opening, given the ending:  {e3[0]:.3f} bits (z {e3[1]:.0f})")

    # C ---------------------------------------------------------------
    print("\nC. Is the opening glyph an added letter?")
    mid = Counter(w for r in rows for w in r.tokens[1:])
    common = {w for w, c in mid.items() if c >= 3}
    first_words = [r.tokens[0] for r in lines]
    second_words = [r.tokens[1] for r in lines if len(r.tokens) > 2]
    def shares(ws):
        return (sum(w in common for w in ws) / len(ws), sum(rest(w) in common for w in ws) / len(ws))
    f, s2 = shares(first_words), shares(second_words)
    print(f"  {'':22s}{'word as written is a common mid-line word':>44s}{'word minus its first group is':>34s}")
    print(f"  {'first word of line':22s}{f[0]:44.1%}{f[1]:34.1%}")
    print(f"  {'second word of line':22s}{s2[0]:44.1%}{s2[1]:34.1%}")
    added = lambda r: r.tokens[0] not in common and rest(r.tokens[0]) in common   # noqa: E731
    share_added = sum(added(r) for r in lines) / len(lines)
    by_init = Counter(init(r) for r in lines if added(r))
    tot_init = Counter(init(r) for r in lines)
    print(f"  lines whose opening looks added (odd word, ordinary once the first group is removed): {share_added:.1%}")
    print("  share added, by opening: " + "  ".join(f"{k} {by_init[k] / tot_init[k]:.0%}" for k, _ in tot_init.most_common(8)))
    both = [[init(a) + ">" + init(b) for a, b in zip(p, p[1:]) if added(a) and added(b)] for p in paras]
    # link among consecutive lines, split by whether the opening looks added
    def split_link(pred, seed=2):
        def stat(ps):
            return mutual_information(Counter((init(a), init(b)) for p in ps for a, b in zip(p, p[1:]) if pred(a, b)))
        o = stat(paras)
        rng2 = random.Random(seed)
        nl = [stat([rng2.sample(p, len(p)) for p in paras]) for _ in range(N)]
        return o - statistics.mean(nl), (o - statistics.mean(nl)) / statistics.stdev(nl), \
            sum(1 for p in paras for a, b in zip(p, p[1:]) if pred(a, b))
    for name, pred in (("both openings look added", lambda a, b: added(a) and added(b)),
                       ("neither looks added", lambda a, b: not added(a) and not added(b))):
        e, z, n = split_link(pred)
        res[f"C {name}"] = {"link": e, "z": z, "pairs": n}
        print(f"  link where {name:26s}: {e:.3f} bits (z {z:.0f}), {n} pairs")
    res["C shares"] = {"first": f, "second": s2, "added": share_added}

    # D ---------------------------------------------------------------
    print("\nD. Drift from sheet to sheet (share of variety; inside one dialect, hand, section)")
    def drift(sym, pool):
        x, sheet, group = [], [], []
        for r in pool:
            m = meta.get(r.page)
            if m and m["group"][1] in ("A", "B"):
                x.append(sym(r)); sheet.append(m["sheet"]); group.append(m["group"])
        by: dict = {}
        for j, g in enumerate(group):
            by.setdefault(g, []).append(j)
        n = len(x)
        def smi(v):
            return sum(len(ix) / n * SS.mi([v[j] for j in ix], [sheet[j] for j in ix]) for ix in by.values())
        o = smi(x)
        rng3 = random.Random(3)
        nl = []
        for _ in range(100):
            y = list(x)
            for ix in by.values():
                vals = [x[j] for j in ix]
                rng3.shuffle(vals)
                for j, v in zip(ix, vals):
                    y[j] = v
            nl.append(smi(y))
        h = entropy(Counter(x))
        lang = SS.corrected(x, [g[1] for g in group], random.Random(4)) / h
        return (o - statistics.mean(nl)) / h, (o - statistics.mean(nl)) / statistics.stdev(nl), lang, h
    longer = [r for r in lines if len(r.tokens) > 2]
    for name, sym in (("opening of the line", init),
                      ("first group of the 2nd word", lambda r: MW.first_unit(r.tokens[1])),
                      ("last group of the line", end)):
        d, z, lang, h = drift(sym, longer)
        res[f"D {name}"] = {"drift": d, "z": z, "dialect": lang, "variety": h}
        print(f"  {name:30s} variety {h:.2f} bits   drift {d:.1%} (z {z:.0f})   explained by dialect {lang:.1%}")

    # E ---------------------------------------------------------------
    print("\nE. Do real letter sequences look like this? (same paragraph shapes)")
    shape = [len(p) for p in paras]
    seqs = {"real line openings": [[init(r) for r in p] for p in paras]}
    for name, toks in (("Latin letters", controls.pliny()), ("Italian letters", controls.italian()),
                       ("German letters", controls.german())):
        text = "".join(toks)
        out, pos = [], 0
        for n in shape:
            out.append(list(text[pos:pos + n])); pos += n
        seqs[name] = out
    seqs["Latin squeezed into 14 symbols"] = MW.latin_through(Counter(init(r) for r in lines), shape)
    print(f"  {'':32s}{'symbols':>8s}{'repeat at once':>16s}{'returns one step later':>24s}{'link (bits)':>13s}")
    for name, s in seqs.items():
        e1_, z1, r1 = MW.lagged(s, 1)
        _, _, r2 = MW.lagged(s, 2)
        res[f"E {name}"] = {"link": e1_, "repeat1": r1, "repeat2": r2}
        print(f"  {name:32s}{len({x for p in s for x in p}):8d}{r1:15.2f}x{r2:23.2f}x{e1_:13.3f}")

    # F ---------------------------------------------------------------
    print("\nF. Beyond a one-step rule? Return one step later: real vs a chain with the real one-step odds")
    real = seqs["real line openings"]
    trans: dict = {}
    for p in real:
        for a, b in zip(p, p[1:]):
            trans.setdefault(a, Counter())[b] += 1
    starts = Counter(p[0] for p in real)
    rng5 = random.Random(5)
    sims = []
    for _ in range(40):
        sim = []
        for n in shape:
            x = rng5.choices(list(starts), list(starts.values()))[0]
            seq = [x]
            for _ in range(n - 1):
                c = trans.get(x) or starts
                x = rng5.choices(list(c), list(c.values()))[0]
                seq.append(x)
            sim.append(seq)
        sims.append((MW.lagged(sim, 2)[2], MW.lagged(sim, 2)[0]))
    r2_real = MW.lagged(real, 2)
    res["F"] = {"real_repeat2": r2_real[2], "chain_repeat2": statistics.mean(s[0] for s in sims),
                "chain_repeat2_sd": statistics.stdev(s[0] for s in sims),
                "real_link2": r2_real[0], "chain_link2": statistics.mean(s[1] for s in sims)}
    print(f"  real: {r2_real[2]:.2f}x chance, link {r2_real[0]:.3f} bits"
          f"   one-step chain: {statistics.mean(s[0] for s in sims):.2f}x ± {statistics.stdev(s[0] for s in sims):.2f},"
          f" link {statistics.mean(s[1] for s in sims):.3f}")

    # G ---------------------------------------------------------------
    print("\nG. Look-alike openings in consecutive lines: observed / chance")
    pairs = Counter((a, b) for p in real for a, b in zip(p, p[1:]))
    rng6 = random.Random(6)
    exp: Counter = Counter()
    for _ in range(N):
        for p in real:
            q = rng6.sample(p, len(p))
            exp.update(zip(q, q[1:]))
    def ratio(pred):
        o = sum(c for k, c in pairs.items() if pred(*k))
        e = sum(c for k, c in exp.items() if pred(*k)) / N
        return o, e
    for name, pred in (("identical", lambda a, b: a == b),
                       ("ch and sh, either order", lambda a, b: {a, b} == {"ch", "sh"}),
                       ("two different gallows", lambda a, b: a != b and a in GALLOWS and b in GALLOWS),
                       ("d and s, either order", lambda a, b: {a, b} == {"d", "s"}),
                       ("o and y, either order", lambda a, b: {a, b} == {"o", "y"})):
        o, e = ratio(pred)
        res[f"G {name}"] = {"seen": o, "expected": e}
        print(f"  {name:28s} seen {o:4d}  expected {e:6.1f}  ratio {o / e:.2f}")

    (tournament.RESULTS / "line_initials.json").write_text(json.dumps(res, indent=1, default=str))


if __name__ == "__main__":
    main()
