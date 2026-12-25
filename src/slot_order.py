"""Does any part of the word carry order from one word to the next?

A cipher that spells one letter per word in some group of slots must leak the
plaintext's letter-to-letter order into those slots: what sits in the message
slots of one word predicts what sits in the message slots of the next. This
script measures that leak on a properly sampled scale (a few dozen signatures
per group, not thousands of word types).

For each pair (group in word t, group in word t+1) it reports the mutual
information in bits beyond a within-line shuffle, and how many shuffle standard
deviations that is.

    python -I src/slot_order.py
"""
from __future__ import annotations

import json
import math
import random
import statistics
import sys
from collections import Counter
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # scripts run with python -I

import cipher  # noqa: E402
import generators  # noqa: E402
import tournament  # noqa: E402
from fingerprint import mutual_information  # noqa: E402

GROUPS = {"prefix": cipher.PREFIX, "core": cipher.CORE, "tail": cipher.TAIL}
CAP = 40
N_SHUFFLE = 50


def _coded(lines, group) -> list[list[int]]:
    sigs = [[cipher.signature(w, group) for w in ln] for ln in lines]
    top = {s: i for i, (s, _) in enumerate(Counter(x for ln in sigs for x in ln).most_common(CAP))}
    return [[top.get(s, -1) for s in ln] for ln in sigs]


def _mi(a: list[list[int]], b: list[list[int]]) -> float:
    pairs: Counter = Counter()
    for la, lb in zip(a, b):
        for x, y in zip(la, lb[1:]):
            pairs[(x, y)] += 1
    return mutual_information(pairs)


def slot_order(lines, seed: int = 0) -> dict[str, tuple[float, float]]:
    lines = [ln for ln in lines if len(ln) > 1]
    coded = {g: _coded(lines, s) for g, s in GROUPS.items()}
    rng = random.Random(seed)
    perms = [[rng.sample(range(len(ln)), len(ln)) for ln in lines] for _ in range(N_SHUFFLE)]
    out = {}
    for ga in GROUPS:
        for gb in GROUPS:
            obs = _mi(coded[ga], coded[gb])
            null = []
            for perm in perms:
                a = [[ln[i] for i in p] for ln, p in zip(coded[ga], perm)]
                b = [[ln[i] for i in p] for ln, p in zip(coded[gb], perm)]
                null.append(_mi(a, b))
            mu, sd = statistics.mean(null), statistics.stdev(null)
            out[f"{ga}>{gb}"] = (obs - mu, (obs - mu) / sd if sd else 0.0)
    return out


def repeat_split(lines, group, seed: int = 0) -> tuple[float, float, float]:
    """Same group in adjacent words: is the order just repetition?

    Returns (repeat rate / shuffled repeat rate,
             excess bits over shuffle using only pairs that differ,
             its shuffle z).
    A letter cipher leaks order mostly between different signatures; a habit of
    echoing the previous word shows up as repeats.
    """
    lines = [ln for ln in lines if len(ln) > 1]
    coded = _coded(lines, group)

    def stats(c):
        pairs: Counter = Counter()
        same = total = 0
        for ln in c:
            for x, y in zip(ln, ln[1:]):
                total += 1
                if x == y:
                    same += 1
                else:
                    pairs[(x, y)] += 1
        return same / total, mutual_information(pairs)

    obs_rep, obs_mi = stats(coded)
    rng = random.Random(seed)
    reps, mis = [], []
    for _ in range(N_SHUFFLE):
        r, m = stats([rng.sample(ln, len(ln)) for ln in coded])
        reps.append(r)
        mis.append(m)
    mu, sd = statistics.mean(mis), statistics.stdev(mis)
    return obs_rep / statistics.mean(reps), obs_mi - mu, (obs_mi - mu) / sd


def _asymmetry(pairs: Counter) -> float:
    """Bits per pair by which x>y and y>x counts differ (0 if order is symmetric)."""
    n = sum(pairs.values())
    tot = 0.0
    for (x, y), c in pairs.items():
        tot += c * math.log2(2 * c / (c + pairs.get((y, x), 0)))
    return tot / n if n else 0.0


def directional(lines, pages, group, seed: int = 0) -> dict[str, tuple[float, float]]:
    """Order between DIFFERENT signatures of one group in adjacent words, against
    two nulls:
      line: shuffle words within their line (keeps line vocabulary, loses position)
      page: swap words between lines of the same page at the same position
            (keeps position habits and page vocabulary, loses the line)
    Reports order (bits beyond the null) and asymmetry (how far x>y differs from
    y>x). Echoing a similar word is symmetric; spelling a language is not.
    """
    keep = [i for i, ln in enumerate(lines) if len(ln) > 1]
    coded = [c for c in _coded([lines[i] for i in keep], group)]
    pg = [pages[i] for i in keep]

    def stats(c):
        pairs: Counter = Counter()
        for ln in c:
            for x, y in zip(ln, ln[1:]):
                if x != y:
                    pairs[(x, y)] += 1
        return mutual_information(pairs), _asymmetry(pairs)

    def page_shuffle(rng):
        buckets: dict[tuple, list] = {}
        for li, ln in enumerate(coded):
            for k, v in enumerate(ln):
                buckets.setdefault((pg[li], min(k, 5), k == len(ln) - 1), []).append((li, k, v))
        out = [list(ln) for ln in coded]
        for cells in buckets.values():
            vals = [v for _, _, v in cells]
            rng.shuffle(vals)
            for (li, k, _), v in zip(cells, vals):
                out[li][k] = v
        return out

    obs = stats(coded)
    rng = random.Random(seed)
    res = {}
    for null, fn in (("line", lambda: [rng.sample(ln, len(ln)) for ln in coded]),
                     ("page", lambda: page_shuffle(rng))):
        draws = [stats(fn()) for _ in range(N_SHUFFLE)]
        for j, what in enumerate(("order", "asym")):
            vals = [d[j] for d in draws]
            mu, sd = statistics.mean(vals), statistics.stdev(vals)
            res[f"{what}/{null}"] = (obs[j] - mu, (obs[j] - mu) / sd if sd else 0.0)
    return res


@lru_cache(maxsize=None)
def sig(word: str, group: frozenset) -> tuple:
    return cipher.signature(word, group)


@lru_cache(maxsize=None)
def last_unit(word: str) -> str:
    return generators.wheel_parse(word)[-1][1]


@lru_cache(maxsize=None)
def n_units(word: str) -> int:
    return len(generators.wheel_parse(word))


def capped(lines, fn, cap: int = CAP):
    """Wrap a word->class function so only the `cap` commonest classes stay distinct."""
    top = {c for c, _ in Counter(fn(w) for ln in lines for w in ln).most_common(cap)}
    return lambda w: fn(w) if fn(w) in top else "other"


# What is held fixed when the next word's cores are swapped (page is always added).
def cell_boundary(ln, k):
    return (last_unit(ln[k]), sig(ln[k + 1], cipher.PREFIX))


def cell_tail(ln, k):
    return (sig(ln[k], cipher.TAIL), sig(ln[k + 1], cipher.PREFIX))


def cell_position(ln, k):
    return cell_boundary(ln, k) + (min(k, 10), k + 2 == len(ln))


def cell_length(ln, k):
    return cell_boundary(ln, k) + (min(n_units(ln[k]), 7),)


def cell_rest(ln, k):
    return (sig(ln[k], cipher.PREFIX), sig(ln[k], cipher.TAIL), sig(ln[k + 1], cipher.PREFIX))


def cell_all_but_cores(ln, k):
    return cell_rest(ln, k) + (sig(ln[k + 1], cipher.TAIL),)


def bypass(lines, pages, code=None, cell=cell_boundary, seed: int = 0, n_shuffle: int = 100):
    """Does a feature of one word (default: its core) inform the same feature of
    the next word BEYOND what the null holds fixed?

    Null: within each page, and among adjacent word pairs that agree on `cell`,
    the next-word values are swapped. The default cell fixes the boundary: the
    last unit of word t and the prefix of word t+1.
    Returns (excess bits, z, share of pairs that could be swapped).
    """
    code = code or capped(lines, lambda w: sig(w, cipher.CORE))
    left, right, cells = [], [], []
    for i, ln in enumerate(lines):
        if len(ln) < 2:
            continue
        cs = [code(w) for w in ln]
        for k in range(len(ln) - 1):
            left.append(cs[k])
            right.append(cs[k + 1])
            cells.append((pages[i],) + cell(ln, k))
    groups: dict[tuple, list[int]] = {}
    for j, c in enumerate(cells):
        groups.setdefault(c, []).append(j)
    movable = [ix for ix in groups.values() if len(ix) > 1]

    obs = mutual_information(Counter(zip(left, right)))
    rng = random.Random(seed)
    null = []
    for _ in range(n_shuffle):
        r = list(right)
        for ix in movable:
            vals = [right[j] for j in ix]
            rng.shuffle(vals)
            for j, v in zip(ix, vals):
                r[j] = v
        null.append(mutual_information(Counter(zip(left, r))))
    mu, sd = statistics.mean(null), statistics.stdev(null)
    return obs - mu, (obs - mu) / sd if sd else 0.0, sum(map(len, movable)) / len(left)


def main() -> None:
    fit, held = tournament.split(tournament.rows())
    slots = tournament.layout(held)
    texts = {
        "real manuscript (held half)": [r.tokens for r in held],
        "real manuscript (fit half)": [r.tokens for r in fit],
        "wheel, no message": generators.wheel_counted_pos(fit, slots, random.Random(1))[0],
    }
    for name in ("cipher: core", "cipher: core, random", "cipher: tail", "cipher: prefix+core"):
        texts[name] = cipher.ENTRIES[name](fit, slots, random.Random(1))[0]

    pairs = [f"{a}>{b}" for a in GROUPS for b in GROUPS]
    results = {}
    print("excess bits (shuffle z)   word t > word t+1")
    print(f"{'':30s}" + "".join(f"{p:>16s}" for p in pairs))
    for name, lines in texts.items():
        r = slot_order(lines)
        results[name] = r
        print(f"{name:30s}" + "".join(f"{r[p][0]:8.3f} ({r[p][1]:4.0f})" for p in pairs))

    print()
    print("same group in adjacent words: repeats vs order between different signatures")
    print(f"{'':30s}" + "".join(f"{g + ' rep x':>12s}{g + ' diff bits (z)':>22s}" for g in ("core", "tail")))
    for name, lines in texts.items():
        row = ""
        for g in ("core", "tail"):
            rep, ex, z = repeat_split(lines, GROUPS[g])
            results[name][f"{g}_repeat_ratio"] = rep
            results[name][f"{g}_diff_excess"] = (ex, z)
            row += f"{rep:12.2f}{ex:14.3f} ({z:4.0f}) "
        print(f"{name:30s}{row}")

    page_of = {"real manuscript (fit half)": [r.page for r in fit]}
    held_pages = [sl.page for sl in slots]
    cols = ["order/line", "order/page", "asym/line", "asym/page"]
    for g in ("core", "tail"):
        print()
        print(f"{g}: order between different signatures, bits beyond null (z)")
        print(f"{'':30s}" + "".join(f"{c:>16s}" for c in cols))
        for name, lines in texts.items():
            d = directional(lines, page_of.get(name, held_pages), GROUPS[g])
            results[name][f"{g}_directional"] = d
            print(f"{name:30s}" + "".join(f"{d[c][0]:8.3f} ({d[c][1]:4.0f})" for c in cols))

    print()
    print("core > core link that bypasses the word boundary: bits beyond null (z)")
    for name, lines in texts.items():
        ex, z, _ = bypass(lines, page_of.get(name, held_pages))
        results[name]["core_bypass"] = (ex, z)
        print(f"{name:30s}{ex:8.3f} ({z:4.0f})")
    tournament.RESULTS.mkdir(exist_ok=True)
    (tournament.RESULTS / "slot_order.json").write_text(json.dumps(results, indent=1))


if __name__ == "__main__":
    main()


def lag_profile(lines, code=None, lags=(1, 2, 3, 4), seed: int = 0, n_shuffle: int = 100,
                differing_only: bool = False):
    """Link between a word and the word `lag` places later, using only words that
    are neither first nor last in their line, against a shuffle of those interior
    words within their own line.

    The null keeps every line's contents and its edge words exactly. A true
    word-to-word sequence shows at lag 1 and fades fast. A line's passing
    preference for some word type shows about equally at every lag.
    Returns {lag: (excess bits, z)} plus {"asym": (bits, z)} for lag 1.
    """
    code = code or capped(lines, lambda w: sig(w, cipher.CORE))
    inner = [[code(w) for w in ln[1:-1]] for ln in lines if len(ln) >= 5]

    def stats(c):
        out = []
        for lag in lags:
            pairs: Counter = Counter()
            for ln in c:
                for x, y in zip(ln, ln[lag:]):
                    if not (differing_only and x == y):
                        pairs[(x, y)] += 1
            out.append(mutual_information(pairs))
            if lag == 1:
                asym = _asymmetry(pairs)
        return out + [asym]

    obs = stats(inner)
    rng = random.Random(seed)
    draws = [stats([rng.sample(ln, len(ln)) for ln in inner]) for _ in range(n_shuffle)]
    res = {}
    for j, name in enumerate(list(lags) + ["asym"]):
        vals = [d[j] for d in draws]
        mu, sd = statistics.mean(vals), statistics.stdev(vals)
        res[name] = (obs[j] - mu, (obs[j] - mu) / sd if sd else 0.0)
    return res


def conditional_link(lines, given, code=None, seed: int = 0, n_shuffle: int = 100):
    """Lag-1 link between interior words, measured separately within each value
    of `given(word t)` and averaged. Same within-line null as lag_profile.

    If everything word t tells word t+1 passes through `given` (for example how
    word t ends), this is zero.  Returns (excess bits, z).
    """
    code = code or capped(lines, lambda w: sig(w, cipher.CORE))
    g = capped(lines, given, 30)
    inner = [[(code(w), g(w)) for w in ln[1:-1]] for ln in lines if len(ln) >= 5]

    def stat(c):
        strata: dict = {}
        for ln in c:
            for (x, s), (y, _) in zip(ln, ln[1:]):
                strata.setdefault(s, Counter())[(x, y)] += 1
        n = sum(sum(p.values()) for p in strata.values())
        return sum(sum(p.values()) / n * mutual_information(p) for p in strata.values())

    obs = stat(inner)
    rng = random.Random(seed)
    null = [stat([rng.sample(ln, len(ln)) for ln in inner]) for _ in range(n_shuffle)]
    mu, sd = statistics.mean(null), statistics.stdev(null)
    return obs - mu, (obs - mu) / sd if sd else 0.0
