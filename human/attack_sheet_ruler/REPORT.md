# Attack on "two leaves of one sheet share a pen angle"
2026-12-26, Claude Opus 5.6. Ranges are 95%, redrawing whole sheets. Attacked: [../pen/sheets.txt](../pen/sheets.txt), [../pen/faces.txt](../pen/faces.txt).

**Claim A holds. Claim B is a weak hint, not a finding.**

## The new ruler
- **EDGES** ([ruler.py](ruler.py)): from an ink edge, walk straight across to the facing edge. Take the middle width of level, upright, / and \ strokes; the four widths give the angle. Written words only. On made-up pages it reads about 6 degrees low, steadily (scatter 3 across letter mix, slant, size and blur; [made.txt](made.txt)). Strokes 15% heavier on the way down push it another 8 lower, so it shares that weakness with the old ruler. Two halves of a page's words usually differ by 1 to 2 degrees ([pages.txt](pages.txt)).
- **CHORD**: cuts the ink in 36 directions and looks for the direction with the most equal cuts. This is the truly different idea, but it failed on the real photos: blur moves it, page halves differ by 4 to 8 degrees or more, and it does not follow either other ruler (correlation -0.08). It gives a same-sheet gap too (15 or 20 against 24 or 29 degrees, p 0.01 to 0.02) and nothing for claim B, but since it is not reading pen angle I give that no weight. The versions tried are in [variants.txt](variants.txt); the one used is "peak6".
- The rule and the cutoffs were fixed on made-up pages and on page halves, before any sheet test or look at the old values. Afterwards EDGES against the old ruler: correlation 0.92 on 152 pages, usual difference 2 degrees. So the measuring is confirmed. It is the same photos, the same word boxes and the same basic idea (stroke thickness by direction), so it is **not a second, independent piece of evidence** about the book.

## Claim A: same sheet, same angle ([retest.txt](retest.txt))
| | Same sheet | Other sheets | Gap |
|---|---:|---:|---:|
| Old ruler | 3.4 | 7.1 | +3.7 [1.5, 6.1] |
| EDGES | 3.6 | 7.3 | +3.7 [1.4, 6.4], shuffled p 0.0002 |
| EDGES, no middle sheets | 2.9 | 7.4 | +4.5 [1.8, 7.7] |
| EDGES, every page given the same letter mix | 3.8 | 7.4 | +3.5 [1.2, 6.6] |
| EDGES, darkness, width, tilt, letters taken out | 3.7 | 7.3 | +3.7 [1.3, 6.3] |
| Label 1 / 2 / 3 | 5.1 / 2.0 / 1.2 | 8.3 / 7.1 / 6.0 | +3.1 [-0.8, 7.8] / +5.1 [0.2, 9.0] / +4.8 [0.6, 8.7] |

- Shuffled p is 0.01 or lower in each label. The label 1 range touches zero, so "in each label" is a little too firm for size. Leaving out any one quire keeps the gap between 3.2 and 4.0.
- It survives comparing only pages of the same picture type and language, and every strength cutoff.
- Is the test fair? With no sheet effect it gives false alarms 4 to 6% of the time at the 5% line, also with 2 or 3 sheets a quire ([fair.txt](fair.txt)). Slow drift through the book makes it more careful, not less.
- **One fault:** if some sheets are just steadier than others, false alarms rise to 16% or more. That cannot explain this result: a gap this large then came up in 0.6% of made-up books at worst, and flipping the direction of each leaf's own offset at random gives p 0.0002 ([more.txt](more.txt)). The two leaves really move together (correlation 0.57).
- Ink darkness, stroke width and letter mix are also shared by sheet. That fits a sheet written as one job. It could also partly come from shared parchment or photo conditions, though taking these out leaves the angle result alone.

## Claim B: same face agrees best
| | Same face | Two sides of a leaf | Neither | Other two minus same face | p |
|---|---:|---:|---:|---:|---:|
| Old ruler | 5.1 | 6.2 | 6.3 | +1.1 [0.2, 2.2] | 0.013 |
| EDGES | 5.0 | 6.1 | 6.1 | +1.1 [0.0, 2.5] | 0.010 |

- The test itself is fair: at most 6% false alarms at the 5% line in all planted cases, including a strong sheet effect.
- The old p asks only whether same face does well. Any of the three pairings could have won and been noticed; allowing for that, p is 0.04 (old) and 0.03 (EDGES).
- Leaving out any single sheet: p stays between 0.004 and 0.04. But sheet C1 alone supplies a large part; without the two most helpful sheets p is 0.08.
- Same face is closest in 19 of 36 sheets (old) and 14 of 30 (EDGES); chance is 12 and 10. Counting wins only, EDGES gives p 0.09.
- **Cutoffs:** it fades when only the clearest pages are kept (old at 1.6: +0.2, p 0.15; EDGES at 0.5: +1.1, p 0.38; at 0.6: -0.1, p 0.65). Few sheets are left there (9 to 18), so this is loss of power as much as evidence against.
- Label 2 shows nothing with either ruler (EDGES +0.2 [-0.8, 1.5]).
- Hair and flesh side do not explain it as a simple fixed shift: the inner-outer difference does not flip from sheet to sheet. The skin sides themselves were not checked.

## What may be said
The sheet was a unit of the writing: leaves that sit far apart in the finished quire match, while neighbors from other sheets do not. This speaks against writing straight through a bound quire. It does not show one sheet at a time in one sitting, or a different writer per sheet. "Face by face" stays a guess.
