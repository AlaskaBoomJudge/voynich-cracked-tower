# Check of "the pen angle does not slide along the lineup"

2026-12-26, Opus 5.6. Own code (`check.py`, output `check.txt`); `lineup.py` was not imported.

**Verdict.** The numbers are right. "No support for a steady slide" is justified. "No slide" is not: six sheets that
differ this much for other reasons cannot rule out even a fairly large one.

**Numbers.** Ruler 1: r -0.415, p 0.422. Ruler 2: r -0.282, p 0.594. Both match. By the rules written beforehand
(p above .20) the result is "does not support".

**Nothing found that changes it**
- Plain averages give the same as circular ones (all angles sit well inside one half turn).
- All pages counted equally: r -0.42, p 0.42. Other versions of the ruler 1 angle: p 0.37 to 0.59.
- Any one page left out: r -0.46 to -0.36, p 0.34 to 0.50.
- f115r is missing from ruler 1 because the page list keeps only pages with one named hand, and the transcription marks
  f115r as mixed. It is not a measuring failure. Its cached strokes give 46.0 degrees, contrast 2.02; with it r -0.43, p 0.39.
  Ruler 2 does include f115r, so the two rulers use 22 and 23 pages. Without it ruler 2 gives r -0.26, p 0.62.
- f116v has no words in the main file, so leaf 116 rests on one page. Leaf 103 alone or 116 alone: p 0.41 and 0.44.

**Weak spots**
- One sheet sets the sign. Without 103/116 r is +0.23 (ruler 2 +0.30). Without 105/114 it is -0.75, p 0.15 (ruler 2
  -0.73, p 0.18). No sheet left out gives p at or below .05.
- f112 front and back are 19.6 degrees apart (29.6 and 49.1), but their average sits next to f107. The 1.27 degree leaf
  noise is therefore flattering; one-page noise is about 5.0 with f112.
- The second ruler reads the same photos, so it is not an independent second sample.

**The power table is too hopeful for the real case.** It stops at 3 degrees of sheet wobble. The star sheets have about 5.8
(ruler 2: 4.7), and 5.9 is still left after fitting a line. Label 1 plant sheets have 5.7, bathing 8.0, label 2 plants
only 1.8. Chance that the main test passes, by true end-to-end slide:

| slide | wobble 3 | wobble 5 | wobble 6 |
|---|---|---|---|
| 6 | .22 | .12 | .10 |
| 10 | .53 | .23 | .19 |
| 15 | .83 | .48 | .34 |
| 20 | .97 | .69 | .54 |
| 25 | .99 | .85 | .71 |
| 30 | 1.00 | .95 | .86 |

With a 10 degree slide and wobble 5 to 6, p would still land above .20 in 40 to 51% of cases.

**What can be ruled out**
- A slide that is the main thing moving the angle. Neighbors go up 5, up 5, down 9, up 3, down 12, far more than leaf noise.
- A straight-line trend on top of the wobble only if large: a rise of more than about 12 to 14 degrees from 105/114 to 103/116,
  or a fall of more than about 20 to 26 (95% ranges, both rulers, two methods). Best fit is a fall of 6.5 (ruler 2: 3.7).
- The lineup itself is not tested by this. An angle that wanders would fit any order.
