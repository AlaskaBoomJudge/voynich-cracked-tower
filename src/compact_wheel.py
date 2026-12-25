"""A wheel small enough for a person to use.

The big wheel (generators.WheelModel) keeps a separate table for every
combination of place in the line, current glyph group and number of groups
written: about 3,400 entries. This version splits that into a few small parts:

  NEXT    after glyph group X, what may come next in the word, with odds
  START   how a word may begin, given how the previous word ended
  LENGTH  six numbers: how much more or less likely a word is to stop after it
          already has 0, 1, 2 ... groups
  LINE    a short list of endings favoured or avoided in the last word of a line,
          and of continuations favoured or avoided in the first

Odds can be rounded to a number of equal chances (`denom`): 36 is two dice,
12 a die and a coin, 6 one die. Rounding to nothing removes an entry, so coarser
dice also mean a shorter table.

    python -I src/compact_wheel.py          # scores every size on the bench
"""
from __future__ import annotations

import math
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # scripts run with python -I

import generators  # noqa: E402
import tournament  # noqa: E402
from generators import SPACE, wheel_parse  # noqa: E402

COUNT_CAP = 5


def quantise(row: Counter, denom: int | None) -> dict:
    """Round a row of counts to whole chances out of `denom` (largest remainders)."""
    total = sum(row.values())
    if not denom:
        return {k: v / total for k, v in row.items()}
    exact = {k: v / total * denom for k, v in row.items()}
    whole = {k: int(math.floor(x)) for k, x in exact.items()}
    left = denom - sum(whole.values())
    for k in sorted(exact, key=lambda k: exact[k] - whole[k], reverse=True)[:left]:
        whole[k] += 1
    return {k: v / denom for k, v in whole.items() if v}


def is_wrap(a, b) -> bool:
    """True if writing group b after group a means going round the wheel again."""
    return b != SPACE and b[0] != generators.OTHER and a[0] != generators.OTHER and b[0] <= a[0]


def compress(rows: dict, factor: float) -> tuple[dict, int]:
    """Store a table as general preferences plus exceptions.

    The general preference of a group is how often it is chosen overall. After
    group a, the default odds for every later-slot group (and for stopping) are
    just those preferences. An entry is kept only where the real odds differ from
    the default by `factor` or more; going round again is always stored.
    Returns the rebuilt rows and the number of stored numbers.
    """
    out, stored = {}, 0
    for second in (False, True):
        keys = [k for k in rows if (k[0] == 2 and isinstance(k[1], tuple)) == second]
        base = Counter()
        for k in keys:
            base.update(rows[k])
        stored += len(base)
        for k in keys:
            a = k[1] if second else k
            row = rows[k]
            tot = sum(row.values())
            fwd = {v: c for v, c in base.items() if v == SPACE or (not is_wrap(a, v) and v != a)}
            ftot = sum(fwd.values())
            fwd_mass = sum(c for v, c in row.items() if v in fwd) / tot
            new = {}
            for v, c0 in fwd.items():
                default = c0 / ftot * fwd_mass
                actual = row.get(v, 0) / tot
                ratio = (actual + 1e-9) / (default + 1e-9)
                if (ratio >= factor or ratio <= 1 / factor) and max(actual, default) * tot >= 4:
                    new[v] = actual
                    stored += 1
                else:
                    new[v] = default
            for v, c in row.items():
                if v not in fwd and c / tot >= 0.01:
                    new[v] = c / tot
                    stored += 1
            out[k] = {v: x for v, x in new.items() if x > 0}
    return out, stored


class CompactWheel:
    def __init__(self, fit, denom: int | None = None, use_length: bool = True, use_line: bool = True,
                 line_factor: float = 2.0, max_turns: int = 2, second_table: bool = True, line_power: float = 1.0,
                 exceptions: float | None = None, keep_top: int | None = None):
        self.max_turns, self.second_table = max_turns, second_table
        nxt: dict = defaultdict(Counter)        # NEXT
        start: dict = defaultdict(Counter)      # START
        ev_all, ev_first, ev_last = Counter(), Counter(), Counter()
        stops = [[0, 0] for _ in range(COUNT_CAP + 1)]          # [stopped, did not stop] at each count
        words = []
        for r in fit:
            prev_last = "^"
            n = len(r.tokens)
            for i, t in enumerate(r.tokens):
                evs = wheel_parse(t)
                words.append((i, n, evs))
                start[prev_last][evs[0]] += 1
                turn = 1
                for k, (a, b) in enumerate(zip(evs, evs[1:] + [SPACE]), start=1):
                    # a word's second turn of the wheel has its own, shorter habits
                    nxt[(2, a) if second_table and turn > 1 else a][b] += 1
                    turn += is_wrap(a, b)
                    stops[min(k, COUNT_CAP)][0 if b == SPACE else 1] += 1
                    bucket = ev_first if i == 0 else ev_last if i == n - 1 else ev_all
                    bucket[b] += 1
                prev_last = evs[-1]
        if keep_top:        # keep only the most-used moves across START and NEXT together
            used = sorted([(c, "n", u, v) for u, row in nxt.items() for v, c in row.items()]
                          + [(c, "s", u, v) for u, row in start.items() for v, c in row.items()],
                          key=lambda t: -t[0])[:keep_top]
            keep_n, keep_s = defaultdict(Counter), defaultdict(Counter)
            for c, kind, u, v in used:
                (keep_n if kind == "n" else keep_s)[u][v] = c
            # a group that lost its row can only stop
            for u in nxt:
                if u not in keep_n:
                    keep_n[u][SPACE] = 1
            nxt, start = keep_n, keep_s or start
        self.next = {u: quantise(c, denom) for u, c in nxt.items()}
        self.start = {u: quantise(c, denom) for u, c in start.items()}
        self.any_start = quantise(sum(start.values(), Counter()), denom)
        n_next = sum(len(r) for r in self.next.values())
        n_start = sum(len(r) for r in self.start.values())
        if exceptions:
            self.next, n_next = compress(nxt, exceptions)
            # START: one general list of openings, plus exceptions by how the last word ended
            base = sum(start.values(), Counter())
            btot = sum(base.values())
            n_start = len(base)
            self.start = {}
            for u, row in start.items():
                tot = sum(row.values())
                new = {}
                for v, c0 in base.items():
                    default, actual = c0 / btot, row.get(v, 0) / tot
                    ratio = (actual + 1e-9) / (default + 1e-9)
                    if (ratio >= exceptions or ratio <= 1 / exceptions) and max(actual, default) * tot >= 4:
                        new[v] = actual
                        n_start += 1
                    else:
                        new[v] = default
                self.start[u] = {v: x for v, x in new.items() if x > 0}

        # LENGTH: how the odds of stopping, and of going round again, change with the
        # number of groups already written
        self.length = [1.0] * (COUNT_CAP + 1)
        self.again = [1.0] * (COUNT_CAP + 1)
        if use_length:
            exp_stop, exp_wrap = [0.0] * (COUNT_CAP + 1), [0.0] * (COUNT_CAP + 1)
            obs_stop, obs_wrap, seen = [0] * (COUNT_CAP + 1), [0] * (COUNT_CAP + 1), [0] * (COUNT_CAP + 1)
            for _, _, evs in words:
                turn = 1
                for k, a in enumerate(evs, start=1):
                    c = min(k, COUNT_CAP)
                    row = nxt[(2, a) if second_table and turn > 1 else a]
                    tot = sum(row.values())
                    exp_stop[c] += row[SPACE] / tot
                    exp_wrap[c] += sum(v for e, v in row.items() if is_wrap(a, e)) / tot
                    b = evs[k] if k < len(evs) else SPACE
                    obs_stop[c] += b == SPACE
                    wrapped = is_wrap(a, b)
                    obs_wrap[c] += wrapped
                    seen[c] += 1
                    turn += wrapped

            def odds_ratio(o, e, n):
                o, e = o / max(n, 1), e / max(n, 1)
                return round((o / (1 - o)) / (e / (1 - e)), 1) if 0 < o < 1 and 0 < e < 1 else 1.0

            for c in range(1, COUNT_CAP + 1):
                self.length[c] = odds_ratio(obs_stop[c], exp_stop[c], seen[c])
                self.again[c] = odds_ratio(obs_wrap[c], exp_wrap[c], seen[c])

        # LINE: events much commoner or rarer in the first / last word of a line than elsewhere
        self.line = {"f": {}, "l": {}}
        if use_line:
            tot_all = sum(ev_all.values())
            for cls, bucket in (("f", ev_first), ("l", ev_last)):
                tot = sum(bucket.values())
                for ev in set(bucket) | set(ev_all):
                    a, b = bucket[ev] + 1, ev_all[ev] + 1
                    ratio = (a / tot) / (b / tot_all)
                    if (ratio >= line_factor or ratio <= 1 / line_factor) and bucket[ev] + ev_all[ev] >= 40:
                        self.line[cls][ev] = round(ratio ** line_power, 1)
        self.parts = {"NEXT": n_next, "START": n_start,
                      "LENGTH": sum(1 for m in self.length + self.again if m != 1.0),
                      "LINE": sum(len(v) for v in self.line.values())}
        self.n_entries = sum(self.parts.values())

    def word(self, rng: random.Random, cls: str, prev_last) -> tuple[str, tuple]:
        row = self.start.get(prev_last) or self.any_start
        ev = rng.choices(list(row), list(row.values()))[0]
        w, k, turn = ev[1], 1, 1
        adj = self.line.get(cls, {})
        while True:
            row = (self.next.get((2, ev)) if self.second_table and turn > 1 else None) or self.next.get(ev)
            if not row:
                return w, ev
            keys = list(row)
            c = min(k, COUNT_CAP)
            weights = [row[v] * (self.length[c] if v == SPACE else self.again[c] if is_wrap(ev, v) else 1.0)
                       * adj.get(v, 1.0) for v in keys]
            if turn >= self.max_turns:          # the wheel may not go round again: drop moves to an earlier slot
                weights = [0.0 if is_wrap(ev, v) else x for v, x in zip(keys, weights)]
                if not any(weights):
                    return w, ev
            nx = rng.choices(keys, weights)[0]
            if nx == SPACE or k >= 14:          # the cap stops a rare glyph that can only follow itself
                return w, ev
            turn += is_wrap(ev, nx)
            w += nx[1]
            ev = nx
            k += 1


def tilted(model: "CompactWheel", rng: random.Random, spread: float) -> "CompactWheel":
    """The wheel as one page would use it: every glyph group a bit more or less
    liked than usual (one random factor per group, log-normal with mean 1)."""
    import copy
    units = {v for row in model.next.values() for v in row if v != SPACE} | {v for row in model.start.values() for v in row}
    mult = {u: math.exp(rng.gauss(-spread * spread / 2, spread)) for u in units}

    def tilt(row):
        new = {v: x * mult.get(v, 1.0) for v, x in row.items()}
        tot = sum(new.values())
        return {v: x / tot for v, x in new.items()}

    m = copy.copy(model)
    m.next = {k: tilt(r) for k, r in model.next.items()}
    m.start = {k: tilt(r) for k, r in model.start.items()}
    m.any_start = tilt(model.any_start)
    return m


def make(denom: int | None = None, drift: float = 0.0, **kw):
    def gen(fit, slots, rng):
        base = CompactWheel(fit, denom, **kw)
        model, page = base, None
        out = []
        for sl in slots:
            if drift and sl.page != page:
                page, model = sl.page, tilted(base, rng, drift)
            prev = "^"
            line = []
            for i in range(sl.n_tokens):
                cls = "f" if i == 0 else "l" if i == sl.n_tokens - 1 else "m"
                w, prev = model.word(rng, cls, prev)
                line.append(w)
            out.append(line)
        return out, base.n_entries + (1 if drift else 0)
    return gen


ENTRIES = {
    "oracle (real text)": generators.oracle,
    "big wheel": generators.wheel_counted_pos,
    "compact, full tables": make(None, line_power=0.8),
    "compact, 100 chances": make(100, line_power=0.8),
    "compact, two dice (36)": make(36, line_power=0.8),
    "top 700 moves": make(None, line_power=0.8, keep_top=700, use_length=False),
    "top 315 moves": make(None, line_power=0.8, keep_top=315, use_length=False),
    "top 200 moves": make(None, line_power=0.8, keep_top=200, use_length=False),
    "top 110 moves": make(None, line_power=0.8, keep_top=110, use_length=False),
}

if __name__ == "__main__":
    tournament.evaluate(ENTRIES, n_seeds=3, out_name="round9")
