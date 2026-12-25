"""Could a message sit only in certain places: the first line of each page, the
first line of each paragraph, or the first word of each line (the first column)?

Test: a message cannot wander with the scribe's habits, so words that carry one
should drift less between sheets than words that do not. For each place this
measures how much the sheet tells you about the make-up of the words there, as a
share of their variety, inside one dialect, hand and section. It is compared with:

  elsewhere       random samples of the same number of words from ordinary places
  control, none   the same places in a drifting wheel text with no message
  control, msg    the same places in a drifting wheel text carrying Latin in the core
                  slots (this shows whether so few words are enough to see a message)

    python -I src/marked_places.py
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
import slot_stability as SS  # noqa: E402
import tournament  # noqa: E402
from fingerprint import entropy, mutual_information  # noqa: E402

GROUPS = {"prefix": (0, 1, 2), "core": (3, 4, 5, 6), "tail": (7, 8, 9, 10, 11)}
N_PERM = 40


def drift(words: list[tuple[str, str]], meta: dict, rng: random.Random) -> dict[str, tuple[float, float]]:
    """{slot group: (drift as a share of variety, z)} for (page, word) pairs."""
    words = [(p, w) for p, w in words if meta.get(p) and meta[p]["group"][1] in ("A", "B")]
    n = len(words)
    sheet = [meta[p]["sheet"] for p, _ in words]
    by_group: dict = {}
    for j, (p, _) in enumerate(words):
        by_group.setdefault(meta[p]["group"], []).append(j)
    cont = [SS.contents(w) for _, w in words]
    xs = [[c[s] for c in cont] for s in range(SS.N_SLOTS)]
    hs = [entropy(Counter(x)) for x in xs]

    def sheet_mi(labels) -> list[float]:
        return [sum(len(ix) / n * mutual_information(Counter((x[j], labels[j]) for j in ix)) for ix in by_group.values())
                for x in xs]

    obs = sheet_mi(sheet)
    null = []
    for _ in range(N_PERM):
        lab = list(sheet)
        for ix in by_group.values():
            vals = [sheet[j] for j in ix]
            rng.shuffle(vals)
            for j, v in zip(ix, vals):
                lab[j] = v
        null.append(sheet_mi(lab))
    out = {}
    for name, ss in GROUPS.items():
        o = sum(obs[s] for s in ss)
        ns = [sum(row[s] for s in ss) for row in null]
        h = sum(hs[s] for s in ss)
        out[name] = ((o - statistics.mean(ns)) / h, (o - statistics.mean(ns)) / (statistics.stdev(ns) or 1e-9))
    return out


def places(rows) -> dict[str, list[tuple[int, int]]]:
    """Place name -> list of (row number, word number)."""
    out: dict[str, list] = {"first line of page": [], "first line of paragraph": [], "first word of line": [],
                            "last word of line": [], "elsewhere": []}
    seen = set()
    for r, row in enumerate(rows):
        n = len(row.tokens)
        page_first = row.page not in seen
        seen.add(row.page)
        for i in range(n):
            if page_first:
                out["first line of page"].append((r, i))
            if row.para_start:
                out["first line of paragraph"].append((r, i))
            if not page_first and not row.para_start:
                if i == 0:
                    out["first word of line"].append((r, i))
                elif i == n - 1:
                    out["last word of line"].append((r, i))
                else:
                    out["elsewhere"].append((r, i))
    return out


def main() -> None:
    meta = bifolio.page_meta()
    rows = tournament.rows()
    rng = random.Random(0)
    texts = {"manuscript": [(r.page, r.tokens) for r in rows]}
    texts["control, none"], _ = SS.drift_text(rows, with_message=False)
    texts["control, msg"], n_letters = SS.drift_text(rows, with_message=True)
    print(f"message control: {n_letters} Latin letters, decodes exactly")
    pl = places(rows)
    res: dict = {}
    for place in ("first line of page", "first line of paragraph", "first word of line", "last word of line"):
        at = pl[place]
        print(f"\n{place}: {len(at)} words")
        print(f"  {'text':18s}" + "".join(f"{g + ' drift (z)':>20s}" for g in GROUPS) + f"{'core, elsewhere same size':>30s}")
        for name, text in texts.items():
            d = drift([(text[r][0], text[r][1][i]) for r, i in at], meta, rng)
            base = []
            for _ in range(6):
                smp = rng.sample(pl["elsewhere"], min(len(at), len(pl["elsewhere"])))
                base.append(drift([(text[r][0], text[r][1][i]) for r, i in smp], meta, rng)["core"][0])
            res[f"{place} | {name}"] = {"n": len(at), **{g: {"drift": v[0], "z": v[1]} for g, v in d.items()},
                                        "core_elsewhere_mean": statistics.mean(base), "core_elsewhere_sd": statistics.stdev(base)}
            print(f"  {name:18s}" + "".join(f"{d[g][0]:13.1%} ({d[g][1]:4.1f})" for g in GROUPS)
                  + f"{statistics.mean(base):21.1%} ± {statistics.stdev(base):.1%}")
    (tournament.RESULTS / "marked_places.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
