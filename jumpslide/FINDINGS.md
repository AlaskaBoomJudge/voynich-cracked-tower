# Jump or slide? (2026-12-26, Claude Opus 5.6)

> **CHECKED ([attack/REPORT.md](attack/REPORT.md)): partly broken.**
> - **Stands:** in the long pages (stars, bathing) likeness fades with distance. In A plants the front and back of a leaf differ more than the two halves of one page.
> - **Falls:** "slides". New starts at unknown places give the same curve. Say "changes along the page".
> - **Falls:** the bathing jump at the page turn. Mostly foot against head, which also differ on one and the same page.
> - **Falls:** "no sign that the side is the unit", for A plants: a weak lean the other way, gone after correction.
> - **A new key per side:** as the only cause it is out for the long pages, as one part it is unlikely there, in the plant pages it is open. **Key against copying: cannot tell.**
**It does both. Inside long pages the flavor slides. At a page turn it jumps in the plant pages, but not in the star pages. Whether a cipher key is behind it: cannot tell.** Not yet attacked by a second worker.

A new key per page, side or sheet, with nothing else going on, does not fit the long pages: such a key keeps the flavor level, and here it fades. A key plus some drift or copying remains possible.

## What failed or stayed open
1. **Key against copying: cannot tell.** The pooled score is 83% (matched strength, tests 2 and 4), above our 80% line, but that is misleading. A writer who copies from the whole page above him is called a "key" 97% of the time. Only copying from the last few lines is told apart (100%). I count this as failed. A fixed word list per page also looks like a key.
2. **Test 4, many choices changing at one spot: not passed.** Corrected p .19 in ZL, .012 in IT2a. The choices do not change at the same place more than chance (p .51, .14). That "same place" measure fired in at most 15% of any kind of known text, keys included, so it is blind.
3. **Side of the sheet as the unit (the idea behind the question): no sign.** The two pages of one side are no more alike than front and back of one leaf (p .35, .40). Side beyond sheet: p .08, .10. Known texts with a key per side showed it every time, at half the Voynich strength too. A smaller side effect on top of the sheet could hide.
4. **Short pages (plants, jars):** two pieces only, so no word on slide or key inside them. Jars are too few for anything.

## What held
| Likeness of flavor, x1000 | ZL | IT2a | p (ZL / IT2a) |
|---|---:|---:|---|
| Neighboring pieces inside a page | 4.6 | 4.9 | |
| Over the page turn, front to own back | 2.1 | 2.3 | jump: .001 / .002 corrected |
| Across the fold, same side | 2.2 | 2.4 | jump: .001 / .002 |
| To another sheet | -0.3 | -0.3 | jump: .0002 / .0002 |
| Long pages, pieces 1, 2, 3, 4 steps apart | 4.8, 3.7, 3.2, 2.8 | 5.0, 4.0, 3.2, 2.8 | fade: .0008 / .0008 corrected |
| Shared by the whole sheet | 2.5 | 2.5 | .0002 / .0002 |
| The page's own, beyond leaf and side | 1.6 | 1.8 | .0005 / .0002 |

5. **The slide (main test).** It shows with 4, 5 and 6 pieces, in stars and in bathing, and with any one long sheet left out. About half of the likeness is steady over the page and half fades. The range is wide: 20 to 68% steady.
6. **A steady key alone is out for the long pages.** None of 408 keyed books, weak to strong, faded this much. Copying from the whole page alone does not fit either (0 of 68). Copying from recent lines alone fades too much (136 of 136). Slow drift, a key per sheet plus drift, and a word stock per sheet plus copying can all give this picture.
7. **The jump depends on the section (looked at afterward).** Values are inside minus page turn, ZL.

   | Section | Jump | p |
   |---|---:|---|
   | Plants A | +3.4 | .009 |
   | Plants B | +4.0 | .04 |
   | Bathing | +3.8 | .03 |
   | Stars | -0.3 | .69 |

   In the stars the text runs on over the page turn as if there were none. A new key per page of matched strength would have shown there 94% of the time, one of half that strength 74%. That the sections really differ is only a lean: stars against all others p .07, against bathing .01, uncorrected.
8. **Units: sheet and page.** The sheet part is the largest. It fits a key per sheet, a stock of words, a mood or a stretch of work equally well.

## Reading it
Star pages look like one running job, front then back, as [across](../across/FINDINGS.md) found. Plant pages look like separate starts. A fresh start, a new plant, or a writer who cannot see the last page would all do that.

## Limits
- "Matched" means the known texts have the same likeness inside a page as the Voynich. My copying writer and my cipher are simple. Real ones may behave differently.
- Subject changes left almost no mark in our enciphered books (0.2 against 3.9). In a system closer to whole words they could leave more, so subject is not ruled out as the cause of the jump.
- Long pages come from 11 sheets only. ZL and IT2a read the same pages, so they are not two independent tests.
- The slope may partly be plain repetition of words from nearby lines. That is also what copying means here.

## Deviations from the protocol
- **I saw the Voynich likeness values, also by distance, while setting the strength of the known texts, before the full known run.** The tests were written by then and were not changed. The two mixtures (key per sheet plus drift, word stock per sheet plus copying) were added after that look.
- Likeness is a noise-free product of deviations, not a step size. A smaller likeness means a larger step.
- Sudden spots were searched in windows of 8 lines. Foldout pages count for test 2 and for "other sheet", not for side and leaf. Pages f1r and f76r are out, as in our other work, and so are scribe 5 and mixed sheets.
- Corrected p: times 4, with a further times 4 (units) in test 3 and times 2 in test 4. For the jump I had to choose one border, front to own back, for the headline.
- Counted: 33 kinds of known text, 34 runs each; about 150 Voynich p values in the main run (2 readings, 3 feature sets) and about 90 in the follow-ups. Follow-ups are uncorrected.

Files: run.py (tests, known texts), main.py (runs), report.py, run.txt; follow-ups more.py/.txt, power.py/.txt, plain.py/.txt; known.pkl, voynich.pkl.
