"""Message-carrying wheels.

Idea: a word is written by the wheel as before, but some of its slots are
"message slots". What sits in those slots (the word's signature) spells one
plaintext letter, looked up in a key. Everything outside the message slots is the
scribe's free choice. Signatures too common to stand for any letter are nulls:
words that carry nothing.

Encryption, one word at a time:
  1. let the wheel propose a word; that decides whether this word is a null or a
     letter-bearing word (so nulls appear at their natural rate);
  2. if it bears letters, keep proposing until the proposal spells the next
     plaintext letter(s);
  3. if the wheel cannot oblige, fall back to a known word with that signature.

Decryption needs only the key: parse each word, read its message slots, look up.
"""
from __future__ import annotations

import random
from collections import Counter

import controls
from generators import OTHER, WheelModel, wheel_parse

PREFIX = frozenset({0, 1, 2})
CORE = frozenset({3, 4, 5, 6})
TAIL = frozenset({7, 8, 9, 10, 11, OTHER})
PREFIX_CORE = PREFIX | CORE
WHOLE = PREFIX | CORE | TAIL

MAX_TRIES = 3000
_FOLD = str.maketrans({"j": "i", "v": "u", "k": "c", "w": "u", "y": "i", "z": "s"})

INFO: dict[str, dict] = {}       # filled per run, read by the round script


def normalise(tokens: list[str]) -> str:
    """Plaintext as a medieval encipherer might simplify it: 19 letters, no spaces."""
    return "".join(tokens).translate(_FOLD).replace("x", "cs")


def letter_freq(text: str) -> dict[str, float]:
    c = Counter(text)
    n = sum(c.values())
    return {k: v / n for k, v in c.items()}


def signature(word: str, group: frozenset) -> tuple:
    return tuple(u for slot, u in wheel_parse(word) if slot in group)


def build_key(fit, group: frozenset, freq: dict[str, float]) -> dict[tuple, str | None]:
    """Assign every signature seen in the FIT half to a letter, or to None (null).

    Signatures are packed so each letter's share of words matches its share of
    the language. A signature commoner than any letter could absorb becomes null.
    """
    mass = Counter(signature(t, group) for r in fit for t in r.tokens)
    total = sum(mass.values())
    nulls: set = set()
    for _ in range(8):
        live = total - sum(mass[s] for s in nulls)
        ceiling = 1.25 * max(freq.values()) * live
        new = {s for s, m in mass.items() if m > ceiling}
        if new == nulls:
            break
        nulls = new
    live = total - sum(mass[s] for s in nulls)
    deficit = {ch: f * live for ch, f in freq.items()}
    key: dict[tuple, str | None] = {s: None for s in nulls}
    for s, m in mass.most_common():
        if s in nulls:
            continue
        ch = max(deficit, key=deficit.get)
        key[s] = ch
        deficit[ch] -= m
    missing = set(freq) - set(key.values())
    if missing:
        raise ValueError(f"no signature left for letters {sorted(missing)}")
    return key


class Cipher:
    def __init__(self, fit, groups: list[frozenset], freq: dict[str, float]):
        self.groups = groups
        self.keys = [build_key(fit, g, freq) for g in groups]
        self._memo: dict[str, tuple | None] = {}
        self.pool: dict[tuple, Counter] = {}
        for r in fit:
            for t in r.tokens:
                self.pool.setdefault(self.read(t), Counter())[t] += 1

    def read(self, word: str) -> tuple | None:
        """Per message group: the letter spelled, or None for a null.
        Returns None overall if a signature is not in the key."""
        got = self._memo.get(word, 0)
        if got != 0:
            return got
        out = []
        for g, key in zip(self.groups, self.keys):
            sig = signature(word, g)
            if sig not in key:
                out = None
                break
            out.append(key[sig])
        res = tuple(out) if out is not None else None
        self._memo[word] = res
        return res

    def decrypt(self, lines) -> str:
        return "".join(ch for ln in lines for w in ln for ch in (self.read(w) or ()) if ch)

    def encrypt(self, model: WheelModel, plain: str, slots, rng: random.Random):
        out = []
        pos = 0
        stats = Counter()
        for sl in slots:
            state = "^"
            line = []
            for i in range(sl.n_tokens):
                pc = model.cls(i, sl.n_tokens)
                # 1. first readable proposal fixes which groups bear a letter
                while True:
                    w, nxt = model.word(rng, pc, state)
                    r = self.read(w)
                    if r is not None:
                        break
                shape = tuple(x is not None for x in r)
                k = sum(shape)
                want = plain[pos:pos + k]
                if len(want) < k:
                    raise ValueError("plaintext too short")
                spelled = "".join(x for x in r if x)
                tries = 1
                # 2. keep proposing until the letters are right
                while spelled != want and tries < MAX_TRIES:
                    w, nxt = model.word(rng, pc, state)
                    r = self.read(w)
                    tries += 1
                    if r is None or tuple(x is not None for x in r) != shape:
                        spelled = None
                        continue
                    spelled = "".join(x for x in r if x)
                # 3. fallback: a known word with these letters, or with fewer
                if spelled != want:
                    stats["fallback"] += 1
                    w, k = self._fallback(want, shape, rng)
                    nxt = ("_", wheel_parse(w)[-1]) if model.linked else "_"
                stats["tries"] += tries
                stats["letters"] += k
                stats["nulls"] += (k == 0)
                pos += k
                line.append(w)
                state = nxt
            out.append(line)
        return out, pos, stats

    def _fallback(self, want: str, shape: tuple, rng) -> tuple[str, int]:
        it = iter(want)
        exact = tuple(next(it) if s else None for s in shape)
        cands = [exact]
        for g in range(len(shape)):                 # carry only the first letter
            cands.append(tuple(want[0] if j == g else None for j in range(len(shape))))
        for c in cands:
            words = self.pool.get(c)
            if words:
                w = rng.choices(list(words), list(words.values()))[0]
                return w, sum(x is not None for x in c)
        raise ValueError(f"no known word spells {want!r}")


# ---------------------------------------------------------------- tournament entries

def _plain_latin() -> str:
    return normalise(controls.pliny())


def _entry(name: str, groups: list[frozenset], random_letters: bool = False):
    def gen(fit, slots, rng):
        freq = letter_freq(normalise(controls.caesar()))     # key designed on a different text
        model = WheelModel(fit, positional=True, linked=True, count_cap=5)
        cipher = Cipher(fit, groups, freq)
        if random_letters:
            letters, weights = zip(*sorted(freq.items()))
            plain = "".join(random.Random(7).choices(letters, weights, k=4 * sum(s.n_tokens for s in slots)))
        else:
            plain = _plain_latin()
        lines, used, stats = cipher.encrypt(model, plain, slots, rng)
        n = sum(s.n_tokens for s in slots)
        INFO[name] = {
            "letters_per_word": used / n,
            "null_share": stats["nulls"] / n,
            "fallback_share": stats["fallback"] / n,
            "mean_tries": stats["tries"] / n,
            "key_size": sum(len(k) for k in cipher.keys),
            "decoded_ok": cipher.decrypt(lines) == plain[:used],
            "sample_plain": plain[:60],
            "sample_cipher": " ".join(lines[0]),
        }
        return lines, model.n_params + sum(len(k) for k in cipher.keys)
    return gen


ENTRIES = {
    "cipher: core": _entry("cipher: core", [CORE]),
    "cipher: tail": _entry("cipher: tail", [TAIL]),
    "cipher: prefix+core": _entry("cipher: prefix+core", [PREFIX_CORE]),
    "cipher: whole word": _entry("cipher: whole word", [WHOLE]),
    "cipher: core, random": _entry("cipher: core, random", [CORE], random_letters=True),
    "cipher: 2 letters": _entry("cipher: 2 letters", [PREFIX_CORE, TAIL]),
}
