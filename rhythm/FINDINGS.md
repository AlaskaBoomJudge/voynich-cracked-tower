# Does a stroke carry over to the next word?

[Compare the photographs](inspect.html) · [Methods](METHODS.md) · [Original plan](DESIGN.md) · [Results by hand](results.csv) · [Earlier eight contacts](../tails/FINDINGS.md)

**I found a short-range resemblance in the direction of the final y.** Neighboring words tend to agree in how far the stroke sweeps to the left early in its descent. Even the difference between the early and late parts of that sweep can vary from one letter to the next. The photographs give us spatial evidence. We cannot measure pen speed or tell how long the writer paused.

[On f111r, line 23](inspect.html#examples-0), three consecutive spellings end in hy, ey and dy. The tails move 1.37, 1.03 and 1.28 reference pixels left over a drop of six. [On f84r, line 26](inspect.html#examples-3), the same measurement varies from 0.65 to 5.98 in three words. These are deliberately selected illustrations. The average effect is modest.

## What survives a change of spelling?

I used 4,406 measurable tails on 157 faces, leaving out the two pages that suggested the effect, f103r and f116r. Each comparison involves different spellings. I measured the absolute difference in early leftward travel between two tails. The reference is all pairs with different spellings from the same face, weighting each face in proportion to its number of test pairs. A positive percentage means a smaller average difference. The intervals come from resampling whole sheets.

| Relationship | Pairs | Difference in px | Page reference | Reduction | Approx. 95% interval |
|---|---:|---:|---:|---:|---:|
| Adjacent words | 1,016 | 1.21 | 1.33 | **9.0%** | 4.1 to 13.2% |
| One intervening word | 842 | 1.23 | 1.33 | **8.1%** | 4.1 to 11.1% |
| Two intervening words | 681 | 1.36 | 1.33 | −2.3% | −8.8 to 4.4% |
| All pairs on consecutive lines in a paragraph | 7,833 | 1.29 | 1.34 | 3.3% | 1.0 to 5.8% |
| Consecutive lines and within one word width horizontally | 1,394 | 1.26 | 1.34 | 6.1% | 1.8 to 10.5% |
| Last word to first word on the next line | 61 | 1.41 | 1.35 | −4.8% | −24.5 to 9.2% |

A 9% reduction means a difference of about **0.12 reference pixels on average**. It is a group result. An individual letter cannot reliably be assigned to a rhythm on that basis. The same tails enter many comparisons. The rows of the table overlap.

- **Change the preceding sign too.** On 540 neighboring pairs where even the sign before y differs, the reduction is 8.5% (1.0 to 15.0%). After shuffling only within the same uninterrupted line segment, that narrower subset gives a less certain 3.4% advantage. [Checks](checks.csv) · [Shuffles](shuffles.csv)
- **Interrupt the sequence.** On [f111r, line 17](inspect.html#examples-1), chey and chekeedy flank kal. They have almost identical early sweeps. Over 372 pairs separated by a word containing no y anywhere, the reduction is 9.5% (5.0 to 15.0%). This comparison is against a page-wide reference. The effect of a one-word skip generally weakens after controlling for broad changes across the page. [No intervening y](no_y.csv)
- **Hold the spellings fixed.** Keep one tail in place. Replace the other by a more distant occurrence of the very same word on that page. The original neighbors are 9.6% closer on average across 640 pairs (2.7 to 15.9%). Combining identical replacement spelling with a change of the preceding sign leaves 325 and an uncertain 3.0% (−7.3 to 11.8%). [Repeated spellings](same_word.csv)

## Writing order and position on the page

**The strongest evidence for a local effect is within a line.** Swapping measured sweeps within each uninterrupted segment leaves the same collection of tails on each line. Immediate neighbors still have 5.3% smaller differences than the shuffle average (4,000 shuffles, two-sided p ≈ 0.002). With adjustments for spelling, position, loop size and ink measures, the figure is 4.8%. 

For 761 pairs I could also hold one tail fixed and find another y at about the same physical distance on a different line of the same paragraph. The immediate neighbor on the same line was 7.5% closer on average (2.5 to 11.8%). The full-size scan subset gives 5.1% (−0.7 to 9.2%). [Matched comparisons](matched.csv)

**The line-to-line result is fragile.** I fitted a gradual change of sweep with horizontal and vertical position separately on each face. For nearly stacked tails, the original 6.1% resemblance falls to 0.4% against the page baseline and 0.3% against a shuffle that refits the trend. The corresponding immediate-neighbor figures are 4.3% and 3.9%. With the additional spelling and pen adjustments the latter becomes 6.3%. The smooth fit can absorb genuine stretches of a shared writing style too. There is no clear evidence of carryover from the end of a line to its beginning on the next. [Trend estimates](robust.csv) · [Refitted shuffles](trend.csv)

The difference between the first and second halves of a tail’s sweep measures how rapidly its direction changes. Adjacent words show only a 0.4% reduction on this measure (−4.6 to 5.4%). **What they share most clearly is the overall lean of this short section.** Local ink darkness also clusters. Lighting, preservation and writing conditions can all contribute.

## Do the scribes have distinct rhythms?

| Assigned hand | Usable y tails | Adjacent pairs | Adjacent reduction | Nearly stacked pairs | Nearly stacked reduction |
|---|---:|---:|---:|---:|---:|
| 1 | 586 | 63 | −6.1% | 78 | −11.0% |
| 2 | 2,169 | 601 | **11.7%** | 898 | 8.4% |
| 3 | 1,550 | 328 | **6.4%** | 386 | 3.3% |
| 4 | 0 | 0 | — | 0 | — |
| 5 | 101 | 24 | 9.4% | 32 | 14.7% |

Hand 2 shows the clearest local resemblance. Its advantage over Hand 3 for immediate neighbors is 5.3 percentage points, with a sheet-resampling interval of **−5.1 to +12.5**. Comparing same-line neighbors with equally distant tails on other lines gives almost identical estimates for Hands 2 and 3, 7.9% and 8.2%. The evidence does not establish separate personal rhythms. [Hand differences](hand_contrasts.csv)

Hand 1 has a wide interval for neighboring pairs (−25.6 to +14.7%). Its negative estimate cannot establish alternation. Hand 5 contributes two sheets. No final y from Hand 4 passed the screen. Hand and manuscript section are intertwined.

## Is the whole pen leaning the same way?

A separate check used the paired uprights of k and t following o or qo. In 437 neighboring pairs with different spellings, the uprights were 15.8% more similar in lean than other pairs on the face. That result fell to 6.3% (−6.9 to 15.1%) when I remeasured the 180 pairs with separately visible stems on the larger scans. For the same 180 pairs the original method gave 13.4%. The comparison mixing one k and one t gave 12.4% on 167 adjacent pairs (−0.7 to 21.6%). [Upright checks](controls.csv) · [Remeasurement](direct.csv)

The lean of a y has weak correspondence with a neighboring upright or q (page-centered alignment about 0.02 for each). The corresponding y-to-y figure is 0.13. The initial apparent hand difference in nearly stacked uprights also weakens on remeasurement. These are useful checks against a simple shared slant of every letter. They need independent replication. [Cross-letter results](slant.csv) · [Upright differences](post_contrasts.csv)

My reading is that the writer tends to repeat a familiar angle for a word or two. Page layout, the local writing surface, angle of the hand and the shape of the preceding sign remain plausible contributors. Calling this a periodic beat, a deliberate rule or a personal signature would go beyond the evidence.
