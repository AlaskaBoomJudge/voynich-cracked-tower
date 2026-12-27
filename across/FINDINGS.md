# Across the sheet, or folded? (2026-12-26, Opus 5.6)

> **CHECKED ([attack/REPORT.md](attack/REPORT.md)). Read the parts below with these limits.**
> - **Front, then its own back:** holds in 10 of 11 star leaves. p about .002 counting leaves, .031 counting sheets, not the .0002 below.
> - **Folded against across:** folded beats both across orders in 5 of 5 sheets (p .06). A lean, not a proof.
> - **Which leaf came first, and which sheet came first: cannot tell.**
> - It does speak against today's leaf order as the writing order in the star section.
> - **Ink, a second look ([ink_flip.txt](ink_flip.txt), [attack](attack_ink/REPORT.md)): weak.** Darkness runs on from the foot of a front to the head of its back (+.77, p .02 by leaf, .16 by sheet), but foot matches foot as well (+.80), so it gives no direction. It rests mostly on one dark spell, from f104v line 15 to f115r line 19. Nothing outside the star pages.
**For the star section: use the folded order (F). Front, back, then the other leaf front, back. Which end starts is not settled; 105/114 first is only a weak lean.** Not yet attacked by a second worker. The key test was a follow-up, not in the protocol.

## What failed or stayed open
1. **Whole book, same face against same leaf (the main test of part 1): nothing.** 39 sheets, p .76 (ZL) and .45 (IT2a). Real books dealt the same way pass only 35 to 51% of the time, so for a smooth drift this is "cannot tell". A tie worth 6% of the words between same-face pages would have shown (11 of 12 plants).
2. **Lines running over the fold: no sign of it, but the main test is blind.** The end-to-start sign link is absent across the fold, and also absent between normal lines on one page. So it cannot judge. Shared words do speak against it: same row across the fold .93, shifted rows .94, next line on the same page 1.33 (stars, ZL).
3. **Run-over paragraphs: none.** All 206 text pages start with a paragraph mark. I read the listed page ends and starts. Four star pages end in a nearly full line (104r, 108r, 112r, 113v), but the next page always opens with a tall sign, like a new paragraph. No evidence for any order. The marks are the transcribers' judgment.
4. **Where it starts: cannot tell.**
   - Page arrow (part 5): passes the written mark, p .020 and .023, pointing 105 to 103. I do not count it. The shift is about .6 of a sheet step, and drift can make at most .125. So it is mostly some other top-to-bottom habit of the star pages. Power on the planted drift is 3 to 6%. Of all sheet orders, 7 to 10% give as large a shift.
   - Joins between sheets (follow-up): bottom-to-top likeness says 105 first (p .058 ZL, .006 IT2a), repeated words lean the other way, together p .86 and .41.
   - Other sections disagree: scribe 2 plants are nearer the 105 end (p .025, .047), bathing pages nearer the 103 end (p .039, .047). In books this clue is right 74% of the time.

## What held
5. **Star pages, folded order.** With Astra's sheet order, F scores best of F, O and I: 1.24, .98, .77 (ZL) and 1.27, .98, .86 (IT2a). Shuffling page names inside the sheets never reached it in 3,000 tries. F stays first when any one sheet is left out. In real books this score picks the right one of the three 97% of the time.
6. **Leaves were written front, then back (follow-up).** The bottom of a front is more like the top of its own back than the bottom of the back is like the top of the front. True for 10 of 11 star leaves in both readings (p .0002 against swapped backs, which takes out right-page and left-page habits). It holds with other cuts of the page (p .004 or less).
7. **The deciding joins** (5 star sheets, against the same join between different sheets):

| join | ZL | IT2a | needed by |
|---|---|---|---|
| back leaf, front to back | +.28, p .009 | +.29, p .006 | F, I |
| front leaf, front to back | +.34, p .009 | +.34, p .006 | F, O |
| outer face, left to right | +.08, p .27 | +.08, p .34 | O, I |
| inner face, left to right | +.25, p .009 | +.26, p .006 | all three |

8. **Whole book:** the F joins also lead (p .001 or less) and the arrow points forward (p .005 or less; .013 and .003 with page-side habits out). The stars carry most of this. Plants and bathing alone show no clear arrow: cannot tell there.

## Limits
- On the planted slow drift the method picks F, O or I no better than chance (about 34%). What it found is therefore a local carry-over from page to page, not the slow drift.
- Astra's sheet order came from the same spelling, so its good score among the 720 orders confirms nothing. The choice between F, O and I does not rest on it: point 7 stays inside single sheets.
- ZL and IT2a read the same pages, and people transcribe front then back. A transcriber's drift could feed point 6. It would not explain the inner-face join, where the pages are far apart in the book.
- Astra found no smooth carry-over from the last three entries to the next page. I used the last third against the first third, and compared inside sheets. The two results need to be reconciled.

## Changes from the protocol
- f116v has no running text, so sheet 103/116 has three pages. It is out of part 1. f115r counted as label 3.
- Foldouts and mixed sheets left out. Part 5 compares with label B pages of 120 words or more.
- Likeness of whole pages is the same forward and backward, so direction rests on bottom-to-top likeness and repeated words.
- Added after seeing run.txt: check.py and ends.py. In all about 250 numbers per reading were looked at, about half of them follow-ups. Point 6 survives that count, most p values near .01 to .05 do not.

## Recommendation
**Reading copy: F, sheet by sheet: 105r 105v 114r 114v, 104r 104v 115r 115v, 106r 106v 113r 113v, 107r 107v 112r 112v, 108r 108v 111r 111v, 103r 103v 116r.** Mark the starting end as a guess. If the sheets are run from 103 to 105, keep the pages inside each sheet in the same F order.

Files: run.py, run.txt, check.py, check.txt, ends.py, ends.txt.
