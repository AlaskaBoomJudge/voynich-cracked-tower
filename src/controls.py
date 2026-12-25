"""Control texts: real language, a known cipher, and a known meaningless generator.

All files come from the ancillary bundle of Rozanova & Temerev (arXiv 2608.17096)
and are read as plain data. Natural-language and cipher controls are cut to the
Voynich token count and reflowed onto the Voynich line-length template, as in
that paper. Self-citation output keeps its own lines, because line structure is
part of that generator.
"""
from __future__ import annotations

import re
from pathlib import Path

from fingerprint import Lines, reflow

RAW = Path(__file__).resolve().parent.parent / "data" / "raw" / "rt2026"


def _read(name: str) -> str:
    return (RAW / name).read_text(encoding="utf-8", errors="replace")


def _latin_tokens(text: str) -> list[str]:
    text = re.sub(r"<[^>]*>", " ", text).lower()
    return re.findall(r"[a-z]+", text)


def _eva_lines(text: str) -> Lines:
    return [ln.split() for ln in text.splitlines() if ln.strip()]


def pliny() -> list[str]:
    return _latin_tokens(_read(
        "data__voynich-units__herbal__pliny_the_elder.naturalis_historia.part.5.books_21-25.tess"))


def caesar() -> list[str]:
    return [t for i in (1, 2, 3)
            for t in _latin_tokens(_read(f"data__voynich-units__latin__caesar.de_bello_gallico.part.{i}.tess"))]


def italian() -> list[str]:
    text = _read("data__voynich-units__italian__26166.txt")
    start = text.find("*** START")
    end = text.find("*** END")
    if start >= 0:
        text = text[text.find("\n", start):end if end > 0 else None]
    text = text.lower()
    return re.findall(r"[a-zàèéìíòóùú]+", text)


def german() -> list[str]:
    """Grimmelshausen, Simplicissimus (17th-century German), from the same bundle."""
    text = _read("lm_german.txt")
    start = text.find("*** START")
    end = text.find("*** END")
    if start >= 0:
        text = text[text.find("\n", start):end if end > 0 else None]
    return re.findall(r"[a-zäöüß]+", text.lower())


def naibbe_greshko() -> list[str]:
    """Greshko's own Naibbe encryption of Pliny, Naturalis Historia XVI."""
    return [t for ln in _eva_lines(_read("data__controls__naibbe__greshko_nathist_output_ciphertext.txt"))
            for t in ln]


def self_citation(seed: int = 1) -> Lines:
    return _eva_lines(_read(f"data__controls__selfcitation__selfcite_seed{seed}.txt"))


def truncate(lines: Lines, n_tokens: int) -> Lines:
    out: Lines = []
    left = n_tokens
    for ln in lines:
        if left <= 0:
            break
        out.append(ln[:left])
        left -= len(out[-1])
    return out


def all_controls(template: list[int]) -> dict[str, Lines]:
    n = sum(template)
    return {
        "latin_pliny": reflow(pliny()[:n], template),
        "latin_caesar": reflow(caesar()[:n], template),
        "italian": reflow(italian()[:n], template),
        "naibbe_greshko": reflow(naibbe_greshko()[:n], template),
        "selfcite_1": truncate(self_citation(1), n),
        "selfcite_2": truncate(self_citation(2), n),
    }
