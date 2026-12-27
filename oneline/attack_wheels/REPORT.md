# Attack on the long-wheel and drift reports (oneline/wheels/, oneline/drifts/)
2026-12-26, Opus 5.6. Own code. Readings ZL and IT2a, same 47 sheets.

**No wheel, wave or drift survives, in either reading. But one claim breaks: the "ends do not meet" score cannot rule out a ring. And one answer gets firmer: short wheels inside pages.**

## 1. What broke
- **The ring test is blind to a ring.** It takes the two ends of the line and asks if they are close. On a real ring the main direction picks two OPPOSITE points as "ends", so they are always far apart. Planted closed rings, put through the same steps, score .98 (straight = 1, real book .85 to .88). 98 to 99% of planted rings with only counting noise score .87 or more; 62 to 98% with sheet scatter added. The helper's planted rings were found only because their joint was put exactly at A plants and bathing.
- **A different check does speak against a full, even ring.** Seen from the middle of the best-fitting circle, the real sheets leave 108 degrees empty (IT2a 107), and their distance from the middle is uneven (.24, IT2a .25). None of 2,400 planted closed rings (even or in five clumps, three amounts of scatter) reached either number. I made this check after seeing the first one fail. A ring with a third of its sheets lost would still fit.
- **The slow swing of 19 to 24 sheets is drift leaking in.** With my own shuffles it looked like a lead: all signs together, p .014 and .034 (ZL), .051 and .021 (IT2a). The cube was taken out along rank, but the sheets are not evenly spaced on the line. With a cube of the place itself also taken out: p .46, .53 (ZL), .95, .66 (IT2a). This also explains the helper's page-by-page .017 and .010.

## 2. Near-hits, tried on the other half and on IT2a
| near-hit | reported | mine, same half | other half | IT2a |
|---|---|---|---|---|
| words ending in l, every 18.1 lines | .051 | .054 (strength 10.6) | strength 3.4 | strength 3.0 and 0.6: gone |
| word end to next word start | r +.38 | +.36, p .015 | -.27 | +.22, p .17; -.27: turns round |
| word variety | +.42, other half +.05 | +.41, p .011 | +.08 | +.43, p .006; +.01: one half only |

IT2a reads the same pages, so it checks the reading, not chance.

## 3. Wheels: replicated, and made stronger
- **Beat across sheets.** 24 searches of my own (2 readings, 2 clocks, 3 ways, 2 strengths): lowest p .054, twice, at different places. Nothing.
- **Inside pages, no sheet order needed, all lines used together.** The helper split the lines in halves here for no reason; that cost power. My test adds up waves inside sheets and compares with lines shuffled inside each page.
  - First run "found" waves (p .003): qo, t, l, y at periods longer than a page. **That is page layout, not a wheel:** shares change from top to bottom of a page. With each page's own bend taken out, nothing: p .33 and .69 (ZL), .21 and .81 (IT2a). I chose the bend after seeing the first run.
  - Planted wheels at 100 to 200 words (12 to 24 lines), starting anew at a random point on every page: a 25% wheel is found in 93 to 100% for the five common choices (k, ch/sh, ends y, ends l, starts qo) and in 81 to 89% over all 11. p and f are mostly missed. A 10% wheel: 23 to 53% (75 to 92% if the beat runs on from page to page inside a sheet). 5% not tried.
  - Wheels with mixed-up settings are found nearly as often as smooth ones at 25%.

## 4. Replanted across sheets (20 per case, five common choices, both halves, the better of two strengths)
| 25% wheel | order right | searched in our half orders | neighbors swapped | order right, 10 gaps of lost text |
|---|---|---|---|---|
| 200 words | 80-85% | 90-95% | 55-80% | 75-95% |
| 1,000 words | 80-90% | 10-20% | 0-30% | 65-70% |
| 5,000 words | 45-60% | 0-5% | 0% | 0% |

- "Cannot tell" from about 1,000 words up is right. At 200 words my test is less blind than the helper's (he had 9 to 21% with swaps).
- The half-order column is too kind: it assumes our all-lines order is the true one. Lost leaves and skipped pages also break long beats; the helper named this but did not measure it.

## 5. What held up
- Order and test are kept on separate lines; no circular use found in the wheel test. Random sheet orders are a fair comparison there. My loader gives the same sheets, words and places (30 of 47 sheets move between half orders; IT2a 31).
- New drifts: none. Power claim holds: r .7 found in 98%, r .5 in 28 to 41%, r .3 in 1 to 5%. Place inside groups agrees only r .79 between halves, which weakens every inside-group drift.
- Pen and ink are the same numbers in both halves: one witness, not two.

## 6. Safe sentences
1. "Inside pages we found no steady wheel of about 100 to 200 words (12 to 24 lines) that causes a quarter or more of a common spelling choice; we would very likely have seen one." (Not for p or f.)
2. "For weaker wheels, for beats of about 1,000 words or more, and for slow waves over many sheets, we cannot tell."
3. "We found no new drift along the line; only a strong one (r about .7) is ruled out."
4. "The sheets do not fill a closed, even ring; an open bend fits, and a ring with many lost sheets is not ruled out."

**Not safe:** "the ends do not meet, so it is no ring"; "firm answer" for the ring; "no slow wave"; "no wheel" without its limits.

## 7. Count
80 p-values on the real book: 24 beat across sheets, 4 + 12 inside pages, 32 waves, 8 drifts. Plus 2 ring scores and 2 shape numbers per reading. Planted: 120 wheel cases across sheets, 36 + 16 inside pages, 10 ring or arc worlds, 12 drift cases. Paragraph clock, across order and reversed orders were not repeated. A line counts as one point in my wheel tests, so nothing shorter than 50 words was tried.

Files: wbase.py and base_it.py (loaders; the IT2a loader is copied from oneline/attack_text), t0, tm (timing), wheels, inside, perpage, drifts, extra (.py and .txt), go.sh.
