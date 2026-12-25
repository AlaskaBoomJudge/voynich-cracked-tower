"""Option C analysis: does the text track the drawings? See option_c/PROTOCOL.md.

    python -I src/option_c_test.py --selftest     pipeline check on fake codes
    python -I src/option_c_test.py                real run on option_c/codes.csv
"""
from __future__ import annotations

import csv
import json
import math
import random
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # scripts run with python -I

import cipher  # noqa: E402
import slot_order as S  # noqa: E402
import voynich  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "option_c"
FEATURES = ["root", "leaf_shape", "leaf_place", "flowers", "flower_colour", "stems",
            "root_paint", "blue_paint", "red_paint"]
BINARY = {
    "root fibrous": ("root", {"fibrous"}), "root tap": ("root", {"tap"}), "root bulb": ("root", {"bulb"}),
    "leaf entire": ("leaf_shape", {"entire"}), "leaf lobed": ("leaf_shape", {"lobed"}),
    "leaf divided": ("leaf_shape", {"divided"}), "leaves basal": ("leaf_place", {"basal"}),
    "flowers present": ("flowers", {"one", "several"}), "flowers several": ("flowers", {"several"}),
    "flower blue": ("flower_colour", {"blue"}), "flower red": ("flower_colour", {"red"}),
    "stems several": ("stems", {"several"}), "root painted": ("root_paint", {"painted"}),
    "blue paint": ("blue_paint", {"yes"}), "red paint": ("red_paint", {"yes"}),
}
N_PERM = 2000
MIN_STATE = 8       # pages needed in each state of a binary variable
MIN_WORD = 6        # pages a word must be present on, and absent from


# ---------------------------------------------------------------- data

def load_pages() -> list[dict]:
    return json.loads((OUT / "pages.json").read_text())


def page_tokens() -> dict[str, list[str]]:
    out: dict[str, list[str]] = {}
    for ln in voynich.load():
        out.setdefault(ln.page, []).extend(w for w in ln.tokens if voynich.is_clean(w))
    return out


def load_codes(path: Path) -> dict[str, dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as f:
        return {row["page"]: row for row in csv.DictReader(f)}


def part_vector(tokens: list[str]) -> Counter:
    v: Counter = Counter()
    for w in tokens:
        v[("p", S.sig(w, cipher.PREFIX))] += 1
        v[("c", S.sig(w, cipher.CORE))] += 1
        v[("t", S.sig(w, cipher.TAIL))] += 1
    return v


def cosine(a: Counter, b: Counter) -> float:
    dot = sum(v * b.get(k, 0) for k, v in a.items())
    na = math.sqrt(sum(v * v for v in a.values()))
    nb = math.sqrt(sum(v * v for v in b.values()))
    return dot / (na * nb) if na and nb else 0.0


def pearson(xs: list[float], ys: list[float]) -> float:
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    sxx = sum((x - mx) ** 2 for x in xs)
    syy = sum((y - my) ** 2 for y in ys)
    return sxy / math.sqrt(sxx * syy) if sxx and syy else 0.0


# ---------------------------------------------------------------- nulls

def strata_of(pages: list[dict]) -> dict[tuple, list[int]]:
    st: dict[tuple, list[int]] = {}
    for i, p in enumerate(pages):
        st.setdefault((p["language"], p["hand"]), []).append(i)
    return st


def null_orders(pages: list[dict], kind: str, n: int, rng: random.Random) -> list[list[int]]:
    """Each order says which page's drawing codes are assigned to each page."""
    st = strata_of(pages)
    out = []
    for _ in range(n):
        order = list(range(len(pages)))
        for idx in st.values():
            if kind == "permute":
                src = idx[:]
                rng.shuffle(src)
            else:                                   # rotate along page order
                k = rng.randrange(1, len(idx)) if len(idx) > 1 else 0
                src = idx[k:] + idx[:k]
            for dst, s in zip(idx, src):
                order[dst] = s
        out.append(order)
    return out


def p_value(obs: float, null: list[float]) -> float:
    return (1 + sum(v >= obs for v in null)) / (1 + len(null))


# ---------------------------------------------------------------- P1

def drawing_similarity(a: dict, b: dict) -> float | None:
    same = comparable = 0
    for f in FEATURES:
        if a[f] != "unclear" and b[f] != "unclear":
            comparable += 1
            same += a[f] == b[f]
    return same / comparable if comparable else None


def p1(pages, codes, text_sim, orders_by_kind) -> dict:
    st = strata_of(pages)
    pairs = [(i, j) for idx in st.values() for a, i in enumerate(idx) for j in idx[a + 1:]]
    names = [p["page"] for p in pages]

    def stat(order):
        xs, ys = [], []
        for i, j in pairs:
            d = drawing_similarity(codes[names[order[i]]], codes[names[order[j]]])
            if d is not None:
                xs.append(d)
                ys.append(text_sim[(i, j)])
        return pearson(xs, ys)

    # nearest neighbours: are the 3 most text-similar pages drawn more alike than average?
    nearest = {}
    for idx in st.values():
        for i in idx:
            others = sorted((j for j in idx if j != i), key=lambda j: -text_sim[(min(i, j), max(i, j))])
            nearest[i] = others[:3]

    def nn_stat(order):
        vals = [d for i, js in nearest.items() for j in js
                if (d := drawing_similarity(codes[names[order[i]]], codes[names[order[j]]])) is not None]
        return sum(vals) / len(vals)

    ident = list(range(len(pages)))
    obs, obs_nn = stat(ident), nn_stat(ident)
    out = {"r": obs, "nn": obs_nn}
    for k, orders in orders_by_kind.items():
        out[f"p_{k}"] = p_value(obs, [stat(o) for o in orders])
        null_nn = [nn_stat(o) for o in orders]
        out[f"p_nn_{k}"] = p_value(obs_nn, null_nn)
        out[f"nn_chance_{k}"] = sum(null_nn) / len(null_nn)
    return out


# ---------------------------------------------------------------- P2

def popcount(x: int) -> int:
    return bin(x).count("1")


def p2(pages, codes, unit_sets: list[set], orders_by_kind, stratum=("A", "1")) -> dict:
    """unit_sets[i] is the set of text units (words or cores) on page i."""
    idx = strata_of(pages)[stratum]
    names = [pages[i]["page"] for i in idx]
    n = len(idx)
    pos = {i: k for k, i in enumerate(idx)}
    # text units as page bitmasks
    counts = Counter(u for i in idx for u in unit_sets[i])
    units = [u for u, c in counts.items() if MIN_WORD <= c <= n - MIN_WORD]
    umask = {u: sum(1 << pos[i] for i in idx if u in unit_sets[i]) for u in units}

    def feature_masks(order):
        """binary variable -> (mask of pages with the feature, mask of pages where it is known)."""
        out = {}
        for name, (feat, values) in BINARY.items():
            yes = known = 0
            for k, i in enumerate(idx):
                v = codes[names_all[order[i]]][feat]
                if v != "unclear":
                    known |= 1 << k
                    if v in values:
                        yes |= 1 << k
            out[name] = (yes, known)
        return out

    names_all = [p["page"] for p in pages]
    real = feature_masks(list(range(len(pages))))
    usable = [f for f, (yes, known) in real.items()
              if popcount(yes) >= MIN_STATE and popcount(known) - popcount(yes) >= MIN_STATE]

    def scan(masks):
        hits, best, table = 0, 0.0, []
        for f in usable:
            yes, known = masks[f]
            nk, n1 = popcount(known), popcount(yes)
            if n1 == 0 or n1 == nk or nk < 2:
                continue
            for u in units:
                m = umask[u] & known
                m1 = popcount(m)
                if m1 == 0 or m1 == nk:
                    continue
                a = popcount(m & yes)
                mean = n1 * m1 / nk
                var = n1 * m1 * (nk - n1) * (nk - m1) / (nk * nk * (nk - 1))
                z = (a - mean) / math.sqrt(var)
                if abs(z) >= 3:
                    hits += 1
                if abs(z) > best:
                    best = abs(z)
                table.append((z, f, u, a, round(mean, 1), n1, m1))
        return hits, best, table

    hits, best, table = scan(real)
    res = {"n_pages": n, "variables": usable, "units": len(units), "hits": hits, "max_z": best}
    for kind, orders in orders_by_kind.items():
        nh, nb = [], []
        for o in orders:
            h, b, _ = scan(feature_masks(o))
            nh.append(h)
            nb.append(b)
        res[f"p_hits_{kind}"] = p_value(hits, nh)
        res[f"p_max_{kind}"] = p_value(best, nb)
        res[f"null_hits_mean_{kind}"] = sum(nh) / len(nh)
    table.sort(key=lambda t: -abs(t[0]))
    res["top"] = [(round(z, 2), f, u if isinstance(u, str) else "".join(u) or "-", a, mean, n1, m1)
                  for z, f, u, a, mean, n1, m1 in table[:12]]
    return res


# ---------------------------------------------------------------- run

def run(pages, codes, label: str, n_perm: int = N_PERM) -> dict:
    toks = page_tokens()
    names = [p["page"] for p in pages]
    words = [set(toks[n]) for n in names]
    cores = [{S.sig(w, cipher.CORE) for w in toks[n]} for n in names]
    parts = [part_vector(toks[n]) for n in names]
    st = strata_of(pages)
    pairs = [(i, j) for idx in st.values() for a, i in enumerate(idx) for j in idx[a + 1:]]
    jac = {(i, j): len(words[i] & words[j]) / len(words[i] | words[j]) for i, j in pairs}
    cos = {(i, j): cosine(parts[i], parts[j]) for i, j in pairs}

    rng = random.Random(0)
    orders = {"permute": null_orders(pages, "permute", n_perm, rng),
              "rotate": null_orders(pages, "rotate", n_perm, rng)}
    small = {k: v[: max(200, n_perm // 4)] for k, v in orders.items()}       # P2 is slower
    res = {
        "P1 word overlap": p1(pages, codes, jac, orders),
        "P1 word parts": p1(pages, codes, cos, orders),
        "P2 words": p2(pages, codes, words, small),
        "P2 cores": p2(pages, codes, cores, small),
    }
    print(f"== {label}")
    for k in ("P1 word overlap", "P1 word parts"):
        r = res[k]
        print(f"  {k:16s} r = {r['r']:+.3f}   p permute {r['p_permute']:.4f}   p rotate {r['p_rotate']:.4f}"
              f"   | nearest-3 drawing match {r['nn']:.3f} (chance {r['nn_chance_permute']:.3f})"
              f"  p permute {r['p_nn_permute']:.4f}  p rotate {r['p_nn_rotate']:.4f}")
    for k in ("P2 words", "P2 cores"):
        r = res[k]
        print(f"  {k:16s} {r['units']} units x {len(r['variables'])} variables on {r['n_pages']} pages: "
              f"hits {r['hits']} (chance {r['null_hits_mean_permute']:.1f})  "
              f"p permute {r['p_hits_permute']:.4f}  p rotate {r['p_hits_rotate']:.4f}   "
              f"max |z| {r['max_z']:.2f}  p permute {r['p_max_permute']:.4f}  p rotate {r['p_max_rotate']:.4f}")
    return res


def selftest() -> None:
    pages = load_pages()
    toks = page_tokens()
    names = [p["page"] for p in pages]
    rng = random.Random(42)
    value_pool = {
        "root": ["fibrous"] * 4 + ["tap"] * 3 + ["bulb"] * 2 + ["thick"], "leaf_shape": ["entire"] * 4 + ["lobed"] * 3 + ["divided"] * 3,
        "leaf_place": ["basal"] * 4 + ["stem"] * 5 + ["both"], "flowers": ["none"] * 3 + ["one"] * 3 + ["several"] * 4,
        "flower_colour": ["blue"] * 3 + ["red"] * 2 + ["pale"] * 3 + ["none"] * 2, "stems": ["one"] * 6 + ["several"] * 4,
        "root_paint": ["painted"] * 6 + ["plain"] * 4, "blue_paint": ["yes"] * 4 + ["no"] * 6, "red_paint": ["yes"] * 3 + ["no"] * 7,
    }
    fake = {n: {f: rng.choice(v) for f, v in value_pool.items()} for n in names}
    run(pages, fake, "selftest A: random codes (expect nothing)", n_perm=400)

    # plant one link: in stratum A/1, the root is fibrous on 80% of pages carrying a mid-frequency word
    a_pages = [p["page"] for p in pages if (p["language"], p["hand"]) == ("A", "1")]
    freq = Counter(w for n in a_pages for w in set(toks[n]))
    word = min(freq, key=lambda w: abs(freq[w] - 0.3 * len(a_pages)))
    planted = {n: dict(c) for n, c in fake.items()}
    for n in a_pages:
        has = word in toks[n]
        planted[n]["root"] = "fibrous" if (has and rng.random() < 0.8) or (not has and rng.random() < 0.1) else "tap"
    res = run(pages, planted, f"selftest B: planted link, root fibrous <-> word '{word}' on {freq[word]} pages (expect max |z| to fire)", n_perm=400)
    print("  top pair:", res["P2 words"]["top"][0])

    # plant a broad link: drawing codes copied between pages with similar text
    broad = {n: dict(c) for n, c in fake.items()}
    for i, n in enumerate(a_pages):
        best = max((m for m in a_pages[:i]), default=None,
                   key=lambda m: len(set(toks[n]) & set(toks[m])) / len(set(toks[n]) | set(toks[m])))
        if best and rng.random() < 0.6:
            broad[n] = dict(broad[best])
    run(pages, broad, "selftest C: drawings copied from the most text-similar earlier page 60% of the time (expect P1 to fire)", n_perm=400)


def main() -> None:
    if "--selftest" in sys.argv:
        selftest()
        return
    pages = load_pages()
    codes = load_codes(OUT / "codes.csv")
    missing = [p["page"] for p in pages if p["page"] not in codes]
    if missing:
        raise SystemExit(f"codes missing for {len(missing)} pages, e.g. {missing[:5]}")
    res = run(pages, codes, "real codes")
    for k in ("P2 words", "P2 cores"):
        print(f"  top pairs, {k} (z, variable, unit, both, expected, pages with variable, pages with unit):")
        for row in res[k]["top"][:8]:
            print("    ", row)
    (OUT / "results.json").write_text(json.dumps(res, indent=1, default=str))


if __name__ == "__main__":
    main()
