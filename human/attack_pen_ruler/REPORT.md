# Attack on the pen-angle ruler
2026-12-26, Claude Opus 5.6. Ranges are 95%, redrawing whole sheets. The published step: [../pen/FINDINGS.md](../pen/FINDINGS.md).

**Main fault: drawings are not left out.** The size filter keeps leaf hairs, root hatching, outlines, page edges and folio numbers. On label 1 plant pages 32% of the measured points (up to 94%) are not in words; bathing 18%, stars 10%. I kept only marks inside known word boxes and measured again ([main.txt](main.txt), [picture](overlay.png): blue = words, red = everything else that was measured). Edge words that the boxes miss are lost.

| | Published | Words only |
|---|---:|---:|
| Label 1 plants | 47.8 | 43.8 [41.4, 46.6] |
| Label 2 plants | 43.1 | 39.6 [37.7, 42.3] |
| Label 2 bathing | 35.9 | 35.0 [29.9, 40.8] |
| Label 3 stars | 40.4 | 40.1 [36.0, 43.6] |
| Label 1 minus 2, plants | +4.8 [1.9, 8.0] | +4.2 [0.7, 7.5] |
| Label 2 plants minus bathing | +7.1 [0.8, 13.4] | +4.6 [-2.1, 10.6] |
| Bottom steeper than top | +3.8 [2.1, 5.6] | +0.6 [-0.1, 1.3] |

1. **Letter mix: not the cause.** On the same page, words with i-strokes read 3.1 degrees steeper than words without; words with "edy" 1.8 flatter. That is the largest gap for any one sign. But real label mixes differ far less: giving every page one mix moves a group by at most 0.8, and label 1 minus 2 stays +3.4 to +3.9 ([mix.txt](mix.txt)). Made-up pages with a label-2-like mix move -0.4 [2.4 and 3.2 px nibs: -0.7 to -0.2]; slant up to 15 degrees moves about 1 to 3 ([made2.txt](made2.txt)).
2. **Pressure can fool it.** Made-up downstrokes 15% heavier move the answer -8.5 degrees, 30% heavier -16.6. So the ruler gives the direction of the thinnest stroke, not proof of how the pen was held. Not tested on the real pages.
3. **Label 1 against 2 is not established.** Label 2 has 4 or 5 sheets, too few for the redrawn range to be trusted. Shuffling labels over sheets gives a gap this large 14% of the time as published, 16% on words only ([more.txt](more.txt)). All label 2 sheet averages lie inside the label 1 spread.
4. **The steeper hold is drawings.** The bottom half has more non-word marks. With words only, at the same cut and tilt, the step is +0.6. Pages without extra drawings below show no steepening (published ruler: -1.5). With each half's own line tilt taken off, +0.9 [0.2, 1.5]. Line tilt differs only 0.3 between halves, so curvature is not the reason.
5. **f54r** ([close-up](f54r_close.png)). About half its points are leaf hairs and root hatching (angle -64); together with the words they gave -86. Words alone give 77. The writing really does have thin uprights and thick level strokes, so it stays the oddest label 1 page, but it no longer leans left. Its back reads 53.
6. **Thick against thin is not comparable as published.** It follows the share of drawings (rank correlation -0.66). Words only: plants 1.64, stars 1.88, gap +0.24 [0.1, 0.5] instead of +0.38. Blur of 1.2 px takes 1.80 to 1.42; writing at 65% size, to 1.59. After allowing for size, sharpness and darkness the gap is +0.21 [-0.0, 0.5]: undecided ([photo.txt](photo.txt)). A wider nib alone would also do it.

**What holds.** The ruler works on words: photo damage usually moves the angle 1 to 2 degrees, reweighting under 1. Every page over the size limit and with a clear pattern on its words has thin strokes rising to the right. Paint and show-through under the words were not tested separately; f54r has show-through behind its lower text.
