"""The Voynich corpus as used for every measurement, plus quire splits."""
from __future__ import annotations

import voynich


def primary_lines() -> list[voynich.Line]:
    """Primary paragraph loci (P0, P1), the corpus Rozanova & Temerev measure."""
    return [ln for ln in voynich.load() if ln.kind == "P" and ln.subkind in "01"]


def as_tokens(lines: list[voynich.Line], uncertain_as_space: bool = True) -> list[list[str]]:
    """Token lines with unreadable / rare-glyph tokens dropped."""
    out = []
    for ln in lines:
        toks = [w for w in ln.words(uncertain_as_space) if voynich.is_clean(w)]
        if toks:
            out.append(toks)
    return out


def split_by_quire(lines: list[voynich.Line]) -> tuple[list[voynich.Line], list[voynich.Line]]:
    """Deterministic fit / held-out split: alternate quires in manuscript order.

    Both halves contain Currier A and B material and several sections.
    """
    order: list[str] = []
    for ln in lines:
        if ln.quire not in order:
            order.append(ln.quire)
    fit_q = set(order[0::2])
    fit = [ln for ln in lines if ln.quire in fit_q]
    held = [ln for ln in lines if ln.quire not in fit_q]
    return fit, held
