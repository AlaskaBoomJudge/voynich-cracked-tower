# Ordinary explanations for the sheet and face clues
2026-12-26, Claude Opus 5.6. Ranges are 95%, redrawing whole sheets. I compare left leaves with right leaves of the same quire and label, one vote per sheet. Code: feats.py, core.py, a.py to d.py; outputs beside them.

**Verdict.** Claim A holds: I could not break it. Claim B is a weak lead, seen mainly in label 1. The skin itself is not ruled out for either.

## Claim A: the two leaves of a sheet share a pen angle

Same sheet 3.2 degrees apart, other sheets 7.0: gap **+3.7 [2.4, 5.1]**, p 0.0002, 34 sheets. Each label alone: +2.7, +5.3, +5.5, with p 0.010, 0.013, 0.006 (not "below 0.001 in each label").

| Ordinary cause | What is left of the gap |
|---|---|
| Photo and parchment, 11 facts taken out (brightness, color, sharpness, tilt, size, shade, roughness, grain) | +2.8 [1.4, 4.2] |
| Amount and size of writing taken out | +2.7 [1.2, 4.3] |
| Every page reweighted to one letter mix | +4.4 [3.0, 5.7] |
| Same 4,000 stroke points from every page | +3.6 [2.4, 5.0] |
| Same subject only | +3.3 [2.2, 4.5] |
| Other leaves at the same distance in the quire | +4.1 [2.5, 5.6] |
| All 31 facts at once | +1.5 [0.5, 2.6], p 0.003 |
| Second ruler (sheet_survey/nib, same Yale photos) | +2.3 [0.8, 3.9], p 0.006 |

- **Text.** Pages rebuilt from the same words, using strokes from other sheets, spread by only 0.7 degrees (real pages 6.5) and do not follow the real angle (0.04). Words cannot make this clue.
- **Photos.** Color, sharpness and brightness do agree inside sheets. They explain at most part of it. Leaves next to each other in the book and the photo series, but on different sheets, differ by 8.1 degrees.
- **All 31 at once** is a harsh test. Facts from the wrong pages also shrink the gap, to about 2.6 [1.6, 3.4]. The real ones shrink it a little more, so part of the clue may be shared with writing size and photo. Writing size is itself a hand signal.
- **Quire position.** Swap the right leaves of two neighboring sheets: the true pairs fit better in 19 of 21 cases, by 5.1 degrees.
- **A caution.** The clue is clear in leaf averages. Front with front alone is weak: 6.9 against 8.3, p 0.07.

## Claim B: the same face agrees best

Same face 5.3, two sides of a leaf 6.2, neither 6.5; p 0.013. Leaf minus face **+1.0 [-0.2, 2.1]**, neither minus face +1.2 [0.2, 2.3].
- It survives the letter mix (p 0.006), photo facts (0.017) and all 31 (0.005). Second ruler: p 0.024, but on the same photos.
- It leans on a few sheets. Without the three largest (17+24, 51+54, 41+48): p 0.08. That cut favors "no effect".
- Label 1: p 0.009. Label 2 leans the other way (p 0.80). Label 3 has only 4 complete sheets. The gap between label 2 and the rest is itself unsure (p 0.07).
- A typical face gap of 4 degrees would be found about half the time, so label 2's miss says little.

**Skin side or time? The data cannot tell.** Color, sharpness and roughness of the parchment also agree by face, so faces do differ as objects or as photographs. For skin:
- The face difference changes sign between neighboring sheets in 18 of 26 cases (shuffled 14.6, p 0.05), as it would if like sides of the skin faced each other. Its size gives no support (p 0.57).
- Facing pages of different sheets lean alike: +0.23, p 0.08.

Against skin: the angle's face difference does not follow the face difference in color (-0.16, p 0.34), roughness or grain. But I have no proof that any photo fact shows hair or flesh side. No constant sign: inner face steeper by 1.9 [-0.4, 4.1]. Thickness and curl could not be measured.

## Other signals

Same sheet as a share of other sheets (1.00 = no clue); p for the face test.

| Signal | By sheet | Face p |
|---|---:|---:|
| Pen angle | 0.46 [0.32, 0.62] | 0.013 |
| Ink darkness | 0.52 [0.36, 0.72] | 0.045 |
| Width of the same words | 0.55 [0.38, 0.73] | 0.045 |
| Thick against thin | 0.68 [0.51, 0.87] | 0.009 |
| Height of marks | 0.63 [0.48, 0.82] | 0.09 |
| Slant of upright strokes | 0.70 [0.52, 0.95] | 0.80 |
| Height of the same words | 0.74 [0.53, 1.01] | 0.36 |
| Stroke width | 0.81 [0.60, 1.03] | 0.27 |
| Spelling, sign pairs | 0.83 [0.79, 0.86] | 0.08 |
| Whole words | 0.96 [0.94, 0.98] | 0.29 |

- **By sheet:** most signals agree, spelling in every label.
- **By face:** mixed. For spelling, a face is no closer than the two sides of a leaf (0.408 against 0.407). Slant shows nothing. When the angle changes between faces, the other signals do not change with it in a steady direction.
- Angle and spelling do not travel together across different sheets (-0.01). They share the sheet, not a common drift.

## What may be said

The sheet was a unit for the hand as well as the spelling. That fits sheets written loose, each in its own stretch of work. It does not prove one sitting, one sheet at a time, or an order. A property of each skin that shifts the thinnest stroke is not excluded; no photo fact I measured does it. "Face by face" is a lead only. Next: hair and flesh sides read by someone who does not know these numbers.

**Small faults found.** The published p for each label is too strong (above). In my first run, boxes of zero width broke the word-size measure; fixed and rerun. Many tests were run here, so single p values near 0.05 mean little.
