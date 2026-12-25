# Does l come last when there is no room to shift?

[Compare the photographs](inspect.html) · [Methods](METHODS.md) · [Initial plan](DESIGN.md) · [Test on other openings](TRANSFER.md) · [Earlier study of movement](../fit/FINDINGS.md)

**A descending stroke overhead predicts more `l`. Running out of horizontal room adds little reliable information.** The best clue about a shared practice is which side of a tall letter is exposed. In the two hands with the most observations, `k` is more frequent relative to `t` when the stroke is on the left, where the extra loop of `t` would usually rise.

All letters here are EVA readings of marks in Yale MS 408. We can observe different written forms and positions. We cannot see a writer first planning one form and then replacing it. Different readings might stand for different words.

## The two closest comparisons

**Photographic follow-up.** On f107v, line 6, the `otaiin` reading below is specific to ZL. IT and RF read `okaiin`, which fits the photograph. On line 18 the upper stroke appears to meet the right loop. [Compare both at full resolution](../touch/inspect.html#correction) · [Recheck with agreeing transcriptions](../touch/FINDINGS.md)

Start with [Hand 2 on f83v](inspect.html#lblocked-f83v-o_ol). The lower words read `olol` and `okol`. Above the first, the end of a `y` and the start of a `q` flank the expected position of the tall letter. Above the second, the estimated `q` is to the left and a rightward shift looks possible. The `l` has a small loop close to the body of the writing. The `k` reaches well above it. Row spacing is similar, about 32.5 and 33.5 pixels.

This looks like the proposed sequence, but there are two catches. Both words have relatively generous horizontal spans between their neighbors. Also, trying a movement of about six pixels either way misses a narrow opening. Smaller left shifts of roughly zero to three pixels fall between the two modeled exclusion zones. That is close to the resolution of the estimates.

Now compare [Hand 3 on f107v](inspect.html#lblocked-f107v-o_aiin). On lines 18 and 26, **every modeled shift** of up to about seven pixels is covered by an upper stroke, yet the lower words read `otaiin` and `okaiin`. On line 19 one direction is open and the word reads `olaiin`. The other open example, on line 6, reads `otaiin`. The line 18 photograph is particularly useful. The upper stroke comes very close to the loop of the tall letter.

Those are the **only two groups** in the original sample where the face, prefix and entire remaining spelling match, and both the letter choice and the two trial outcomes vary. The stricter continuous test leaves just the second group. Matching across faces on the same physical sheet and hand gives only four groups with 16 observations for the two trials. [Exact cases](examples.csv) · [Counts](checks.csv)

## Separating the obstacle from the space to move

The main sample covers 4,489 positions after `o` or `qo` where the next letter is a bare `l`, `k` or `t`. I projected the expected tall letter from the preceding word. An obstacle means that an upper initial `q` or final `y` is projected close to it. All distances are estimates. A projection can miss the ink or indicate a near miss even where there is ample vertical clearance.

| What the projection allows | Read as l | Share |
|---|---:|---:|
| No q or y near the expected center | 613 / 3,921 | 15.6% |
| Near the center, one trial shift open | 103 / 383 | 26.9% |
| Near the center, both trials blocked | 58 / 185 | 31.4% |

The largest change is already present **when one direction remains open**. The following estimates compare like positions on the same face with the same prefix. Intervals are approximate 95% ranges from resampling whole physical sheets. Changes are percentage points.

- **Any projected obstacle** adds 13.7 points [9.3, 18.5]. Moving the test point almost half a word to the left or right gives +0.9 and −2.3. Using upper `o` or `n` at otherwise clear positions gives −0.3. Matching the exact remainder instead gives 17 groups favoring `l`, seven reversing and one tie. The matched odds ratio is 3.73 [1.70, 9.46] from 25 informative groups. [Effects](effects.csv)
- **Both trial shifts blocked** adds 6.7 points [−2.1, 15.8] over one open shift. Changing the step from 8% of a typical word width to 4%, 6% or 10% gives −4.9, +1.3 and +7.1. The result depends on how far we imagine the writer could move. Among the 185 blocked cases, just 25 have two flanking strokes. The rest mostly measure how central one stroke is.
- **Every intermediate shift blocked** gives 52/169 (30.8%) versus 109/399 (27.3%) with an opening somewhere. The adjusted change is +5.0 points [−6.0, 16.1]. Among already exposed positions the fraction of ordinary tall-letter placements blocked, estimated from other sheets, has little predictive value. [Continuous shifts](continuous.csv) · [Range tests](slopes.csv)

### What if the neighbors are close together?

I measured the span from the end of the previous word to the start of the following word, then subtracted the expected width of the tall spelling, estimated on other sheets. A tight span leaves less than one fifth of a typical word width for **both** spaces combined. Neither edge of the tested word enters this measure. The following word could itself have been placed in response to the target.

| Space around the word | No projected obstacle | Obstacle above | Adjusted increase |
|---|---:|---:|---:|
| Tighter | 245 / 1,207 (20.3%) | 62 / 205 (30.2%) | +10.3 points |
| Wider | 244 / 2,063 (11.8%) | 76 / 287 (26.5%) | +15.6 points |

Counting only the obstructed cases would make `l` look more common when space is tight. **The same difference is already there on clear lines, and is larger there.** The extra increase attributable to tight spacing in this comparison is −5.3 points [−17.3, +6.3]. All four alternate spacing thresholds give a negative estimate. Using only the gaps leading up to the tested word gives −3.6 [−10.5, +2.4]. Neither check establishes an advantage to having room.

The specific combination of tight neighbors and two failed trial shifts looks more promising at first. In tighter spans `l` rises from 39/140 to 23/65. In wider spans it goes from 52/194 to 24/93. The adjusted difference between the two increases is +8.8 points [−7.7, +23.3]. Requiring blockage throughout the interval reduces it to **+1.3 points [−13.3, +13.3]**. No same-face, same-remainder group varies in both complete blockage and the letter within either span class. [Interactions](interactions.csv) · [Continuous comparison](continuous_difference.csv) · [Common groups](overlap.csv)

Among repeated tall spellings with good photographic fits, the predicted sideways response averages 2.40 pixels in wider spans and 1.49 in tighter ones. Their difference is too uncertain to tell whether the response shrinks, and the sign changes at some alternate thresholds. The ordinary variation in the center of a tall letter is also smaller in tighter spans. [Movement](movement.csv) · [Differences](movement_difference.csv) · [Calibration](calibration.csv)

**Vertical space may matter more.** When the row above is closer than 32 scan pixels, the obstacle association is +18.9 points, compared with +9.0 at larger separations. The difference is +9.9 [0.4, 20.6]. Splitting instead by distance to the row below gives +0.5 [−8.9, 11.0]. Restricting to the same groups with all four combinations of exposure and row spacing weakens the evidence for the upper row to +8.7 [−4.4, 24.3]. The added effect of both failed shifts is actually larger with *more* vertical space. That complicates any simple ordering of choices.

## Do the hands share a hierarchy?

| Hand | Sites | l away from obstacle | l with one trial open | l with both blocked | Adjusted effect of any obstacle | Extra effect of both blocked |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 528 | 50/482 | 6/32 | 1/14 | +6.1 | Too few matches |
| 2 | 1,837 | 377/1,582 | 68/174 | 39/81 | +20.2 | +11.0 |
| 3 | 2,015 | 179/1,769 | 27/163 | 16/83 | +7.9 | +2.7 |
| 4 | 0 | — | — | — | — | — |
| 5 | 109 | 7/88 | 2/14 | 2/7 | +15.0 | Too few matches |

Hands 2 and 3 have the same ordering of raw rates. The **general association** is larger in Hand 2 by 12.3 points [4.7, 21.4]. They differ in baseline letter usage and the sections they wrote. Holding the exact remainder fixed reduces the difference to 3.2 points [−1.4, 8.5]. The extra response to two failed shifts differs by 8.2 points [−9.7, 28.0]. With complete blockage the estimates are +10.3 for Hand 2 and +0.2 for Hand 3, both uncertain. No clear ranking of strategies follows. The expanded sample adds 24 Hand 4 positions, all tall. [Direct hand comparisons](byhand.csv) · [Counts](counts.csv)

## The side of the loop

On [f77r, line 14](inspect.html#ktail-f77r-qo_eedy), words 4 and 7 read `qoteedy` and `qokeedy`. Both are in the tighter span class. In the first case the upper stroke is projected on the right. In the second it is on the left. Look at the **extra loop on the left of t**. A `k` can leave that part of the upper space empty while retaining a tall sign. [Hand 3 on f114r](inspect.html#ktail-f114r-o_aiin) has a similar pair. [Hand 2 on f76r](inspect.html#ktail-f76r-qo_ain) illustrates a reversal in the projections and how a near-center estimate can miss the actual side.

I tested this idea after looking at examples. Among surviving `k` and `t` spellings with a stroke on only one side within 0.24 typical word widths, the share of `k` is **280/361 (77.6%) on left exposure and 278/407 (68.3%) on right exposure**. Matching the same face, prefix and exact remainder gives +10.4 points [5.4, 15.8]. In 24 groups where both side and letter vary, 17 favor `k` on left exposure and seven reverse. The matched odds ratio is 2.61 [1.62, 5.50].

- Hand 2 gives +8.4 points and Hand 3 gives +10.9. The difference is −2.5 [−13.2, 8.1]. Just five informative sheets contribute per hand. Hand 5 contributes one additional pair. [Side estimates](sides.csv) · [Hand comparisons](side_hands.csv) · [All 81 informative positions](left_loop.csv)
- The effect remains with alternate readings IT and RF (+9.2 and +8.5) and with ranges of 0.20, 0.28 and 0.32. At 0.16 it vanishes. Some control positions also produce large estimates with exact spelling fixed. Matching the upper sign and distance band in the broader sample reduces the estimate to +5.8 [−2.3, 12.4]. A shape-specific response is plausible, with an unresolved dependence on how positions are measured.
- I read randomized upper windows without lower transcriptions. Of 68 usable side judgments, 62 agree with the projection. Requiring the reread stroke to be inside the same distance cutoff leaves only eight informative groups, five in the predicted direction and three reversed. The interval now includes zero. [Review](reread.csv) · [Checks](checks.csv)
- Where **both trial shifts fail**, nine of ten matched `k/t` groups favor `k`. That is only 26 observations on five informative sheets, and the estimated difference weakens substantially with IT. This is a lead. [Inspect the ten groups](inspect.html#kblocked-f79v-qo_edy)

### How far does this carry?

On [2,964 other lower words](new_sites.csv) at word starts or after ten other prefixes, the main `l` association recurs. It is +9.2 points [4.2, 14.4] after matching face, prefix and position class. The extra effect of failed shifts is +4.6 [−8.6, 20.0]. The side comparison for `k/t` has only 14 informative groups and estimates of opposite sign in Hands 2 and 3. No exact same-face group varies in both side and tall letter. The broader association transfers better than the proposed sequence of responses. [Transfer results](transfer.csv)

### An l may also precede the tall letter

Of 774 original `l` readings, 307 end the word at `ol` or `qol`, 196 immediately precede a `k` or `t`, 17 have another tall letter later, and 254 have a nonempty remainder with no tall letter. The last category alone still shows an association with overhead strokes. In a separate test, I compared forms like `qolkeedy` and `qokeedy`, preserving the tall letter. With that base spelling fixed, the extra `l` is 2.0 points more frequent under an obstacle [−0.8, 4.2]. This does not establish a routine insertion to push the next letter over. [Categories](modes.csv) · [Further comparisons](followup.csv)

## Working interpretation

The best-supported rule of thumb is to expect fewer tall shapes in the space occupied by a descending stroke. The writer may have several ways to accomplish that. Changing the gap, choosing a form without a left loop, writing a short form or simply allowing contact can all produce the pages we see. These observations do not tell us which option came first. The next useful comparison would measure actual contact and loop shape at the same upper-letter distance, including cases in which the writer allowed the strokes to meet.
