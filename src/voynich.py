"""Parser for the Zandbergen-Landini IVTFF transliteration (EVA alphabet).

Stdlib only. Produces a list of Line records carrying page metadata, so that
every statistic can be split by quire, section, Currier language, or scribe.

Markup handled:
  <f1r> <! $Q=A $I=H $L=A $H=1 ...>   page header with variables
  <f1r.1,@P0>  text                   locus: id, position marker, type
  .   certain word space        ,   uncertain word space
  [a:b]   alternative readings (first is taken)
  {xyz}   ligature / unusual glyph group (contents kept, apostrophes dropped)
  @NNN;   rare glyph (mapped to RARE)
  ?       unreadable glyph
  <->     gap where a drawing interrupts the line (treated as a certain space)
  <%> <$> paragraph start / end
  <!...>  inline comment (dropped)
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

RARE = "*"
DEFAULT_PATH = Path(__file__).resolve().parent.parent / "data" / "raw" / "zl" / "ZL3b-n.txt"

_PAGE = re.compile(r"^<(f\w+)>\s+<!(.*)>\s*$")
_LOCUS = re.compile(r"^<(f\w+)\.(\w+),(.)(\w)(\w?)>\s*(.*)$")
_VAR = re.compile(r"\$(\w)=(\w+)")
_ALT = re.compile(r"\[([^\]:]*):[^\]]*\]")


@dataclass
class Line:
    page: str
    locus: str
    marker: str          # @ new unit, + continuation, * new paragraph, = paragraph end ...
    kind: str            # P paragraph text, L label, C circular, R radial
    subkind: str
    quire: str
    section: str         # $I: H herbal, B biological, S stars/recipes, P pharma, Z zodiac, A astro, C cosmo, T text
    language: str        # Currier A / B / "" when unassigned
    hand: str            # scribe number, "" when unassigned
    para_start: bool
    para_end: bool
    # tokens[i] is a word; joins[i] says what followed it: "." certain, "," uncertain, "" end of line
    tokens: list[str] = field(default_factory=list)
    joins: list[str] = field(default_factory=list)

    def words(self, uncertain_as_space: bool = True) -> list[str]:
        """Word list. If uncertain_as_space is False, comma-separated pieces are fused."""
        if uncertain_as_space:
            return list(self.tokens)
        out: list[str] = []
        cur = ""
        for tok, j in zip(self.tokens, self.joins):
            cur += tok
            if j != ",":
                out.append(cur)
                cur = ""
        if cur:
            out.append(cur)
        return out


def _clean(text: str) -> tuple[str, bool, bool]:
    para_start = "<%>" in text
    para_end = "<$>" in text
    text = text.replace("<->", ".")
    text = re.sub(r"<[^>]*>", "", text)
    # alternatives can nest one level through ligature braces; repeat until stable
    prev = None
    while prev != text:
        prev = text
        text = _ALT.sub(r"\1", text)
    text = re.sub(r"@\d+;", RARE, text)
    text = text.replace("{", "").replace("}", "").replace("'", "")
    text = text.replace(" ", "")
    return text, para_start, para_end


def _split(text: str) -> tuple[list[str], list[str]]:
    tokens: list[str] = []
    joins: list[str] = []
    cur = ""
    for ch in text:
        if ch in ".,":
            if cur:
                tokens.append(cur)
                joins.append(ch)
                cur = ""
            elif joins and ch == ".":
                joins[-1] = "."      # ",." or ".." collapses to a certain space
        else:
            cur += ch
    if cur:
        tokens.append(cur)
        joins.append("")
    elif joins:
        joins[-1] = ""
    return tokens, joins


def load(path: Path | str = DEFAULT_PATH) -> list[Line]:
    lines: list[Line] = []
    meta: dict[str, str] = {}
    page = ""
    for raw in Path(path).read_text(encoding="latin-1").splitlines():
        if not raw or raw.startswith("#"):
            continue
        m = _PAGE.match(raw)
        if m:
            page = m.group(1)
            meta = dict(_VAR.findall(m.group(2)))
            continue
        m = _LOCUS.match(raw)
        if not m:
            continue
        pg, locus, marker, kind, subkind, text = m.groups()
        text, ps, pe = _clean(text)
        tokens, joins = _split(text)
        if not tokens:
            continue
        lines.append(Line(
            page=pg, locus=locus, marker=marker, kind=kind, subkind=subkind,
            quire=meta.get("Q", ""), section=meta.get("I", ""),
            language=meta.get("L", ""), hand=meta.get("H", ""),
            para_start=ps, para_end=pe, tokens=tokens, joins=joins,
        ))
    return lines


def is_clean(word: str) -> bool:
    """True when the word has no unreadable or rare glyphs."""
    return "?" not in word and RARE not in word


def paragraph_lines(lines: list[Line]) -> list[Line]:
    return [ln for ln in lines if ln.kind == "P"]


if __name__ == "__main__":
    import collections
    import sys

    ls = load(sys.argv[1]) if len(sys.argv) > 1 else load()
    pl = paragraph_lines(ls)
    words = [w for ln in ls for w in ln.tokens]
    pwords = [w for ln in pl for w in ln.tokens]
    print("pages", len({ln.page for ln in ls}), "loci", len(ls), "paragraph lines", len(pl))
    print("tokens all", len(words), "paragraph", len(pwords),
          "fused-uncertain paragraph", sum(len(ln.words(False)) for ln in pl))
    print("types all", len(set(words)), "clean tokens", sum(is_clean(w) for w in words))
    print("kinds", dict(collections.Counter(ln.kind for ln in ls)))
    print("language (lines)", dict(collections.Counter(ln.language for ln in ls)))
    print("top words", collections.Counter(words).most_common(12))
    print("glyphs", "".join(sorted(set("".join(words)))))
