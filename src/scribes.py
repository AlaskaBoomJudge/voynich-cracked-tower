"""Do the scribes share one set of rules with personal settings, or use different rules?

Each scribe's text is split in two by sheet. A compact wheel (START, NEXT, and a
separate NEXT for a word's second turn) is fitted to one half of a scribe's
sheets, and asked how surprising other text is: the scribe's own other sheets,
and other scribes' sheets. Surprise is in bits per move (per glyph group or
stop); lower means the wheel predicts that text better.

Then the "settings" test. A setting is one number per glyph group: how much this
scribe likes that group compared with the wheel's owner (about 45 numbers). The
settings are fitted on half of the target scribe's sheets and scored on the
other half. If they close most of the gap, the scribes share rules and differ in
taste. If not, their rules differ.

    python -I src/scribes.py
"""
from __future__ import annotations

import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # scripts run with python -I

import bifolio  # noqa: E402
import compact_wheel as C  # noqa: E402
import corpus  # noqa: E402
import tournament  # noqa: E402
import voynich  # noqa: E402
from generators import SPACE, wheel_parse  # noqa: E402

LAMBDA = 2.0          # strength of smoothing toward overall group frequencies


def moves(lines: list[list[str]]) -> list[tuple]:
    """Every choice made in writing these lines, as (context, choice)."""
    out = []
    for ln in lines:
        prev = "^"
        for t in ln:
            evs = wheel_parse(t)
            out.append((("S", prev), evs[0]))
            turn = 1
            for a, b in zip(evs, evs[1:] + [SPACE]):
                out.append((("N", turn > 1, a), b))
                turn += C.is_wrap(a, b)
            prev = evs[-1]
    return out


class Table:
    def __init__(self, mv: list[tuple]):
        self.rows: dict = defaultdict(Counter)
        self.overall: Counter = Counter()
        for ctx, v in mv:
            self.rows[ctx][v] += 1
            self.overall[v] += 1
        self.total = sum(self.overall.values())
        self.vocab = set(self.overall)

    def prob(self, ctx, v, tilt=None) -> float:
        row = self.rows.get(ctx, {})
        n = sum(row.values()) if row else 0

        def base(x):
            return (row.get(x, 0) + LAMBDA * (self.overall.get(x, 0) + 0.05) / (self.total + 0.05 * 60)) / (n + LAMBDA)

        if not tilt:
            return base(v)
        cand = set(row) | self.vocab | {v}
        z = sum(base(x) * tilt.get(x, 1.0) for x in cand)
        return base(v) * tilt.get(v, 1.0) / z

    def surprise(self, mv, tilt=None) -> float:
        return -sum(math.log2(self.prob(c, v, tilt)) for c, v in mv) / len(mv)

    def fit_settings(self, mv, rounds: int = 12) -> dict:
        """One multiplier per glyph group so the wheel's choices match this text's group frequencies."""
        ctx_count = Counter(c for c, _ in mv)
        obs = Counter(v for _, v in mv)
        tilt = {v: 1.0 for v in self.vocab | set(obs)}
        for _ in range(rounds):
            exp: Counter = Counter()
            for ctx, n in ctx_count.items():
                row = self.rows.get(ctx, {})
                cand = set(row) | self.vocab
                weights = {x: self.prob(ctx, x) * tilt.get(x, 1.0) for x in cand}
                z = sum(weights.values())
                for x, w in weights.items():
                    exp[x] += n * w / z
            for v in tilt:
                tilt[v] *= (obs.get(v, 0) + 0.5) / (exp.get(v, 0) + 0.5)
        return tilt


def main() -> None:
    meta = bifolio.page_meta()
    by_hand: dict[str, dict] = defaultdict(lambda: defaultdict(list))
    info: dict[str, Counter] = defaultdict(Counter)
    for ln in corpus.primary_lines():
        toks = [w for w in ln.tokens if voynich.is_clean(w)]
        m = meta.get(ln.page)
        if toks and m and ln.hand:
            by_hand[ln.hand][m["sheet"]].append(toks)
            info[ln.hand][(ln.language, ln.section)] += len(toks)
    hands = [h for h in sorted(by_hand) if sum(len(t) for s in by_hand[h].values() for t in s) >= 5000]
    halves = {}
    print("scribe: words, sheets, what they wrote")
    for h in sorted(by_hand):
        sheets = sorted(by_hand[h], key=str)
        n = sum(len(t) for s in sheets for ln in by_hand[h][s] for t in [ln])
        words = sum(len(ln) for s in sheets for ln in by_hand[h][s])
        print(f"  hand {h}: {words} words on {len(sheets)} sheets; " + ", ".join(f"{l or '?'}/{s} {c}" for (l, s), c in info[h].most_common(4)))
        if h in hands:
            a = [ln for s in sheets[0::2] for ln in by_hand[h][s]]
            b = [ln for s in sheets[1::2] for ln in by_hand[h][s]]
            halves[h] = (moves(a), moves(b))
    res: dict = {"surprise": {}, "settings": {}}

    print("\n1. Surprise in bits per move. Rows: whose sheets the wheel learned from. Columns: whose other sheets it reads.")
    print(f"{'':10s}" + "".join(f"{'hand ' + h:>10s}" for h in hands))
    tables = {h: Table(halves[h][0]) for h in hands}
    for h in hands:
        row = {g: tables[h].surprise(halves[g][1]) for g in hands}
        res["surprise"][h] = row
        print(f"{'hand ' + h:10s}" + "".join(f"{row[g]:10.3f}" for g in hands))

    print("\n2. Reading another scribe's sheets: how much of the extra surprise do personal settings remove?")
    print(f"  {'wheel of':10s}{'reads':>8s}{'own wheel':>11s}{'as is':>9s}{'with settings':>15s}{'gap closed':>12s}{'settings':>10s}")
    for h in hands:
        for g in hands:
            if g == h:
                continue
            own = tables[g].surprise(halves[g][1])
            raw = tables[h].surprise(halves[g][1])
            tilt = tables[h].fit_settings(halves[g][0])
            adj = tables[h].surprise(halves[g][1], tilt)
            closed = (raw - adj) / (raw - own) if raw > own else float("nan")
            res["settings"][f"{h}>{g}"] = {"own": own, "raw": raw, "with_settings": adj, "closed": closed, "n_settings": len(tilt)}
            print(f"  {'hand ' + h:10s}{'hand ' + g:>8s}{own:11.3f}{raw:9.3f}{adj:15.3f}{closed:12.0%}{len(tilt):10d}")

    # the settings themselves for the cleanest pair (same dialect)
    if "2" in hands and "3" in hands:
        tilt = tables["2"].fit_settings(halves["3"][0])
        obs = Counter(v for _, v in halves["3"][0])
        big = sorted(((x, v) for v, x in tilt.items() if obs.get(v, 0) + tables["2"].overall.get(v, 0) >= 150), reverse=True)
        name = lambda v: "STOP" if v == SPACE else f"{v[1]}@{v[0] + 1}"  # noqa: E731
        print("\n3. Hand 3 against hand 2 (both dialect B): groups hand 3 likes more / less")
        print("  more: " + ", ".join(f"{name(v)} x{x:.1f}" for x, v in big[:8]))
        print("  less: " + ", ".join(f"{name(v)} x{x:.1f}" for x, v in big[-8:]))
        res["hand3_vs_hand2"] = {name(v): x for x, v in big}

    # shared structure: share of a scribe's moves (by use) that the other scribe's table contains at all
    print("\n4. Share of one scribe's moves, by use, that also occur in the other scribe's sheets")
    print(f"{'':10s}" + "".join(f"{'in hand ' + h:>12s}" for h in hands))
    for g in hands:
        mv = halves[g][0] + halves[g][1]
        row = {}
        for h in hands:
            t = Table(halves[h][0] + halves[h][1])
            row[h] = sum(1 for c, v in mv if t.rows.get(c, {}).get(v, 0) > 0) / len(mv)
        res.setdefault("shared", {})[g] = row
        print(f"{'hand ' + g:10s}" + "".join(f"{row[h]:12.1%}" for h in hands))

    # 5. dialect or scribe? Text by one scribe in the "other" dialect, and the two minor hands,
    #    read by wheels built from each main scribe's usual text.
    groups: dict[tuple, list] = defaultdict(list)
    for ln in corpus.primary_lines():
        toks = [w for w in ln.tokens if voynich.is_clean(w)]
        if toks and ln.hand:
            groups[(ln.hand, ln.language)].append((ln.page, toks))
    usual = {"1": "A", "2": "B", "3": "B"}
    wheels = {h: Table(moves([t for _, t in groups[(h, usual[h])]])) for h in hands}
    print("\n5. Smaller bodies of text read by each main scribe's wheel (bits per move; lowest is the best match)")
    print(f"  {'text':34s}{'words':>7s}" + "".join(f"{'hand ' + h + ' (' + usual[h] + ')':>13s}" for h in hands))
    res["small_texts"] = {}
    for key in sorted(groups):
        h, lang = key
        if h in usual and usual[h] == lang:
            continue
        lines = [t for _, t in groups[key]]
        n = sum(len(t) for t in lines)
        if n < 150:
            continue
        mv = moves(lines)
        row = {g: wheels[g].surprise(mv) for g in hands}
        pages = sorted({pg for pg, _ in groups[key]})
        label = f"hand {h}, dialect {lang or '?'} ({pages[0]}..{pages[-1]})"
        res["small_texts"][label] = {"words": n, **row}
        print(f"  {label:34s}{n:7d}" + "".join(f"{row[g]:13.3f}" for g in hands))
    (tournament.RESULTS / "scribes.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
