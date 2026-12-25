"""Statistical fingerprint of a tokenised text.

Input is always `lines`: a list of lines, each a list of tokens, each token a
string of single-character glyphs. The Voynich text, the control texts and every
candidate generator are measured through this one function.

Definitions follow Rozanova & Temerev (arXiv 2608.17096) where they give one:
  - glyph entropies on the stream with spaces and line breaks removed
  - adjacent-token mutual information with a 2,000-type cap, minus the mean of
    within-line shuffles, as a share of capped token entropy
  - edge-glyph mutual information (last glyph of a token, first glyph of the
    next), with the same shuffle correction
"""
from __future__ import annotations

import math
import random
from collections import Counter

Lines = list[list[str]]


def entropy(counter: Counter) -> float:
    n = sum(counter.values())
    return -sum(c / n * math.log2(c / n) for c in counter.values() if c)


def mutual_information(pairs: Counter) -> float:
    """Plug-in MI in bits from a Counter of (x, y) pairs."""
    left: Counter = Counter()
    right: Counter = Counter()
    for (a, b), c in pairs.items():
        left[a] += c
        right[b] += c
    return entropy(left) + entropy(right) - entropy(pairs)


def glyph_entropies(lines: Lines) -> tuple[float, float, float]:
    """(H1, H2 over the whole stream, H2 using only within-token transitions)."""
    uni: Counter = Counter()
    big: Counter = Counter()
    big_in: Counter = Counter()
    prev = None
    for line in lines:
        for tok in line:
            for i, g in enumerate(tok):
                uni[g] += 1
                if prev is not None:
                    big[(prev, g)] += 1
                    if i > 0:
                        big_in[(prev, g)] += 1
                prev = g

    def cond(b: Counter) -> float:
        first: Counter = Counter()
        for (a, _), c in b.items():
            first[a] += c
        return entropy(b) - entropy(first)

    return entropy(uni), cond(big), cond(big_in)


def within_one_edit(a: str, b: str) -> bool:
    if a == b:
        return True
    la, lb = len(a), len(b)
    if abs(la - lb) > 1:
        return False
    if la > lb:
        a, b, la, lb = b, a, lb, la
    i = 0
    while i < la and a[i] == b[i]:
        i += 1
    if la == lb:
        return a[i + 1:] == b[i + 1:]
    return a[i:] == b[i + 1:]


def _order_stats(lines: Lines, ids: dict[str, int]) -> tuple[float, float, float]:
    """(token MI, edge-glyph MI, share of adjacent pairs within one edit)."""
    tok_pairs: Counter = Counter()
    edge_pairs: Counter = Counter()
    near = 0
    total = 0
    for line in lines:
        for a, b in zip(line, line[1:]):
            tok_pairs[(ids.get(a, -1), ids.get(b, -1))] += 1
            edge_pairs[(a[-1], b[0])] += 1
            near += within_one_edit(a, b)
            total += 1
    if not total:
        return 0.0, 0.0, 0.0
    return mutual_information(tok_pairs), mutual_information(edge_pairs), near / total


def _js_divergence(p: Counter, q: Counter) -> float:
    keys = set(p) | set(q)
    np_, nq = sum(p.values()), sum(q.values())
    if not np_ or not nq:
        return 0.0
    m: Counter = Counter()
    for k in keys:
        m[k] = p[k] / np_ + q[k] / nq
    hp = entropy(p)
    hq = entropy(q)
    hm = -sum(v / 2 * math.log2(v / 2) for v in m.values() if v)
    return hm - (hp + hq) / 2


def fingerprint(lines: Lines, n_shuffle: int = 100, cap: int = 2000, seed: int = 0) -> dict[str, float]:
    lines = [ln for ln in lines if ln]
    tokens = [t for ln in lines for t in ln]
    n = len(tokens)
    freq = Counter(tokens)
    ranked = [w for w, _ in freq.most_common()]
    ids = {w: i for i, w in enumerate(ranked[:cap])}

    h1, h2, h2_in = glyph_entropies(lines)

    # vocabulary
    types = len(freq)
    singletons = sum(1 for c in freq.values() if c == 1)
    top50 = sum(c for _, c in freq.most_common(50)) / n

    # Zipf slope: least-squares fit of log f on log rank over ranks 1..min(1000, types)
    k = min(1000, types)
    xs = [math.log(r) for r in range(1, k + 1)]
    ys = [math.log(freq[w]) for w in ranked[:k]]
    mx, my = sum(xs) / k, sum(ys) / k
    zipf = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)

    # word length
    lens = [len(t) for t in tokens]
    mean_len = sum(lens) / n
    var_len = sum((x - mean_len) ** 2 for x in lens) / n
    type_lens = [len(w) for w in freq]
    mean_type_len = sum(type_lens) / types

    # order: observed minus within-line shuffle baseline
    capped: Counter = Counter(ids.get(t, -1) for t in tokens)
    h_tok = entropy(capped)
    h_first = entropy(Counter(t[0] for t in tokens))
    obs_tok, obs_edge, obs_near = _order_stats(lines, ids)
    rng = random.Random(seed)
    sh_tok = sh_edge = sh_near = 0.0
    for _ in range(n_shuffle):
        shuffled = [rng.sample(ln, len(ln)) for ln in lines]
        a, b, c = _order_stats(shuffled, ids)
        sh_tok += a
        sh_edge += b
        sh_near += c
    sh_tok /= n_shuffle
    sh_edge /= n_shuffle
    sh_near /= n_shuffle

    # line-position effects: how different are glyphs at line edges from elsewhere
    first_initial: Counter = Counter()
    first_other: Counter = Counter()
    last_final: Counter = Counter()
    last_other: Counter = Counter()
    for ln in lines:
        if len(ln) < 3:
            continue
        for i, t in enumerate(ln):
            (first_initial if i == 0 else first_other)[t[0]] += 1
            (last_final if i == len(ln) - 1 else last_other)[t[-1]] += 1

    return {
        "tokens": n,
        "glyphs": sum(lens),
        "alphabet": len({g for t in freq for g in t}),
        "h1": h1,
        "h2": h2,
        "h2_within": h2_in,
        "types": types,
        "singleton_share": singletons / types,
        "top50_coverage": top50,
        "zipf_slope": zipf,
        "mean_token_len": mean_len,
        "var_token_len": var_len,
        "mean_type_len": mean_type_len,
        "token_mi_excess": obs_tok - sh_tok,
        "token_mi_share": (obs_tok - sh_tok) / h_tok if h_tok else 0.0,
        "edge_mi_excess": obs_edge - sh_edge,
        "edge_mi_share": (obs_edge - sh_edge) / h_first if h_first else 0.0,
        "near_repeat_rate": obs_near,
        "near_repeat_ratio": obs_near / sh_near if sh_near else 0.0,
        "line_start_js": _js_divergence(first_initial, first_other),
        "line_end_js": _js_divergence(last_final, last_other),
    }


def reflow(tokens: list[str], template: list[int]) -> Lines:
    """Cut a flat token list into lines whose lengths follow `template`."""
    out: Lines = []
    i = 0
    for n in template:
        if i >= len(tokens):
            break
        out.append(tokens[i:i + n])
        i += n
    return out


def show(name: str, fp: dict[str, float]) -> None:
    print(f"== {name}")
    for k, v in fp.items():
        print(f"  {k:18s} {v:.4f}" if isinstance(v, float) else f"  {k:18s} {v}")
