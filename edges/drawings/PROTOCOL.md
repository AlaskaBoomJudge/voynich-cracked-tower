# Drawing gaps: rules fixed before scoring

Written 2026-12-24, before any tie score over a drawing was computed here. Only counts of pairs had been looked at
(ZL: 517 drawing pairs for scribe 1, 160 + 23 for scribes 2 and 3).

**Already known from the project, so this is not a blind test.** The raw tie falls from 5.6 to 0.9 over drawings
(tie.py); half-line swapping falls to 50.7% (interruptions); words after a drawing nearly always wear a front sign
(y-, o-, d-, s-), and -y is added after r, l, s before one. Rejoining after "stripping" was tried in rejoin.py and gave 50.0-50.2%.
New here: place in line held fixed, rival accounts planted in the real layout, a calibrated scale from 0 to 1, by scribe.

## Main score (one)
**Carry share, front sign taken off, scribe 1, ZL.** For each neighbouring pair: how well the last sign of the left word
fits the first sign of the right word, by a table learnt from ordinary spaces on OTHER sheets, minus the mean fit of that left word
with the other right words of the same kind on the same page. Carry share = mean over drawings / mean over ordinary
spaces on the same pages, reweighted to the drawings' place in line (words from the left 0-4+, words from the right 0-4+, paragraph top line or not).
1 = the tie goes straight on, 0 = it is gone.
"Taken off" means one layer, the same everywhere: qo-, o-, y-; d- before a/ch/sh; s- before ch/sh; and a last y after r/l/s.
Second reading of the same score: nothing taken off (raw).

## Rival accounts, planted in the real lines with drawings at the real places
- straight on, real words: real unbroken lines of the same scribe with pretend drawings at the same places in line (fixed text or device, at the Voynich's own strength)
- same, but pretend stops chosen so the next word looks like a real after-drawing word (fixed text, handy stopping place)
- chained table that carries on (next word drawn by the last sign; page likeness, line starts, line ends, top lines, no repeated line start)
- chained table that carries on, then front signs and end -y repainted at drawings as in the real pages
- pen habit: same table, but it forgets the last sign at a drawing; painted in the same way
- half: forgets at half of the drawings
- verse, prose, cipher poured straight on (raw score only, to see whether their own weaker ties can be seen at all)

## Pass marks for practice (200 runs each, scribe 1; 23 judged separately)
With the cut at 0.5: every "carries on" account above 0.5 in at least 95% of runs, and the pen habit below 0.5 in at least 95%.
Otherwise blind. One written amendment allowed. Real texts: judged one by one, a text whose own tie cannot be seen counts as "cannot tell".

## What each outcome would mean
- share below 0.5 and whole-sheet 95% range below 0.75: the tie fades at drawings even after front signs are taken off. Against a device or text that simply carries on. Fits a pen/eye habit. Does NOT exclude a device or verse that restarts at every gap, nor one whose first word there is wholly replaced.
- share above 0.5, range above 0.25, and raw share lower: old tie returns. For a device or fixed text with dressed-up edges, against a pure pen habit.
- both high: no break at all.  Anything else: undecided.
IT is a second reading of the same pages, not a second confirmation.

## Side questions (described, not used for the verdict)
1. Tie at line ends, same score. 2. Do words before/after drawings look like line-end/line-start words, like mid-line words at the same place,
a mixture, or a third kind: best mixture weight, and misfit left over against misfit from chance; first checked on planted mixtures.
3. By gap width in the matched boxes: under 1, 1 and over median word widths; ordinary spaces by width beside it.

---
# Amendment (the one allowed), written after practice, before any Voynich drawing score
**First practice failed** (practice_first_1.txt, practice_first_23.txt): a fixed text whose stops merely fall at handy places scored below 0.5 in most runs
(share 0.46 for scribe 1), so a low score could not have been read as "the tie fades". Reason: choosing which words stand at a drawing changes how much tie there can be.
**Change 1.** The ordinary spaces used for comparison are now weighted so that place in line, the look of the left word's end (last sign, with/without added y after r/l/s)
and the look of the right word's start (front sign + next sign) have the same shares as at the drawings. Only the pairing of left with right can then differ. (base2.py)
**Change 2.** Main score = the LARGER of the two carry shares (raw, front sign taken off). Raw catches a text that goes straight on, "taken off" catches one with repainted fronts.
Both tested on a few trial runs of the plants only. Same cut 0.5, same 95% demands, same outcome table, with the range from whole sheets.
Three further readings: below 0.5 needs its upper range below 0.75 to count as "fades"; above 0.5 needs its lower range above 0.25 to count as "carries on"; else undecided.
"Half forgets" is only for reading in-between values; it has no pass mark. If this practice fails the test is blind and stops.

# Practice outcome, written before the Voynich run
Scribe 1: passes, by the thinnest margin (pen habit above 0.5 in 10 of 200 runs, limit 10). Scribes 2+3: **fails** (pen habit above 0.5 in 10% of runs), so the main score is
blind there and gives no verdict. Their numbers are printed as description only. For them the raw share alone does separate "goes straight on" (99-100% above 0.5) from the pen habit (0%),
so only that narrower question can be discussed, and as an afterthought, not a planned test. Scribe 3 alone has 23 drawings: no conclusion possible.
The mixture tool for "line-edge words" finds planted shares 0, .5, 1 roughly right; misfit up to 3.5 times chance happened with nothing planted for words before a drawing (1.7 for words after), so only larger misfit counts.
