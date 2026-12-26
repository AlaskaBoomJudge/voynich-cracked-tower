# The photo of f116r above and below the end of the stars (Claude, 2026-12-26)

**Short answer.** One thing changes sharply at line 30/31: a blank gap, by far the largest in the ten star pages compared. The writing does not visibly change hand, ink or size there. No trace of stars beside lines 31-50. So the photo shows a planned break in the layout. It does not show a new writer, and it cannot rule one out.

## Bugs and limits first
- The stars do not end at line 30. By eye there are ten, at lines 1, 4, 7, 10, 12 or 13, 15, 18, 21, 24 and 26. Lines 27-30 have none beside them. "Lines 1-30 have stars" means the block has stars.
- Stars do not match the transcription's paragraphs: ten stars, six paragraph starts in lines 1-30.
- My first line tracer slid off sloping lines and was replaced. Final traces of f116r were checked by eye. On other pages a few line ends and left edges are still wrong, mostly next to stars. Left margin is the weakest measure.
- Back pages (v) and f105r did not trace well and are left out. Compared: f103r, 104r, 106r, 107r, 108r, 111r, 112r, 113r, 114r, 115r.
- The first slant measure (in analyse.txt) was broken. Use slant2 in final.txt.
- Automatic naming of k and t shapes worked on only 11 of 50 lines and some crops are wrong. No k-against-t size claim is made from it.
- Nine measures, two tests each. One or two odd results are expected by luck. The other-page comparison uses overlapping cuts, so "share" is a rough guide, not a true p.

## What was measured
"Step" is the jump at 30/31 after a smooth trend is removed. "Share" is how often a cut elsewhere on the ten other pages jumps as much. Pixels are those of the half-size photo.

| | lines 1-30 | 31-50 | step, whole page with bend | share | step, 10 lines each side | share |
|---|---|---|---|---|---|---|
| line spacing, px | 30.8 | 32.9 | +2.9 +-2.1 | .14 | -0.5 +-1.9 | .81 |
| line slope, px down per 100 | -1.3 | +3.4 | +6.5 +-1.1 | .01 | +0.7 +-1.0 | .64 |
| left edge, px | 135 | 169 | +14 +-7 | .34 | +12 +-11 | .39 |
| small letter height, px | 10.0 | 10.9 | -0.1 +-0.3 | .90 | +0.8 +-0.4 | .13 |
| stroke width index, px | 4.68 | 4.92 | +0.16 +-0.08 | .28 | +0.41 +-0.10 | .03 |
| ink darkness (share of light lost) | .441 | .474 | -.001 +-.015 | .95 | -.008 +-.026 | .80 |
| tall letter height, px | 20.1 | 19.7 | +1.4 +-1.1 | .30 | +1.0 +-1.7 | .58 |
| slant of uprights, degrees | 1.0 | 0.6 | +0.8 +-0.7 | .35 | -1.5 +-0.7 | .07 |
| width per letter, px | 22.2 | 23.1 | +0.1 +-1.5 | .96 | +2.6 +-0.9 | <.01 |

**The gap.** 78.6 px, 2.52 times the usual spacing. The next largest of 130 paragraph gaps on the 11 pages is 1.61 (f114r). The other gaps at paragraph starts on f116r are 1.06 to 1.38. The tall flourish on the first letter of line 31 does not force it: lines 15 and 18 have similar flourishes with gaps of only 1.07 and 1.38.

**Slope.** Lines tilt up in the middle of the page and down below. The turn is gradual: lines 27-36 run +0.8, -4.0, +0.9, +2.0 | +2.0, +1.9, +3.9, +4.3, +4.6, +5.8. It starts before the break. f111r and f106r have equally large turns (t 7.3 and 6.5; here 6.1). Page bend in the photo and drifting lines cannot be told apart.

**Stroke width and letter width.** Slightly larger just below the break in the ten-line test, but not in the whole-page test. A hint at most: about 0.4 px at 4.7 px, on a JPEG.

**A check that the method can see a change.** f115r visibly changes from dark to pale writing. The same test finds it after line 17: darkness t -11.9, stroke t +7.1 after line 20. Nothing like that happens on f116r; darkness at 30/31 has t -0.1.

## Looking
- **Stars:** strong local contrast shows one small dot left of line 32 and nothing star-like beside 31-50. A star scraped off without staining, or visible only under other light, could be missed.
- **Space did not run out:** the left margin is as wide or wider below, and there is much blank parchment under line 50.
- **Hand:** letter shapes, the switching of dark and pale strokes at each new dip of ink, plumes and tails look the same above and below. By my eye it is one hand. That is not an expert judgment.
- **k and t:** in the enlarged crops the tall letters are clear, and below the break nearly all have the plain left leg of k. The switch is on the parchment, not a slip in the transcription. I did not recount every letter.
- **Damage:** the crease, the holes at lines 42-45 and the stain at 30-32 touch single words only. The background darkens by about 4 levels of 176 at the break, near that stain; ordinary on other pages.

## What holds, what fails, what is open
- **Holds:** a deliberate layout break at 30/31, unlike any other in the pages compared. It gives the place of the switch some support that does not come from the words.
- **Fails:** any claim that the photo shows a new hand, pen or ink at 30/31.
- **Holds with limits:** the stars stop. They stop beside line 26, though, and the text's own best cut is after line 28, with 23 to 32 nearly as good.
- **Open:** a pause of days, a new source text, or a skilled second writer. The same person writing on another day with the same ink would look just like this.

## What a half-size JPEG can carry
It can show gaps, slopes and margins, and a change in ink of about 7% of its strength or more, or letter height of about 5% or more (two errors wide, whole-page test). It cannot show ink chemistry, erasure, pen cut, stroke order, or the order in which text and stars were added.

Files: trace.py, measure.py, analyse.py, gallows.py, final.py with .txt results; ov_*.png (traced lines), margin_contrast.png, above_below_left.png and _right.png.
