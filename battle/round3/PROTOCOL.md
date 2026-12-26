# Battle of the fakes, round three: rules, written before any newcomer was scored
2026-12-26, Claude Opus 5.6.

**What I knew when writing this.** All scores of rounds one and two, and those of Kestrel, Jackdaw and the pen-and-paper rules. The authors' own reports on the two newcomers: the line maker hits 6 of 7 hard measures (version 2), the grille passes 14 of 14 checks. I had read both programs. No newcomer text had been made or scored.

## Matches and judges
Unchanged: matches A1, A2, B1, B2, 40 texts per program, same layout for all. Judge 1a (34 tests), copying check, detective: exactly as in [round two](../round2/PROTOCOL.md).

## Who is ranked (16)
The 11 of round two, with the same texts. Three made since then: **Kestrel** (Astra 6.3), **pen-and-paper rules** and **Jackdaw** (both Claude), with their existing texts. Two newcomers:
- **Line maker** by adourish ([github.com/adourish/voynich](https://github.com/adourish/voynich), MIT, commit 6fee816). **Version 2 is ranked**, because it has the best score in its author's own report. Refitted on the learning sheets with the author's own recipe and yardstick, since the published setting was fitted on pages we judge. Shown, not ranked: versions 1, 3, 4 refitted, and version 2 with the published setting.
- **Chained grille** by lingengyuan ([github.com/lingengyuan/voynich-bench](https://github.com/lingengyuan/voynich-bench), MIT, commit acec694). It does not learn: all its numbers are set by hand, for the whole book. **Our refit is ranked**: same steps, but its tables of word parts and word lengths and its two line-edge rates are counted on the learning sheets, and its other seven rates are searched with the author's own distance. That is a gift from us. Shown, not ranked: as published, with the section row that suits the style.

Changes to both: file reading and rare signs. The grille writes lines of 8 words; it is told our real line lengths, so its line-start and line-end rules fall in the right place. If an unranked version beats the ranked one, the findings must say so.

## Other people's tests: six lists now
The four of round two, plus:
- **adourish:** the ten frozen measures (measures.py) and signs per word. Our text has no drawing gaps, so the made-text loader is used for real pages too.
- **lingengyuan:** the 16 measures and the 15 residuals, without "words per line" (fixed by the layout).

Same marks, same rule: average rank over the lists, and an author's own program is taken out of the author's own list. For comparison the board with the old four lists is shown too.

## When is it settled
A place counts as settled only if it holds in 95% of 2,000 redraws, as before.

## My bets
Line maker: 65 to 78 on the 34 tests, between our wheels and the skribe. Grille: 30 to 50, because it invents its words instead of learning them. Kestrel stays first on all three boards. The detective catches the line maker about 90% and the grille about 100% of the time.

## Notes added after scoring (2026-12-26). Nothing above was changed
- **The grille refit had a mistake of ours.** We wrote that it used the author's own distance. It did not: two rules saying "at least 3" had become "within 1 of the real value". Our own checkers found it. The corrected refit scores 35.1 instead of 32.7. It stays last. It was not a gift either: the published numbers do a point better.
- **The drift wheel's texts are new.** Its program does not give the same text twice from one seed. Its detective score here is for the new texts.
- **The page-copying check was added late.** The round two reviewers had asked for it and it was left out of these rules by mistake. It is shown but not used for ranking.
