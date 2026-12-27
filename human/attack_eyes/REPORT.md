# Attack on "eyes or memory"
2026-12-26. Own code, 125 pages, 213 fake texts. Numbers are likeness x100. Brackets are 95% ranges from redrawing pages.

## Verdicts
| Claim | Verdict |
|---|---|
| 1. Like the line above, not clearly like the word straight above | **Holds with limits.** Level is solid. "No clear peak" is right, "no peak" is not shown |
| 2. Copying from straight above is not the main source | **Holds with limits.** True for a narrow or medium glance. Not for a wide glance |
| 3. Memory cannot be ruled out | **Holds** |

## The recount
| | peak | slope | level |
|---|---|---|---|
| Their numbers | +0.21 | +0.19 | +1.15 |
| My code | +0.21 [-0.23, +0.67] | +0.19 [-0.19, +0.65] | +1.15 [+0.93, +1.40] |
| Real ink positions, 118 pages | +0.17 [-0.31, +0.71] | +0.13 [-0.31, +0.57] | +1.21 [+0.98, +1.48] |
| Second reading (IT2a), ink | +0.19 [-0.24, +0.60] | +0.29 [-0.17, +0.71] | +1.12 [+0.85, +1.40] |

- Counting signs misses the true sideways offset by about 1.3 signs (typical), over 4 signs in 10% of pairs. Drawing gaps are not the problem.
- One sign off and edit distance agree: level clear, peak and slope unclear.
- Exact same word, ink positions: peak +0.34 [+0.03, +0.69]. In IT2a +0.26 [-0.01, +0.54]. A weak hint, one of many looks.

## The control
- With no control the peak is +0.77 [+0.32, +1.27].
- With the same places on OTHER pages as control it is **+0.50 [+0.06, +0.99]**. So the null depends on using lines 5 to 9.
- Lines 5 to 9 apart have a small peak of their own against other pages: +0.27 [+0.02, +0.55]. That is too far for a glance, so it is likely a same-place effect.
- The lines 5 to 9 control takes little from planted eyes (peak 1.21 before, 1.07 after). It is a fair control.

## Fakes: how firm is claim 2?
| Planted | peak (spread between texts) | level | at or under the book's peak |
|---|---|---|---|
| Eyes, tuned, 30 texts | +1.07 (0.27) | +1.43 | 0 of 30 |
| Eyes, looking half as often | +0.62 (0.14) | +0.56 | 0 of 12 |
| Eyes, three lines deep (sy 3) | +0.77 (0.26) | +0.83 | 0 of 12 |
| Eyes, wide (sx 40) | +0.53 (0.24) | +1.42 | 0 of 12 |
| Eyes, any place in the lines above | +0.25 (0.22) | +1.25 | 5 of 12 |
| Eyes, wide and three lines deep | +0.22 (0.18) | +0.73 | 4 of 12 |
| Memory, tuned, 30 texts (slope +0.51, 0.18) | +0.06 (0.15) | +0.85 | 25 of 30 |
| Memory, slow (slope +0.02, 0.15) | +0.03 (0.16) | +0.54 | 8 of 9 |

- Their +1.26 came from 8 texts. Thirty give +1.07. The gap to the book is 3.2 fake spreads, or 2.4 if the book's own error is added. With no control it is 2.0, or 1.4.
- Redrawing pages gives about the same error (0.23) as writing a new text (0.27). The ranges are fair.
- The book's range reaches +0.67, so up to about half of the planted looking fits inside it.
- A scribe who picks from anywhere in the lines above makes the level and no peak. The test cannot see that scribe.

## A problem for every planted version
- **Too many exact repeats.** The exact-word level is +0.19 in the book, +1.11 with tuned eyes, +0.61 with tuned memory. The book's likeness is mostly near-forms.
- **Paragraphs matter in the book.** Lines two apart: +1.29 inside a paragraph, +0.21 across a break. The gap is +1.07 [+0.59, +1.58]. The largest gap in 213 fakes is +0.61. With line role held fixed it shrinks to +0.59 [+0.03, +1.12].
- **Slow fall.** Likeness at 1, 2, 3, 4 lines is 1.43, 1.07, 0.79, 0.51. Tuned memory falls too fast (0.90, 0.31, 0.18). Slow memory, deep eyes or a mood per paragraph fits the shape better.
- Simple drift ("ruts") reaches a level of only +0.20. A mood that restarts at paragraphs was not built, so it remains an untested explanation.

## Bugs
- No bug changes a number. The header of power.py says star and bathing pages; the code also uses plant pages. Eight texts per version is thin.

## Say instead
Words resemble the line above, about equally at every sideways place we can resolve. A scribe who mostly copies the spot straight above would very likely have shown. A scribe who glances anywhere in the lines above, remembers, or keeps a mood through a paragraph would not.

Files: core.py, real.py, place.py, fakes.py, tally.py and their .txt outputs.
