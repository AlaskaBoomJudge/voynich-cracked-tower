"""Round-1 generators: reference points and simple hand-procedure families.

Every generator has the signature
    gen(fit_rows, slots, rng) -> (lines, n_params)
and may learn only from fit_rows.
"""
from __future__ import annotations

import random
import re
from collections import Counter, defaultdict
from itertools import accumulate

import controls
from fingerprint import Lines


# ---------------------------------------------------------------- helpers

class Sampler:
    """Weighted sampler over a Counter."""

    def __init__(self, counter: Counter):
        self.items = list(counter.keys())
        self.cum = list(accumulate(counter.values()))

    def draw(self, rng: random.Random):
        return rng.choices(self.items, cum_weights=self.cum)[0]


def pour(tokens: list[str], slots) -> Lines:
    """Pour a flat token list onto the layout, cycling if it runs out."""
    out: Lines = []
    i = 0
    n = len(tokens)
    for s in slots:
        out.append([tokens[(i + k) % n] for k in range(s.n_tokens)])
        i += s.n_tokens
    return out


# ---------------------------------------------------------------- reference points

def oracle(fit, slots, rng):
    """The real FIT half on its own lines, cut to the HELD token count.

    Not a hypothesis: it shows what a perfect generator would score.
    """
    need = sum(s.n_tokens for s in slots)
    out: Lines = []
    for r in fit:
        if need <= 0:
            break
        out.append(r.tokens[:need])
        need -= len(out[-1])
    i = 0
    while need > 0:                     # FIT half slightly shorter: reuse its opening lines
        out.append(fit[i].tokens[:need])
        need -= len(out[-1])
        i += 1
    return out, 0


def published_naibbe(fit, slots, rng):
    """Greshko's own Naibbe ciphertext (Pliny NH XVI), poured onto the layout."""
    return pour(controls.naibbe_greshko(), slots), 414


def published_selfcite(fit, slots, rng):
    """Timm & Schinner self-citation output as shipped with arXiv 2608.17096."""
    return pour([t for ln in controls.self_citation(1) for t in ln], slots), 0


def bag_of_words(fit, slots, rng):
    """Tokens drawn independently from the FIT vocabulary."""
    freq = Counter(t for r in fit for t in r.tokens)
    s = Sampler(freq)
    return [[s.draw(rng) for _ in range(sl.n_tokens)] for sl in slots], len(freq)


# ---------------------------------------------------------------- glyph Markov models

def word_trigram(fit, slots, rng):
    """Each word built glyph by glyph from the two previous glyphs. Words independent."""
    table: dict[tuple[str, str], Counter] = defaultdict(Counter)
    for r in fit:
        for t in r.tokens:
            s = "^^" + t + "$"
            for i in range(2, len(s)):
                table[(s[i - 2], s[i - 1])][s[i]] += 1
    samplers = {k: Sampler(v) for k, v in table.items()}

    def word():
        a, b, out = "^", "^", ""
        while True:
            c = samplers[(a, b)].draw(rng)
            if c == "$":
                return out
            out += c
            a, b = b, c

    return [[word() for _ in range(sl.n_tokens)] for sl in slots], sum(len(v) for v in table.values())


def _stream(fit, slots, rng, order: int, positional: bool):
    """One continuous glyph stream in which the space is just another symbol.

    Context is the previous `order` symbols, spaces included, so the start of a
    word can depend on the end of the previous one. With positional=True the
    table is also keyed by whether the word is first, middle or last in its line.
    """
    table: dict[tuple, Counter] = defaultdict(Counter)

    def pos_class(i: int, n: int) -> str:
        if not positional:
            return "m"
        return "f" if i == 0 else ("l" if i == n - 1 else "m")

    for r in fit:
        ctx = "^" * order
        n = len(r.tokens)
        for i, t in enumerate(r.tokens):
            pc = pos_class(i, n)
            for ch in t + " ":
                table[(pc, ctx)][ch] += 1
                ctx = (ctx + ch)[-order:]
    samplers = {k: Sampler(v) for k, v in table.items()}
    initials = Sampler(Counter(t[0] for r in fit for t in r.tokens))

    out: Lines = []
    for sl in slots:
        ctx = "^" * order
        line = []
        for i in range(sl.n_tokens):
            pc = pos_class(i, sl.n_tokens)
            w = ""
            while True:
                s = samplers.get((pc, ctx)) or samplers.get(("m", ctx))
                ch = s.draw(rng) if s else " "      # unseen context: close the word
                if ch == " " and not w:             # a word cannot be empty
                    ch = initials.draw(rng)
                ctx = (ctx + ch)[-order:]
                if ch == " ":
                    break
                w += ch
            line.append(w)
        out.append(line)
    return out, sum(len(v) for v in table.values())


def stream_o2(fit, slots, rng):
    return _stream(fit, slots, rng, 2, False)


def stream_o3(fit, slots, rng):
    return _stream(fit, slots, rng, 3, False)


def stream_o3_pos(fit, slots, rng):
    return _stream(fit, slots, rng, 3, True)


# ---------------------------------------------------------------- three wheels

# word = PREFIX + CORE + TAIL. Each field is one position on a wheel.
_PARSE = re.compile(
    r"^(q?[oy]?[dlrs]?)"                              # prefix
    r"((?:c[ktpf]h|[ktpf]|[cs]h|e)*)"                 # core: gallows, benches, e-runs
    r"((?:[ao]i*[nrlmds]{0,2})?[ao]?i*[nrlmds]{0,2}y?)$"   # tail
)


def parse(word: str):
    m = _PARSE.match(word)
    return m.groups() if m else None


def _wheel_tables(fit):
    pre, core, tail, whole = Counter(), Counter(), Counter(), Counter()
    by_prev: dict[str, Counter] = defaultdict(Counter)
    n = regular = 0
    for r in fit:
        prev_last = "^"
        for t in r.tokens:
            n += 1
            p = parse(t)
            if p:
                regular += 1
                pre[p[0]] += 1
                core[p[1]] += 1
                tail[p[2]] += 1
                by_prev[prev_last][p[0]] += 1
            else:
                whole[t] += 1
            prev_last = t[-1]
    return pre, core, tail, whole, by_prev, regular / n


def three_wheels(fit, slots, rng):
    """Prefix, core and tail drawn independently; irregular words drawn whole."""
    pre, core, tail, whole, _, p_reg = _wheel_tables(fit)
    sp, sc, st, sw = Sampler(pre), Sampler(core), Sampler(tail), Sampler(whole)

    def word():
        if rng.random() < p_reg:
            w = sp.draw(rng) + sc.draw(rng) + st.draw(rng)
            if w:
                return w
        return sw.draw(rng)

    return [[word() for _ in range(sl.n_tokens)] for sl in slots], len(pre) + len(core) + len(tail) + len(whole)


def three_wheels_linked(fit, slots, rng):
    """As three_wheels, but the prefix wheel is read against the last glyph just written."""
    pre, core, tail, whole, by_prev, p_reg = _wheel_tables(fit)
    sp, sc, st, sw = Sampler(pre), Sampler(core), Sampler(tail), Sampler(whole)
    linked = {k: Sampler(v) for k, v in by_prev.items()}

    out: Lines = []
    for sl in slots:
        prev_last = "^"
        line = []
        for _ in range(sl.n_tokens):
            w = ""
            if rng.random() < p_reg:
                w = linked.get(prev_last, sp).draw(rng) + sc.draw(rng) + st.draw(rng)
            if not w:
                w = sw.draw(rng)
            line.append(w)
            prev_last = w[-1]
        out.append(line)
    n_params = len(pre) + len(core) + len(tail) + len(whole) + sum(len(v) for v in by_prev.values())
    return out, n_params


# ---------------------------------------------------------------- stream with word position

def stream_wordpos(fit, slots, rng):
    """Glyph stream (2-symbol context) that also knows how far into the word it is
    and whether the word is first, middle or last in its line."""
    table: dict[tuple, Counter] = defaultdict(Counter)

    def cls(i, n):
        return "f" if i == 0 else ("l" if i == n - 1 else "m")

    for r in fit:
        ctx = "^^"
        n = len(r.tokens)
        for i, t in enumerate(r.tokens):
            for k, ch in enumerate(t + " "):
                table[(cls(i, n), min(k, 6), ctx)][ch] += 1
                ctx = (ctx + ch)[-2:]
    samplers = {k: Sampler(v) for k, v in table.items()}
    initials = Sampler(Counter(t[0] for r in fit for t in r.tokens))

    out: Lines = []
    for sl in slots:
        ctx = "^^"
        line = []
        for i in range(sl.n_tokens):
            pc = cls(i, sl.n_tokens)
            w = ""
            while True:
                k = min(len(w), 6)
                s = samplers.get((pc, k, ctx)) or samplers.get(("m", k, ctx))
                ch = s.draw(rng) if s else " "
                if ch == " " and not w:
                    ch = initials.draw(rng)
                ctx = (ctx + ch)[-2:]
                if ch == " ":
                    break
                w += ch
            line.append(w)
        out.append(line)
    return out, sum(len(v) for v in table.values())


# ---------------------------------------------------------------- the wheel

# A word is one turn around a wheel of 12 slots; each slot offers a few glyph units
# and may be skipped. Writing continues round the wheel without stopping, and a gap
# is (usually) left when the wheel passes its start. The first unit of a word is
# chosen knowing the last unit of the word before.
_UNIT = re.compile(r"c[ktpf]h|[cs]h|e+|i+|.")
WHEEL = [
    {"q"},
    {"o", "y"},
    {"l", "r", "d", "s"},
    {"t", "k", "p", "f"},
    {"ch", "sh"},
    {"cth", "ckh", "cph", "cfh"},
    {"e", "ee", "eee", "eeee"},
    {"d", "s"},
    {"o", "a"},
    {"i", "ii", "iii", "iiii"},
    {"d", "l", "r", "m", "n", "s", "g"},
    {"y"},
]
OTHER = len(WHEEL)          # catch-all slot for rare glyphs


def wheel_parse(word: str) -> list[tuple[int, str]]:
    """Tag each glyph unit with its slot. A slot number that does not increase
    marks a second turn of the wheel inside one written word."""
    out = []
    cur = -1
    for u in _UNIT.findall(word):
        slot = next((i for i in range(cur + 1, len(WHEEL)) if u in WHEEL[i]), None)
        if slot is None:
            slot = next((i for i in range(len(WHEEL)) if u in WHEEL[i]), OTHER)
        out.append((slot, u))
        cur = slot if slot != OTHER else cur
    return out


SPACE = (-1, " ")


class WheelModel:
    """The wheel as a table learned from text.

    positional: separate habits for the first, middle and last word of a line.
    linked:     the first unit of a word is chosen knowing the last unit before it.
    count_cap:  the choice also depends on how many units the word already has.
    carry_fn:   a property of the previous word (for example how it ended) that
                colours every choice in the next word, not only its first unit.
                Only the 30 commonest values are kept distinct.
    """

    def __init__(self, fit, positional: bool, linked: bool, count_cap: int = 0, carry_fn=None):
        self.positional, self.linked, self.count_cap = positional, linked, count_cap
        self.carry_fn = None
        if carry_fn:
            top = {c for c, _ in Counter(carry_fn(t) for r in fit for t in r.tokens).most_common(30)}
            self.carry_fn = lambda w: carry_fn(w) if carry_fn(w) in top else "other"
        table: dict[tuple, Counter] = defaultdict(Counter)
        ctable: dict[tuple, Counter] = defaultdict(Counter)
        for r in fit:
            state = "^"
            carry = "^"
            n = len(r.tokens)
            for i, t in enumerate(r.tokens):
                pc = self.cls(i, n)
                prev = None
                for k, ev in enumerate(wheel_parse(t) + [SPACE]):
                    table[(pc, state, min(k, count_cap))][ev] += 1
                    if self.carry_fn:
                        ctable[(pc, state, min(k, count_cap), carry)][ev] += 1
                    if ev == SPACE:
                        state = ("_", prev) if linked else "_"
                    else:
                        state = ev
                        prev = ev
                if self.carry_fn:
                    carry = self.carry_fn(t)
        self.samplers = {k: Sampler(v) for k, v in table.items()}
        self.csamplers = {k: Sampler(v) for k, v in ctable.items()}
        self.start = Sampler(Counter(wheel_parse(t)[0] for r in fit for t in r.tokens))
        self.n_params = sum(len(v) for v in (ctable if self.carry_fn else table).values())

    def cls(self, i: int, n: int) -> str:
        if not self.positional:
            return "m"
        return "f" if i == 0 else ("l" if i == n - 1 else "m")

    def word(self, rng, pc: str, state, carry=None):
        """Write one word from `state`. Returns (word, state after its gap)."""
        w = ""
        prev = None
        k = 0
        while True:
            c = min(k, self.count_cap)
            s = None
            if carry is not None:
                s = self.csamplers.get((pc, state, c, carry)) or self.csamplers.get(("m", state, c, carry))
            s = s or self.samplers.get((pc, state, c)) or self.samplers.get(("m", state, c))
            ev = s.draw(rng) if s else SPACE
            if ev == SPACE and not w:
                ev = self.start.draw(rng)
            if ev == SPACE:
                return w, (("_", prev) if self.linked else "_")
            k += 1
            w += ev[1]
            state = ev
            prev = ev


def _wheel(fit, slots, rng, positional: bool, linked: bool, count_cap: int = 0, carry_fn=None):
    model = WheelModel(fit, positional, linked, count_cap, carry_fn)
    out: Lines = []
    for sl in slots:
        state = "^"
        carry = "^" if carry_fn else None
        line = []
        for i in range(sl.n_tokens):
            w, state = model.word(rng, model.cls(i, sl.n_tokens), state, carry)
            if carry_fn:
                carry = model.carry_fn(w)
            line.append(w)
        out.append(line)
    return out, model.n_params


def wheel_plain(fit, slots, rng):
    return _wheel(fit, slots, rng, positional=False, linked=False)


def wheel_linked(fit, slots, rng):
    return _wheel(fit, slots, rng, positional=False, linked=True)


def wheel_linked_pos(fit, slots, rng):
    return _wheel(fit, slots, rng, positional=True, linked=True)


def wheel_counted(fit, slots, rng):
    return _wheel(fit, slots, rng, positional=False, linked=True, count_cap=5)


def wheel_counted_pos(fit, slots, rng):
    return _wheel(fit, slots, rng, positional=True, linked=True, count_cap=5)


# Meaningless wheels with a richer link between words (round 5).
_CORE, _TAIL = frozenset({3, 4, 5, 6}), frozenset({7, 8, 9, 10, 11, OTHER})


def _sig(word: str, group) -> tuple:
    return tuple(u for slot, u in wheel_parse(word) if slot in group)


def wheel_end_carried(fit, slots, rng):
    """How the previous word ended colours the whole next word."""
    return _wheel(fit, slots, rng, True, True, 5, carry_fn=lambda w: wheel_parse(w)[-1][1])


def wheel_tail_carried(fit, slots, rng):
    """The previous word's whole tail colours the whole next word."""
    return _wheel(fit, slots, rng, True, True, 5, carry_fn=lambda w: _sig(w, _TAIL))


def wheel_core_carried(fit, slots, rng):
    """The previous word's core colours the whole next word. This is fitted
    directly to the link under test, so it reproduces it by construction."""
    return _wheel(fit, slots, rng, True, True, 5, carry_fn=lambda w: _sig(w, _CORE))


ROUND1 = {
    "oracle (real text)": oracle,
    "naibbe (published)": published_naibbe,
    "selfcite (published)": published_selfcite,
    "bag of words": bag_of_words,
    "word trigram": word_trigram,
    "stream order 2": stream_o2,
    "stream order 3": stream_o3,
    "stream order 3 + pos": stream_o3_pos,
    "three wheels": three_wheels,
    "three wheels linked": three_wheels_linked,
}

ROUND2 = {
    "oracle (real text)": oracle,
    "naibbe (published)": published_naibbe,
    "selfcite (published)": published_selfcite,
    "stream order 3 + pos": stream_o3_pos,
    "stream + wordpos": stream_wordpos,
    "wheel": wheel_plain,
    "wheel linked": wheel_linked,
    "wheel linked + pos": wheel_linked_pos,
}

ROUND3 = {
    "oracle (real text)": oracle,
    "naibbe (published)": published_naibbe,
    "selfcite (published)": published_selfcite,
    "stream + wordpos": stream_wordpos,
    "wheel linked + pos": wheel_linked_pos,
    "wheel counted": wheel_counted,
    "wheel counted + pos": wheel_counted_pos,
}

ROUND5 = {
    "oracle (real text)": oracle,
    "wheel, no message": wheel_counted_pos,
    "wheel, end carried": wheel_end_carried,
    "wheel, tail carried": wheel_tail_carried,
    "wheel, core carried": wheel_core_carried,
}
