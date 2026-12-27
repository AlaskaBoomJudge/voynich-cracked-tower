# A and B plant sheets: letters differ, but line spacing could be the whole reason

> **CHECKED ([attack/REPORT.md](attack/REPORT.md)).**
> - **Stands:** on plant sheets the same words are shaped somewhat differently in styles A and B, also on words and sheets not used to find it.
> - **Two clumps, two hands:** not shown. No books by known scribes were measured beside it.
> - Two blind sorters put 16 and 17 of 21 sheets in the right style, all 6 B sheets both times. Line spacing matches their piles at least as well.
> - Line spacing may explain part of the difference, probably not all.
2026-12-26, Opus 5.6. Tests 1 to 3 of PROTOCOL.md. No control books yet. Blind sorting is prepared, not run.

**Result: the pass rule is not met. One clump or two: cannot tell. One hand or two: cannot tell.** The same words are written a little differently in A and B. But B lines are packed closer on every sheet, and A sheets with closer lines also drift toward the B letter shapes.

Used: 31 sheets (23 A, 8 B), 118 pages, 38 words with 8 or more copies on each side, 2,412 of 2,837 copies, 23 letter measures.

## What fails first
1. **Line spacing.** It alone separates A from B with no overlap (every B sheet at 34 px or less, every A sheet at 35 or more). Inside A, closer lines go with more B-like letters (r = -0.59, p = .003). Project that slope to B spacing and the A-B letter gap falls from +4.4 to -0.2 (95% -3.4 to +2.5). This is an extrapolation with a wide error, so it does not prove spacing is the cause. It means these data cannot separate "other writer" from "tighter lines".
2. **The two halves of the words disagree on clumps.** The rule needed both.
3. **Taking the page properties out harder** (slopes across all sheets) drops the A/B ranking from .97 to .73, p = .08.

## Test 1, form
| style not told | clump p | gap p | cut matches A/B |
|---|---:|---:|---:|
| Direction from half 1, judged on half 2 | .019 | .025 | 25 of 31 |
| Direction from half 2, judged on half 1 | .84 | .95 | 24 of 31 |
| 30 other word splits, median | .55 | .78 | 23 of 31 |

Only 3% of the other splits reach .05 on clumps and none on the gap. p is against 1,000 made-up books with one steady slide.

**Power:** two sharp clumps would show 97% of the time, and clumps 0.15 of the gap wide about 73%. Clumps 0.3 wide: 15%. So sharp clumps are unlikely; loose ones cannot be told from a slide.

**Style told, sheet left out:** ranking .97 (chance p = .001); 20 of 23 A and 8 of 8 B on the right side. The difference is real, on words not used to find it. Full-size photos give .90. There is no empty gap: A sheet G4 lies among the B sheets, and B1 and Q1 sit just over the middle. Against "style is a cut across one slide", p is .07, .31 and .10 (power .64, .18, .29). Cannot tell.

**What differs most, B against A, for letter size:** shorter l, smaller loops and lower height in d, narrower a, shorter words. The shorter l may be partly a crop effect, since tight lines cut its foot. Without l, tails, heights and word widths the ranking is still .97.

## Test 2, inside style
- Labels 2 and 5 differ less than A and B (13.9 against 30.7). That is rank 4 of 21 possible picks, and ordinary for A sheets too. If they differed as much as A and B, it would rank first 90% of the time, so a gap that large is unlikely. Only two sheets carry label 5.
- Label 3 has one sheet, and only f94r of it could be used: cannot tell.
- A does not clearly slide toward B with page order: r = +0.22, p = .15. Only r near 0.5 would be found reliably. Cannot tell.

## Test 3, same booklet
No sign that a booklet pulls A and B together. Only 1 of 10 A sheets is nearer to the B of its booklet than to A elsewhere. A-B pairs in one booklet are as far apart as pairs from different booklets (66.7 and 65.2, p = .56). A sheets in booklets 4 to 7 are not more B-like than other A sheets (p = .61). A pull under about 13, some 40% of the A-B step, would be missed.

## Word boxes
`across/attack_ink/fit.json` is about a line off on **f5v, f21v and f30r** (31 to 79 px) and 12 to 18 px off on five more pages. Work that used it on those pages should be checked. My fit (`fit.py`) searches the whole page and penalizes ink left just outside. I looked at the old boxes on 12 pages and the new ones on 10.

## Blind test, ready
`blind/` holds S01 to S21.png: daiin x4, dy, dal, same places, same small-letter height, gray, neighbors' ink wiped. The key is in `key.json`; **give the helper only the blind folder.** One rule for all sheets dropped spoiled copies.
- Ten sheets cannot be filled: A2, B2, B3, D4 (dal); D1, E3, O1 (dy); C1, F1, Q2 (daiin). dar, or and ol would have cost more sheets.
- Closer lines may still show in the letter shapes, so blind piles that match A and B would not settle the writer.

## Changes and limits
- f90 (all), f94v and all of f95 have no matching page photo or box fit, so O1 rests on f87 and Q2 on f94r.
- H1 includes f66r, which is not a plant page. Without f66r and f57r: ranking .98, clump p .007, gap p .16.
- Page properties were removed with slopes learned between pages of one sheet. Those slopes are weak, which is why point 1 matters.
- n, r, s, k and t fell in too few words for both halves; they are listed in run.txt but not tested. Some letter cuts are wrong; extreme values were capped.
- The spacing check (extra.py) was added after seeing the main result.
- Main variants: 4 with style not told, 30 word splits, 7 changed setups, 8 style-told rankings, 6 form checks.

**May be said:** "On plant sheets the same words are shaped somewhat differently in A and B, but line spacing changes with them, so this does not show two writers."

Files: fit.py, letters.py, run.py/.txt, extra.py/.txt, blind.py/.txt, maps.json, letters_half.csv, letters_full.csv, key.json.
