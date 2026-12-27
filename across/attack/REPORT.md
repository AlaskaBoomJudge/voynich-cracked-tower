# Attack on "folded order" (2026-12-26, Opus 5.6)
**The leaf arrow survives. "Folded order F" survives as the best fit, but three parts of it are weaker than written: which leaf comes first, which sheet comes first, and the p values.** Own likeness code; only the loader, page table and book dealer were reused. Both readings, ZL / IT2a.

## What is weaker than claimed
1. **p .0002 for the leaf arrow is too small.** It comes from swapping backs, which tests "no tie between front and back at all", not "a tie with no direction". Sign flips over 11 leaves give .002 / .002. With the sheet as the unit it is .031 / .031, the smallest value 6 sheets allow. Whole words alone: .14 / .023.
2. **Which leaf of a sheet comes first is not settled.** The report compared only F, O and I. A fourth order, back leaf first (b-front, b-back, a-front, a-back), has the same leaf arrow and comes second of all 24. F beats it in 3 or 4 of 5 sheets, p .19 / .13. In books this comparison points the right way 88% of the time but rarely can pass with 5 sheets. So: a lean, cannot tell.
3. **F against O and I:** F wins in all 5 sheets, p .0625, the smallest value 5 sheets allow. "Never reached in 3,000 shuffles" tests against random page names, not against O or I.
4. **The inner-face join has no direction.** Left to right against right to left: p .44 / .50. It shows the pages are close, not which was first.
5. **Starting end: cannot tell.** Bottom-to-top joins lean to 105 first (+.17 / +.22 against +.06 / +.06), repeated words lean the other way, and the sheet order came from the same spelling.
6. **Parts 1, 2 and 5:** the "cannot tell" labels are right. No bug found that changes a number.

## What I could not break
- **Front runs into back:** 10 of 11 leaves, +.26 / +.28. It holds with fronts and backs centered separately (page-corner habits), first words out, leaf 115 out, letter triples, and words with p or f out (Astra's *pch* habit at the foot of fronts). With all tall signs out it shrinks to +.15 / +.17, p .007 / .010.
- **Lines shuffled inside each page** (keeps every page's overall spelling, kills position): p .0007 / .0007. So it is not just "same leaf looks alike".
- **It fades with distance.** Bottom of front to top of back +.37 / +.38, about the same as neighboring thirds inside one page (+.35 to +.39); top of front to bottom of back only +.08.
- **Transcriber's drift is unlikely.** People transcribe on to the next leaf too, but the join from a back to the next leaf in today's binding is +.01 / +.03 (p .39 / .31). The inner-face join is +.28 (p .001 or less). In books written in today's order that comparison comes out the other way 88% of the time. This also speaks against today's leaf order as the writing order.
- F ranks first of all 24 page orders with no sheet order used. In books the exact order is first 73% of the time, best of the four named ones 83%.

## Can the arrow test find direction in real books?
Yes, moderately. Books cut to the star pages in F order: right sign 89%, p .05 passed 44%. The star effect is three times the usual book size (.26 against .09), so stars are not ordinary prose here. Outside the stars: 40 of 66 leaves, +.04 / +.05, p .10 / .04. Books pass there 67% of the time, so this is a weak hint, not a null.

## Paragraphs cut in two
None shown. Full last lines: 4 of 23 page ends against 27 of 262 other paragraph ends, so four is unremarkable. Tall first signs: 22 of 23 page tops, 234 of 262 other paragraph tops, 150 of 799 other lines. But a tall sign could also be a page-top habit, so a cut paragraph cannot be fully ruled out.

## Bookkeeping
About 70 comparisons per reading. My first run had a rounding bug in the flip test (p printed as 0); fixed, a.txt is the corrected run. ZL and IT2a read the same ink and are not two confirmations. The leaf arrow was found first and tested after; nobody can test it on fresh star pages.

Files: a.py, a.txt, b.py, b.txt, c.py, c.txt.
