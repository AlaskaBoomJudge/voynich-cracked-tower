# Do the letters of a key word add up to a place in the line? (2026-12-27, Opus 5.6, attacked: no key found holds, but it covers less than first written)

> **CHECKED by a second agent with its own code. This box replaces the text below where they differ.** Details: [attack/REPORT.md](attack/REPORT.md)
> - **Holds:** no key found. The near miss below is a fair lucky draw.
> - **Out:** a key in the line's own first word with one fixed table, pointing anywhere in the line, used in about 70% of the lines or more.
> - **Cannot tell:** first-word keys with small sums, or with 10 to 20% filler lines; keys in fewer than about two thirds of the lines; one sum over a whole first line. Keys from a page's or paragraph's first line are tested more weakly.
> - **The planted keys below were too easy.** They used key words moved around the page. With a fresh fitting word for each line and one line in five wrong, small sums were found 7 of 36 times, wide sums 20 of 36.
> - **New check without any table:** the first word's letters say a little about how many words the line has (r .08 / .05), but so do other words of the line. A key pointing anywhere in the line would give about .24.
> - **i strokes over the whole first line:** mostly page width.

**Result: no key found.** Best of all 72 checks, corrected: p .23 in ZL, .42 in IT2a. The new check that needs no odd word (do short lines have small sums?) does not pass either. It would have seen a first-word key if nearly every line used it and its sums were not very small. For a key made from a whole first line, or one whose sums are nearly always small, the answer is **cannot tell**.

Rules: [PROTOCOL.md](PROTOCOL.md). Scripts: run.py, show.py, near.py. Full output: [run.txt](run.txt).

**What is new.** Only some signs count (S1), full sums, and the fit check. The odd-word half of S2 (first sign only) and of V2 (a new table per page) mostly repeats [oneword/](../oneword/FINDINGS.md), which had already failed.

## How often planted keys are found
Found = beats the .05 mark for the best of all 72 checks. In brackets: the learned table was also right (same place for 80% of unseen key words).

| Key taken from | Odd word, +1.0 units (of 20): S2 / S1 / full sum | Odd word, +0.4 (of 20) | Fit, small sums (of 10) | Fit, wide sums (of 10) |
|---|---|---|---|---|
| A. line's own first word | 20 (20) / 20 (17) / 20 (20) | 20 / 15 / 20 | 10 (10) / 10 (9) / 10 (7) | 10 / 10 / 10 |
| B. paragraph's first line, word by word | 20 (20) / 20 (20) / 20 (17) | 20 / 18 / 16 | 10 (4) / 10 (8) / 9 (2) | 10 / 10 / 10 |
| C. page's first line, word by word | 20 (18) / 20 (20) / 20 (18) | 20 / 13 / 15 | 10 (0) / 9 (7) / 8 (2) | 10 / 10 / 10 |
| D. whole first line, one sum | 20 (18) / 20 (20) / 14 (5) | 20 / 20 / 9 | **0 / 0 / 2** | 7 / 7 / 3 |

- Small and wide were measured before planting. Small sums: with swapped key words, 1-5% of lines would be too short for their sum. Wide: 8-25%.
- With one key word in five wrong (moved words, the easy case), the fit check still finds A 10 of 10; B 7 to 10; C 7 to 10; D 0 or 1.
- An odd word only +0.14 units odder is mostly missed (0 to 11 of 20).
- V2, table changing by page / side / sheet: +1.0 units 10 of 10 each; +0.4 units 5, 7 and 10 of 10.

## The Voynich
z against 200 shuffles, ZL / IT2a. Nothing here passes after correction.

| Key taken from | Odd word: S2 | S1 | full sum | Fit: S2 | S1 | full sum |
|---|---|---|---|---|---|---|
| A | -2.0 / -1.1 | -0.4 / -1.6 | -2.5 / -0.7 | +0.3 / -0.2 | 0.0 / +0.8 | -1.8 / -1.8 |
| B | -0.8 / -1.3 | +0.1 / +0.1 | -1.0 / -0.3 | +0.4 / -0.9 | +0.3 / -0.2 | **+2.8 / +0.6** |
| C | +0.8 / +0.8 | +0.5 / +0.3 | -1.6 / +0.3 | -0.5 / +0.5 | +1.1 / +1.5 | **+2.2 / +2.5** |
| D | +1.8 / +2.5 | +0.2 / +0.2 | -1.4 / -1.4 | +1.2 / +0.8 | +0.7 / +0.2 | +2.1 / +1.8 |

- **Fit checks corrected only among themselves (24):** p .045 in ZL, .13 in IT2a. The rules ask for correction over everything and for both transcriptions, so this is no pass.
- **V2, no table needed:** best of 12, p .64 / .62.
- **Fixed tables by look** (i=1; i, l, o; i, d, y): none passes.
- **Side checks:** fixed tables with wrapping (360), p .76 / .78. Fit with swaps inside the section, p .07 / .12. Its best column counts the i strokes of the whole first line (z +2.7 / +2.4). That may be no more than page width: wide pages have longer first lines, so more strokes, and longer lines below. The attack tested this: mostly page width. Do pointed-at words differ as a group: no column is low in both transcriptions.
- **Trivial tables:** the learned first-sign table for A gives place 2 or 3 in 95% of lines (ZL).

**The near miss (full sum, C), looked at after the result.** The search has some luck in it. With ten fresh searches the middle z is +1.6 / +1.3 (range +0.5 to +2.6 and +0.1 to +2.3), so the first run was a lucky draw. Without lines beside drawings it is +0.3 / +0.3 (planted keys then found 4 of 10 with small sums, 10 of 10 with wide). It is not a lead. The other near miss (full sum, B) is already gone in IT2a.

## What this does not cover
- A key whose sums are so small that they fit nearly every line anyway. The fit check cannot see it.
- Key D in the fit check, and full sums over a whole first line with a mildly odd word.
- An ordinary-looking word **and** a table that changes by page: V2 needs an odd word.
- A key in only some lines, a key kept elsewhere, a table that changes line by line.
- Learned tables with wrapping (only fixed ones were tried).

## Deviations and choices
1. **The first planted run was replaced (first_try/).** The search had assumed very odd hidden words (weight 0.7), so it missed mild ones: S1 at +0.4 units was found 0 to 9 of 20. The weight was set to 0.25 on planted texts only, before any real result; now 13 to 20 of 20.
2. **The real ZL run was cut off by an app restart** at 125 of 201, with nothing saved. It was run again from the start with the same script and seeds.
3. **72 columns, not 30:** the fixed tables, both counting directions and "same first word" in V2 were added, all inside the correction.
4. **"Found" means the signal is seen, not that the table is right.** In the fit check with small sums the right table often is not recovered. The rules said a search that misses planted tables more than 20% of the time gives "cannot tell". Read that strictly and the small-sum fit check is conclusive only for S2 A, S1 A and S1 B.
5. The 5% limit on sums past the line end is a penalty in the search, not a hard wall.
6. Power was measured in ZL only. IT2a is a second reading of the same pages, not an independent repeat.
7. near.py was written after the result. plain.py (plain reasons, all key forms) was written before it, but only its swap rules were used, for the near miss, because the fit check did not pass.

No picked words were read, printed or translated.

**Safe sentence:** We found no sign that the letters of a line's first word, or of the matching word in the paragraph's or page's first line, add up to a place in the line; a key with very small sums, or one sum taken from a whole first line, could have been missed.
