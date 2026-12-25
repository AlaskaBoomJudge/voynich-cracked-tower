"""Which parts of the word drift, and which stay put?

If the text hides a message, the part of each word that carries it cannot wander
with the scribe's habits: its make-up is fixed by the plaintext. The free part
can wander. So for each of the wheel's 12 slots this measures:

  variety     how many bits of choice the slot offers (entropy of its content,
              counting "left empty" as a choice)
  own choice  the bits left once the neighbouring units in the same word are known
  drift       how much the sheet a word is on tells you about the slot's content,
              beyond chance, as a share of variety. Measured inside each
              (dialect, hand, section) group, so it is drift between sheets written
              by one hand in one section.
  dialect     the same for Currier A versus B
  ending      share of variety predicted by how the previous word ended
  line place  share predicted by being first / middle / last in the line
  order       word-to-word link for this slot (bits beyond a within-line shuffle)

A slot that could hold a message should have real variety of its own, little
drift, and some word-to-word order. Two control texts show what the test can see:
a drifting wheel with no message, and the same wheel carrying Latin in slots 3-6.

    python -I src/slot_stability.py
"""
from __future__ import annotations

import json
import random
import statistics
import sys
from collections import Counter
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # scripts run with python -I

import bifolio  # noqa: E402
import cipher  # noqa: E402
import controls  # noqa: E402
import drift_wheel  # noqa: E402
import generators  # noqa: E402
import slot_order as S  # noqa: E402
import tournament  # noqa: E402
from fingerprint import entropy, mutual_information  # noqa: E402

N_SLOTS = len(generators.WHEEL)
LABEL = ["q", "o y", "l r d s", "t k p f", "ch sh", "cth ckh..", "e ee eee", "d s", "o a", "i ii iii", "d l r m n s", "y"]
N_PERM = 30
SPREAD = 0.7


@lru_cache(maxsize=None)
def contents(word: str) -> tuple[str, ...]:
    """What the first turn of the wheel put in each slot ('-' = left empty)."""
    out = ["-"] * N_SLOTS
    cur = -1
    for slot, u in generators.wheel_parse(word):
        if slot == generators.OTHER:
            continue
        if slot <= cur:
            break
        out[slot] = u
        cur = slot
    return tuple(out)


@lru_cache(maxsize=None)
def frame(word: str, s: int) -> tuple[str, str]:
    """Nearest filled slot before and after slot s in the same word."""
    c = contents(word)
    before = next((c[i] for i in range(s - 1, -1, -1) if c[i] != "-"), "^")
    after = next((c[i] for i in range(s + 1, N_SLOTS) if c[i] != "-"), "$")
    return before, after


def mi(xs, ys) -> float:
    return mutual_information(Counter(zip(xs, ys)))


def corrected(xs, ys, rng, n: int = 8) -> float:
    """Mutual information minus what a random pairing of the same values gives."""
    ys = list(ys)
    obs = mi(xs, ys)
    null = []
    for _ in range(n):
        rng.shuffle(ys)
        null.append(mi(xs, ys))
    return max(0.0, obs - statistics.mean(null))


def analyse(rows, meta) -> list[dict]:
    """rows: (page, tokens) per line, in order."""
    rng = random.Random(0)
    toks, sheet, group, lang, prev_end, place = [], [], [], [], [], []
    for page, line in rows:
        m = meta.get(page)
        if not m or m["group"][1] not in ("A", "B"):
            continue
        for i, w in enumerate(line):
            toks.append(w)
            sheet.append(m["sheet"])
            group.append(m["group"])
            lang.append(m["group"][1])
            prev_end.append(S.last_unit(line[i - 1]) if i else "^")
            place.append("f" if i == 0 else "l" if i == len(line) - 1 else "m")
    n = len(toks)
    by_group: dict = {}
    for j, g in enumerate(group):
        by_group.setdefault(g, []).append(j)

    def sheet_mi(values) -> float:
        return sum(len(ix) / n * mi([values[j] for j in ix], [sheet[j] for j in ix]) for ix in by_group.values())

    lines = [ln for _, ln in rows]
    out = []
    for s in range(N_SLOTS):
        x = [contents(w)[s] for w in toks]
        h = entropy(Counter(x))
        own = h - corrected(x, [frame(w, s) for w in toks], rng)
        # drift between sheets, inside each group; chance = words dealt at random within the group
        obs = sheet_mi(x)
        null = []
        for _ in range(N_PERM):
            y = list(x)
            for ix in by_group.values():
                vals = [x[j] for j in ix]
                rng.shuffle(vals)
                for j, v in zip(ix, vals):
                    y[j] = v
            null.append(sheet_mi(y))
        mu, sd = statistics.mean(null), statistics.stdev(null)
        order = S.lag_profile(lines, code=lambda w, s=s: contents(w)[s], lags=(1,), n_shuffle=40)[1]
        out.append({
            "slot": s, "variety": h, "own_choice": own,
            "drift": (obs - mu) / h if h else 0.0, "drift_z": (obs - mu) / sd if sd else 0.0,
            "dialect": corrected(x, lang, rng) / h if h else 0.0,
            "ending": corrected(x, prev_end, rng) / h if h else 0.0,
            "line_place": corrected(x, place, rng) / h if h else 0.0,
            "order": order[0], "order_z": order[1],
        })
    return out


def drift_text(rows, with_message: bool, seed: int = 1):
    """A drifting wheel writing onto the real layout, with or without Latin in slots 3-6."""
    rng = random.Random(seed)
    base = generators.WheelModel(rows, positional=True, linked=True, count_cap=5)
    ciph = cipher.Cipher(rows, [cipher.CORE], cipher.letter_freq(cipher.normalise(controls.caesar())))
    plain = cipher.normalise(controls.pliny())
    pos = 0
    out, model, page = [], base, None
    for r in rows:
        if r.page != page:
            page, model = r.page, drift_wheel.page_model(base, rng, SPREAD)
        state, line = "^", []
        for i in range(len(r.tokens)):
            pc = model.cls(i, len(r.tokens))
            w, nxt = model.word(rng, pc, state)
            if with_message:
                rd = ciph.read(w)
                while rd is None:
                    w, nxt = model.word(rng, pc, state)
                    rd = ciph.read(w)
                if rd[0] is not None:                      # a letter-bearing word: must spell the next letter
                    want, tries = plain[pos], 1
                    while tries < 3000 and not (rd is not None and rd[0] == want):
                        w, nxt = model.word(rng, pc, state)
                        rd = ciph.read(w)
                        tries += 1
                    if rd is None or rd[0] != want:
                        w, _ = ciph._fallback(want, (True,), rng)
                        nxt = ("_", generators.wheel_parse(w)[-1])
                    pos += 1
            line.append(w)
            state = nxt
        out.append((r.page, line))
    if with_message:
        assert ciph.decrypt([ln for _, ln in out]) == plain[:pos], "control cipher does not decode"
    return out, pos


def show(name: str, res: list[dict]) -> None:
    print(f"\n{name}")
    print(f"  {'slot':16s}{'variety':>8s}{'own choice':>11s}{'drift (z)':>13s}{'dialect':>9s}{'ending':>8s}{'line place':>11s}{'order (z)':>14s}")
    for r in res:
        print(f"  {r['slot']:2d} {LABEL[r['slot']]:13s}{r['variety']:8.2f}{r['own_choice']:11.2f}"
              f"{r['drift']:8.1%} ({r['drift_z']:3.0f}){r['dialect']:9.1%}{r['ending']:8.1%}{r['line_place']:11.1%}"
              f"{r['order']:9.3f} ({r['order_z']:3.0f})")


def main() -> None:
    meta = bifolio.page_meta()
    rows = tournament.rows()
    real = [(r.page, r.tokens) for r in rows]
    no_msg, _ = drift_text(rows, with_message=False)
    msg, n_letters = drift_text(rows, with_message=True)
    print(f"control with message: {n_letters} Latin letters in {sum(len(r.tokens) for r in rows)} words, decodes exactly")
    res = {}
    for name, text in (("control: drifting wheel, no message", no_msg),
                       ("control: drifting wheel, Latin in slots 3-6", msg),
                       ("real manuscript", real)):
        res[name] = analyse(text, meta)
        show(name, res[name])
    (tournament.RESULTS / "slot_stability.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
