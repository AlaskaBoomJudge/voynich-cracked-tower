# Do the drawings go sheet by sheet?

> **CHECKED ([attack/REPORT.md](attack/REPORT.md)).**
> - **Stands:** blind helpers score the two leaves of a sheet as more alike (p .0001; 15.5 of 21 best picks right, chance 7). No leak of the key or page numbers found. No single sheet or booklet carries it.
> - **Limit:** about half goes away when line thickness and ink are taken out. With skin, paint and plant size out too it is p .013, just over the pass mark.
> - **Not shown:** that the plants were chosen or designed by sheet. Shape questions: cannot tell; they do not even match a leaf's front with its own back. Paint: not a pass.

![what the helpers saw](what_they_saw.png)
2026-12-27, Opus 5.6. Rules: [FROZEN.md](FROZEN.md). All numbers: [score.txt](score.txt), later checks: [score_check.txt](score_check.txt).

**Fresh helpers who saw only coded gray outlines rated the two halves of a sheet as more alike than other leaves of the same booklet (p .0001). The best-rated partner was the true one for 15.5 of 21 leaves; chance is 7. But the fixed plant-shape questions show no clear match, and part of what the helpers saw is shared ink and line thickness. So the two leaves of a sheet look alike as pictures. That their plants were chosen or designed together is not shown.**

21 sheets, 42 leaves, 84 style A plant pages. Pass mark p <= .0125. All 497,664 ways of dealing the leaves were counted.

| Test | True minus other pairs | p | Verdict | Planted effect found 80% of the time from |
|---|---:|---:|---|---|
| 1 Paint | 0.179 | .0023 | **Not a pass**: under the line, but not clearly better than bare skin (p .22) | partner correlation .33 |
| 2 Outline | 0.411 | .0071 | Pass, but it is ink darkness and is gone once the writing's ink is taken out (p .37) | partner correlation .61 |
| 3 Shapes, 10 kept questions | 0.067 | .094 | **Cannot tell** | partner correlation .33, or the partner copying between 20% and 30% of the answers |
| 4 Partner, gray | 0.401 of the 0-1 rank scale | .0001 | **Pass** | about 2.5 points of 10 added; seen: about 2 |
| Beside it: color | 0.444 | below .0001 | not a test | about 2.5 points; seen: 2.1 and 2.6 |

## What fails first
- **Test 4 is not only about the drawing.** Plain traits of the gray pictures, measured by computer, also match by sheet (p .002), mostly line thickness and darkness. With those taken out p is .0004. With skin, paint, outline and writing taken out it is .0028. With everything out it is .011. These removals are rough (straight-line, noisy measures) and were chosen after the result, so a leftover from ink, paint or image processing is possible.
- **The four helpers are not four independent witnesses.** The two gray helpers agree strongly (.82), but they are the same kind of AI looking at the same pictures. That shows a repeatable impression, not a correct reason for it.
- **Not fully blind.** All four matching helpers recognized the Voynich style; none reported recognizing a page or using page order. The key lay in a neighboring folder. I saw nothing that suggests it was opened, but I did not check their logs. Code numbers do not give partners away (p .81 gray, .996 color).
- **The person cutting the pictures knew the partners** and repaired pages with partners near each other. No untouched deck was scored for test 4.
- **Paint** weakens to p .054 without the outermost sheets.

## What holds in test 4
Each gray helper alone passes (both .0001). It holds with leaf distance held (.0001), without the outermost sheets (.0026), without the innermost (.0081), without any one booklet (.002 at worst) and without the sheet of the blank page f1r (.0001). All seven booklets lean the right way. Weakest true pairs in gray: D1, A4, G4. Strongest: B1, E3, F2.

## Shapes
Kept: R1 R2 S2 S3 L1 L2 H2 H3 D1 D2. Dropped: R3 and L4 (too few, poor agreement on yes), S1 and H1 (almost always yes), L3 (3 yes). Astra alone p .17, helper alone p .19. Opposed leaf pairs (S3) lean furthest, p .021, one of ten looks and not a finding. The front and back of one leaf are themselves hardly alike in these answers (net .03), so an effect of the frozen "medium" size would be found only about 6% of the time. A strong sheet habit in these shapes would probably have shown.

## Reader files
All complete: 67 of 67 pairs from each of four helpers; 92 of 92 rows of shapes. f1r is blank and unread by both readers.
- The shapes helper recognized all 8 hidden repeats and copied the earlier row (its note says nine but lists eight). So its own consistency is **unknown**. It also loaded 8 to 13 pictures at a time and leaned on earlier answers in places; the rules said one at a time.
- Astra knows the book and the partners and saw some folio numbers. Its shape answers were not blind.
- One gray helper says it viewed 44 pictures; the deck has 42.

## Deviations and corrections
- Fixed before the key was joined to the answers, because the frozen text was open: "8 pages of each kind" must hold for each reader; test 4 ranks are taken inside each booklet. Raw scores give the same p (.0001).
- All deals counted instead of 20,000 draws, so p for tests 1 and 2 moved slightly (.0026 to .0023, .0060 to .0071).
- **Correction to measure.txt:** the medium effect was set too small, because a leaf is the mean of two pages. Corrected chance of finding it: outline 79%, not 33%; paint 19%, not 7%; shapes 6%, not 3%.
- "Middle sheets only" has 6 sheets and 8 possible deals. The smallest p possible is .125, so that check could never pass and says nothing.
- FROZEN set no planted effect for test 4; one was added. score_check.py was written after seeing test 4 pass.

## Best next check
Redraw a deck with one fixed line thickness, no hand repairs and a key kept outside the project, then use new helpers or people. If the match stays, it is in the shapes and layout. If it goes, it was pen and ink.
