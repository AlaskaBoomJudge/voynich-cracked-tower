"""Generator tournament harness.

Protocol
  - Pages are split alternately into a FIT half and a HELD half.
  - A generator may learn its tables from the FIT half only. It must then write
    text onto the HELD half's layout (same pages, paragraph starts, tokens per line).
  - Its fingerprint is compared with the real HELD half, metric by metric.
  - The unit of error is sigma: the RMS difference between two random page-level
    halves of the real manuscript. z = (generated - held) / sigma. |z| <= 2 passes.
  - n_params is the number of table entries the generator had to learn, a rough
    measure of how much a scribe would need written down to run it.

The "oracle" entry is the real FIT half poured onto the HELD layout. It shows what
a perfect generator would score, so it calibrates the pass threshold.
"""
from __future__ import annotations

import json
import math
import random
import sys
from pathlib import Path
from typing import Callable, NamedTuple

sys.path.insert(0, str(Path(__file__).resolve().parent))  # scripts run with python -I

import corpus  # noqa: E402
import voynich  # noqa: E402
from fingerprint import Lines, fingerprint  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "results"

METRICS = ["h1", "h2", "h2_within", "types", "singleton_share", "top50_coverage", "zipf_slope",
           "mean_token_len", "var_token_len", "mean_type_len", "token_mi_share", "edge_mi_excess",
           "near_repeat_ratio", "line_start_js", "line_end_js"]
N_SHUFFLE = 20
PASS_Z = 2.0


class Row(NamedTuple):
    page: str
    para_start: bool
    tokens: list[str]


class Slot(NamedTuple):
    page: str
    para_start: bool
    n_tokens: int


Generator = Callable[[list[Row], list[Slot], random.Random], tuple[Lines, int]]


def rows() -> list[Row]:
    out = []
    for ln in corpus.primary_lines():
        toks = [w for w in ln.tokens if voynich.is_clean(w)]
        if toks:
            out.append(Row(ln.page, ln.para_start, toks))
    return out


def page_order(rs: list[Row]) -> list[str]:
    seen: list[str] = []
    for r in rs:
        if not seen or seen[-1] != r.page:
            if r.page not in seen:
                seen.append(r.page)
    return seen


def split(rs: list[Row]) -> tuple[list[Row], list[Row]]:
    pages = page_order(rs)
    fit_pages = set(pages[0::2])
    return [r for r in rs if r.page in fit_pages], [r for r in rs if r.page not in fit_pages]


def layout(rs: list[Row]) -> list[Slot]:
    return [Slot(r.page, r.para_start, len(r.tokens)) for r in rs]


def fp(lines: Lines, seed: int = 0) -> dict[str, float]:
    return fingerprint(lines, n_shuffle=N_SHUFFLE, seed=seed)


def noise_scale(rs: list[Row], n_splits: int = 20, seed: int = 1) -> dict[str, float]:
    """RMS difference per metric between two random page-level halves."""
    cache = RESULTS / "noise.json"
    if cache.exists():
        return json.loads(cache.read_text())
    rng = random.Random(seed)
    pages = page_order(rs)
    sq = {m: 0.0 for m in METRICS}
    for _ in range(n_splits):
        rng.shuffle(pages)
        a_pages = set(pages[: len(pages) // 2])
        fa = fp([r.tokens for r in rs if r.page in a_pages])
        fb = fp([r.tokens for r in rs if r.page not in a_pages])
        for m in METRICS:
            sq[m] += (fa[m] - fb[m]) ** 2
    sigma = {m: math.sqrt(v / n_splits) for m, v in sq.items()}
    RESULTS.mkdir(exist_ok=True)
    cache.write_text(json.dumps(sigma, indent=1))
    return sigma


def evaluate(entries: dict[str, Generator], n_seeds: int = 2, out_name: str = "round") -> dict:
    rs = rows()
    fit, held = split(rs)
    sigma = noise_scale(rs)
    target = fp([r.tokens for r in held])
    slots = layout(held)
    n_held = sum(s.n_tokens for s in slots)

    board = {}
    for name, gen in entries.items():
        zs = {m: 0.0 for m in METRICS}
        vals = {m: 0.0 for m in METRICS}
        n_params = 0
        for s in range(n_seeds):
            lines, n_params = gen(fit, slots, random.Random(1000 + s))
            got = sum(len(ln) for ln in lines)
            if got != n_held:
                raise ValueError(f"{name}: produced {got} tokens, layout needs {n_held}")
            f = fp(lines, seed=s)
            for m in METRICS:
                vals[m] += f[m] / n_seeds
        for m in METRICS:
            zs[m] = (vals[m] - target[m]) / sigma[m] if sigma[m] else 0.0
        passed = sum(abs(z) <= PASS_Z for z in zs.values())
        board[name] = {"passed": passed, "n_params": n_params, "z": zs, "values": vals,
                       "rms_z": math.sqrt(sum(min(abs(z), 20) ** 2 for z in zs.values()) / len(zs))}

    RESULTS.mkdir(exist_ok=True)
    (RESULTS / f"{out_name}.json").write_text(json.dumps(
        {"target": {m: target[m] for m in METRICS}, "sigma": sigma, "board": board}, indent=1))
    report(board, target, sigma)
    return board


SHORT = {"h1": "h1", "h2": "h2", "h2_within": "h2in", "types": "types", "singleton_share": "hapax",
         "top50_coverage": "top50", "zipf_slope": "zipf", "mean_token_len": "len", "var_token_len": "lenvar",
         "mean_type_len": "typlen", "token_mi_share": "tokMI", "edge_mi_excess": "edgeMI",
         "near_repeat_ratio": "nearrp", "line_start_js": "lstart", "line_end_js": "lend"}


def report(board: dict, target: dict, sigma: dict) -> None:
    w = 7
    print(f"{'held target':22s}{'':12s}" + "".join(f"{target[m]:{w}.3g}" for m in METRICS))
    print(f"{'sigma':22s}{'':12s}" + "".join(f"{sigma[m]:{w}.2g}" for m in METRICS))
    print(f"{'z-scores':22s}{'pass':>5s}{'params':>7s}" + "".join(f"{SHORT[m]:>{w}s}" for m in METRICS))
    for name, e in sorted(board.items(), key=lambda kv: (-kv[1]["passed"], kv[1]["rms_z"])):
        cells = "".join(f"{max(min(e['z'][m], 99), -99):{w}.1f}" for m in METRICS)
        print(f"{name:22s}{e['passed']:3d}/{len(METRICS)}{e['n_params']:7d}{cells}")
