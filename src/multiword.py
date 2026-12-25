"""Could a message sit across words rather than inside them?

Two classic ways to hide a text across words, tested for the trace they must leave:

1. Acrostic. The message is spelled by the first glyph group of each line (or
   the last). Then successive line-initials are successive letters of a text, and
   one should help predict the next. Chance: the same lines in shuffled order
   within their paragraph. Scale: Latin letters pushed through the same alphabet
   size and laid onto the same paragraphs.

2. Word lengths. The message is carried by how long each word is. Then successive
   lengths should be linked. Chance: interior words shuffled within their line.

    python -I src/multiword.py
"""
from __future__ import annotations

import json
import random
import statistics
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # scripts run with python -I

import cipher  # noqa: E402
import controls  # noqa: E402
import generators  # noqa: E402
import slot_order as S  # noqa: E402
import tournament  # noqa: E402
import vertical_echo  # noqa: E402
from fingerprint import entropy, mutual_information, reflow  # noqa: E402

N_SHUFFLE = 300


def first_unit(w: str) -> str:
    return generators.wheel_parse(w)[0][1]


def sequence_link(paras: list[list[str]], seed: int = 0) -> tuple[float, float, float, int]:
    """paras: per paragraph, the symbol taken from each line after the first.
    Returns (variety in bits, link between successive symbols beyond chance, z, pairs)."""
    paras = [p for p in paras if len(p) >= 3]

    def stat(ps):
        return mutual_information(Counter((a, b) for p in ps for a, b in zip(p, p[1:])))

    obs = stat(paras)
    rng = random.Random(seed)
    null = [stat([rng.sample(p, len(p)) for p in paras]) for _ in range(N_SHUFFLE)]
    mu, sd = statistics.mean(null), statistics.stdev(null)
    return entropy(Counter(x for p in paras for x in p)), obs - mu, (obs - mu) / sd, sum(len(p) - 1 for p in paras)


def lagged(seqs: list[list[str]], lag: int, differ: bool = False, seed: int = 0) -> tuple[float, float, float]:
    """Link between symbols `lag` lines apart: (bits beyond chance, z, repeat rate / chance).
    With differ=True, pairs with the same symbol are left out of the link."""
    seqs = [s for s in seqs if len(s) >= 3]

    def stat(ps):
        c: Counter = Counter()
        same = tot = 0
        for p in ps:
            for a, b in zip(p, p[lag:]):
                tot += 1
                same += a == b
                if not (differ and a == b):
                    c[(a, b)] += 1
        return mutual_information(c), same / tot

    obs = stat(seqs)
    rng = random.Random(seed)
    null = [stat([rng.sample(p, len(p)) for p in seqs]) for _ in range(N_SHUFFLE)]
    mu = statistics.mean(n[0] for n in null)
    sd = statistics.stdev(n[0] for n in null)
    return obs[0] - mu, (obs[0] - mu) / sd, obs[1] / statistics.mean(n[1] for n in null)


def latin_through(alphabet: Counter, shape: list[int]) -> list[list[str]]:
    """Latin letters mapped onto the given symbols (matching their frequencies as far
    as possible) and dealt into paragraphs of the given sizes."""
    text = cipher.normalise(controls.pliny())
    freq = cipher.letter_freq(text)
    total = sum(alphabet.values())
    deficit = {s: c / total for s, c in alphabet.items()}
    mapping = {}
    for ch, f in sorted(freq.items(), key=lambda kv: -kv[1]):
        s = max(deficit, key=deficit.get)
        mapping[ch] = s
        deficit[s] -= f
    out, pos = [], 0
    for n in shape:
        out.append([mapping[c] for c in text[pos:pos + n]])
        pos += n
    return out


def main() -> None:
    rows = tournament.rows()
    fit, _ = tournament.split(rows)
    paras = vertical_echo.paragraphs(rows)
    wheel_lines = generators.wheel_counted_pos(rows, tournament.layout(rows), random.Random(1))[0]
    wheel_paras = vertical_echo.paragraphs(vertical_echo.as_rows(wheel_lines, rows))
    res = {}

    print("1. Acrostic: does one line's first (or last) glyph group help predict the next line's?")
    print(f"  {'':40s}{'variety':>9s}{'link (bits)':>13s}{'z':>6s}{'pairs':>7s}")
    for label, pick in (("first group of each line", lambda ln: first_unit(ln[0])),
                        ("last group of each line", lambda ln: S.last_unit(ln[-1])),
                        ("first group of 2nd word", lambda ln: first_unit(ln[1]) if len(ln) > 1 else "-")):
        real = [[pick(ln) for ln in p[1:]] for p in paras]
        fake = [[pick(ln) for ln in p[1:]] for p in wheel_paras]
        alphabet = Counter(x for p in real for x in p)
        latin = latin_through(alphabet, [len(p) for p in real])
        for name, seq in (("real manuscript", real), ("wheel, no message", fake),
                          ("Latin letters as an acrostic", latin)):
            h, link, z, n = sequence_link(seq)
            res[f"{label} / {name}"] = {"variety": h, "link": link, "z": z, "pairs": n}
            print(f"  {label + ' / ' + name:58s}"[:60].ljust(60) + f"{h:6.2f}{link:11.3f}{z:8.1f}{n:7d}")

    # 1b. the shape of the line-initial link: by distance, and repetition against chance
    template = [len(r.tokens) for r in rows]
    real = [[first_unit(ln[0]) for ln in p[1:]] for p in paras]
    latin_rows = vertical_echo.paragraphs(vertical_echo.as_rows(reflow(controls.pliny(), template), rows))
    shapes = {
        "real line-initials": real,
        "Latin acrostic": latin_through(Counter(x for p in real for x in p), [len(p) for p in real]),
        "ordinary Latin, first letter of line": [[ln[0][0] for ln in p[1:]] for p in latin_rows],
        "wheel, no message": [[first_unit(ln[0]) for ln in p[1:]] for p in wheel_paras],
    }
    print("\n1b. Line-initials by distance: link in bits (z) | same initial, observed / chance")
    print(f"  {'':38s}{'1 line apart':>24s}{'2 apart':>24s}{'3 apart':>24s}{'1 apart, differing only':>26s}")
    for name, seqs in shapes.items():
        cells = ""
        for lag in (1, 2, 3):
            e, z, rep = lagged(seqs, lag)
            cells += f"{e:10.3f} ({z:3.0f}) | {rep:4.2f}  "
            res[f"initials lag {lag} / {name}"] = {"link": e, "z": z, "repeat_ratio": rep}
        e, z, _ = lagged(seqs, 1, differ=True)
        res[f"initials differing only / {name}"] = {"link": e, "z": z}
        print(f"  {name:38s}{cells}{e:14.3f} ({z:3.0f})")

    print("\n2. Word lengths: does one word's length help predict the next word's?")
    texts = {"real manuscript": [r.tokens for r in rows], "wheel, no message": wheel_lines,
             "latin (Pliny)": reflow(controls.pliny(), template), "german": reflow(controls.german(), template)}
    print(f"  {'':22s}{'1 apart (z)':>16s}{'2 apart (z)':>16s}")
    for name, lines in texts.items():
        r = S.lag_profile(lines, code=lambda w: min(len(w), 10), lags=(1, 2))
        res[f"lengths / {name}"] = {"lag1": r[1], "lag2": r[2]}
        print(f"  {name:22s}{r[1][0]:9.3f} ({r[1][1]:3.0f}){r[2][0]:10.3f} ({r[2][1]:3.0f})")
    (tournament.RESULTS / "multiword.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
