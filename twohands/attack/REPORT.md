# Attack on the A/B letter result
2026-12-26, Opus 5.6, independent skeptic. No control books.

**The letter difference between A and B survives. The claim of two clumps does not. One writer or two: cannot tell.** Without real books by one scribe and by two scribes, measured the same way, clumps may not be called two people. Neither may the blind piles.

## What fails first
1. **Two clumps.** The original finds them from word half 1 to half 2 (p .012 in my rerun) and not the other way (p .84). One smooth but lopsided group passes the same cut 26-27% of the time. Against such a group, p is .13. My 10 word splits, both ways: median p about .6 for each measure set.
2. **The blind piles as proof of a writer.** They match style, but match line spacing better.
3. **"Spacing could be the whole reason"** (the original's main warning) is also too strong. See below.

## Blind piles against the key
| | matches style | exact p | B sheets in the B pile | A sheets in the B pile |
|---|---:|---:|---:|---|
| Sorter 1 | 16 of 21 | .012 | 6 of 6 | 5 of 15: B1 C2 F4 G3 G4 |
| Sorter 2 | 17 of 21 | .004 | 6 of 6 | 4 of 15: B1 C2 F4 G4 |

- p counts the free choice of pile names. The sorters agree on 20 of 21, but they are probably the same kind of model looking at the same cells. Count them as one test, not two.
- **Line spacing guided them or travels with what they saw.** The 10 most tightly spaced sheets match sorter 2's B pile on 19 of 21. Inside A, tighter sheets went to B (p .02 with the spacing of the pages used). With my own sheet spacing that link is weaker (rho -.25, p .36).
- Photo ink darkness matches sorter 2 on 18 of 21 (inside A p .03). Edge sharpness (.91) and stroke width (.89) in the finished images also rank the styles, but follow the piles less (.70, .77). Stray strokes from the line above show in some cells: inside A p .10. Number of usable words: no sign (p .74). With 15 A sheets, small effects cannot be told.
- Scribe labels: 2 went 5 of 5 to B, 5 went 1 of 1, 1 went 4 of 15. Label 3 was not on the table. Nothing can be said about 2 against 5.
- Booklet: sheets of one booklet were not put together more often (p .73). Low power.
- The piles match the original's unlabeled cut on 19 and 18 of 21 (half 1 to 2), 17 and 16 (half 2 to 1). The pass rule still fails, because the clumps fail.

## Attack on the measured difference
Two sets: my own 18 whole-word measures with no letter cutting (OWN), and the original letter values scored with my code (LET). Sheet and words left out.

| | OWN | LET |
|---|---:|---:|
| A/B ranking (shuffled p .002 for both) | .97 | 1.00 |
| Pages with a strong box check only (97 of 118) | .93 | .91 |
| Middle of the line, not line 1 | .99 | .99 |
| No stroke width, fill or direction | .95 | 1.00 |
| No heights, tails or widths | .98 | .99 |
| Without f66r and f57r | .96 | 1.00 |

- **Box errors:** do not explain it. I looked at words from 16 pages, the 8 weakest included: right lines, a few single letters missed. My automatic check is weak (right word wins .93, but still .80 when boxes are moved one line).
- **Photo facts, stroke width, pen angle, letter size:** holding each fixed, or all but spacing together, leaves the step nearly whole (p < .001).
- **Choosing the direction:** the sheet being scored never helped choose it; chance reaches only about .73.

### Line spacing
- The original's "-0.2 left" depends on one recipe: page facts removed with slopes between pages of one sheet, then a slope from A carried on to B. I could rebuild it (-0.26 of 4.37).
- With LET and no page facts removed, spacing leaves 50-64% of the step (lower limits 4-12%). OWN: 74-89% (lower limits -1 to 28%).
- **Pages with about the same spacing (30-36 px, 13 A and 8 B sheets):** the letter step is still 77-99% of full size in all six set-ups, p .005 or less, though spacing differs by only 37% of the usual gap.
- At 33-37 px only 3 B pages are left: OWN 70-86%, LET 18-54%. Cannot tell for LET.
- Inside one page, tighter lines hardly change the letters (0-5% of the step). Local spacing is noisy, and a writer may set letter shape for the whole page, so this is weak evidence.
- Eight tightest A sheets called "B" by hand: ranking .71 (p .095) and .74 (p .045). Tightness does something inside A, much less than A against B.
- So spacing is probably not the whole reason, but not ruled out. Time, a recut pen, parchment and neighboring words were not tested.

## Few B sheets and weak nulls
- Dropping any one B sheet does not repair or break the clump result (.015-.035 one way, .72-.91 the other).
- **Labels 2 against 5: the original sentence does not hold.** LET ranks the gap 4 of 21 and the original 7 of 21 over 20 word splits, but OWN ranks it first (122 against 104 for A-B). With two label-5 sheets p cannot go under .048. Cannot tell.
- **Same booklet:** no sign (p .57, .80, .28). If A sheets moved halfway toward their booklet's B, it would be found 68%, 35% and 100% of the time; a quarter of the way, 22-53%. Cannot tell for small pulls.
- Page-order slide: cannot tell, as the original says.

## Safe
- "On plant sheets the same words are shaped somewhat differently in A and B. This holds on words and sheets not used to find it."
- "Line spacing changes along with style and may explain part of it; it probably does not explain all."
- "Blind sorting matched A and B better than chance, but matched line spacing at least as well."
## Not safe
Two clumps; two hands; "spacing explains it all"; "labels 2 and 5 differ less than A and B"; "no booklet effect"; two blind sorters as two independent proofs.

## Limits
About 150 looks, p values not corrected. The same-spacing test was chosen after seeing the first results. Both sets use the original's box places and the same photos. Scripts: blind_score.py, ext.py, hit.py, hit2.py, hit3.py, each with a .txt.
