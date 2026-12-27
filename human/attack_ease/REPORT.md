# Attack on "Did the rules come easily?"
2026-12-26, Claude Opus 5.6. All ranges are 95% and redraw whole sheets (50 sheets for the rules). One reading (ZL). Loss = percent weaker in the bottom half than in the top half.

| Claim | Verdict |
|---|---|
| 1. Line starts, word flow and sign order hold to the bottom | **Holds** |
| 2. Line ends and avoiding the start above get weaker | **Undecided** |
| 3. Common words are not written tighter | **Weaker.** The test was nearly blind. A better fit rules out about 2%, not 1% |
| 4. Clean gap, slow drift unlikely | **Weaker.** Two groups are real, "clean" is not, and only steady drift is ruled out |
| 5. Jar pages lie to one side | **Holds as geometry, weaker as an argument** |

**1. Holds** ([a1.txt](a1.txt)). Starts -3% [-9, +2], flow 0% [-6, +7], sign order 0% [-1, +1]. I broke the real words in the bottom half and relearned the tables. A 10, 25 and 50% slip moved starts by about 11, 26 and 53 points, and flow by 10, 25 and 50. So slips of 10% or more would show. Sign order reads low: scrambling every word gives only 52%, and scrambling a quarter gives 16%, which the script would still call EASY. The real range is so narrow that this does not matter: about 2% scrambled words at most. Words with a rare join: 6.4% top, 6.3% bottom, difference -0.2 points [-0.9, +0.6]. Page weights are sound. Taking chance inside each half gives starts -8% [-16, -2] and flow -2% [-9, +6]: no loss. Dropping lines broken by drawings changes nothing. The tables are pooled across subjects; this was not tested separately.

**2. Undecided.** Halves: ends +8% [-3, +17], avoidance +14% [-14, +37]. Last quarter against first: ends +20% [+6, +30], avoidance +26% [-3, +49]. Shuffling line places within pages gives as large a change in 24% and 32% of tries for halves, and in 4.6% and 18% for quarters. Paragraph-last lines are indeed counted, have weaker ends (0.55 against 1.02), and are more common at the bottom (23% against 17.5%). But they explain little: without them ends lose 7% [-5, +17] in halves and 18% [+5, +30] in quarters. One of ten main comparisons near 5% is not a finding.

**3. The published test could hardly see the effect** ([a3.txt](a3.txt)). It fits signs and joins first and then compares the leftovers, so the fit swallows most of the effect. When I narrowed common words by 2%, it moved by only 0.3. Data made with no effect gives 0.47, the same as the published 0.49. One joint fit recovers planted effects in full (2% reads as 2.2%) and gives common words **0.2% tighter [-0.9, +1.3]**. Other choices give up to 0.9% [-0.1, +2.1]. With signs only, no joins, it is 1.6% [+1.0, +2.4]. So the box grid (3 pixels, words 46 wide) is not the problem. Tightening of 2% is mostly ruled out, 1% is not, and practice could sit in common joins. (A strong ridge in the joint fit makes a false 2% effect. I hit this and dropped it.)

**4. Two groups yes, clean gap no** ([a4.txt](a4.txt), [a5.txt](a5.txt)).
- *Not circular.* Without labels, the main direction still splits plant pages 68 and 21, and all but three (f51r, f54v, f87v) agree with the labels. Removing all words with "ed" still leaves two groups, less far apart. Single signs alone do not recover the labels.
- *Wording error.* The middle half (.25 to .75) holds **six** plant pages, not three: also f45r .33, f90v1 .34, f46r .73. Six of 89 = 7% [1, 14]; 8 with true sheets held out; 9 without labels.
- *Label 1 is not flat.* Its pages spread .16, against .09 for made flat pages. Sheets differ far more than chance (0 of 5,000 shuffles). Two sheets sit partway as wholes: f87/f90 at .32 and f51/f54 at .29.
- *Drift.* Page order does not matter to this count. Steady drift would leave 27 middle pages [23, 34]: ruled out. Drift packed into 20% of the plant pages leaves 8 [6, 12], and into 10% leaves 5 [3, 7]: both fit. So does drift with no plant pages made during its middle, 9 [5, 13]. Two flat styles leave 0 to 2: that does not fit either.
- Label 2 plants are only 18 pages on 5 sheets. Over all subjects 26 of 165 pages (16% [7, 26]) are in the middle half.

**5. Off to one side, but so are other subjects.** The 14 jar pages come from 3 sheets. Against a fair mix, also from few sheets, their leftover is .37 against .25, difference +.11 [+.03, +.23]. That holds. But bathing pages (.42) and star pages (.35) are just as far off the plant line, and nobody calls them a third style in time. A change of subject alone could do this. The jar pages could still be in between in time. Words in *-edy* are 0.3% [0, 0.7], where an even mix would give about 5%, so they are not a word-by-word mix.

**Bugs in human/ease:** pages were redrawn, not sheets (small effect here, larger for pen widths); the two-step pen fit; "none in the middle half except three"; the true-mix control for the jars used many more sheets than the jars have; lines under 3 words are dropped (73 of 3,834), so "line above" is sometimes two lines up.
