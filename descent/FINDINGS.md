# Where a tall letter fits

[Compare photographs](inspect.html) · [Methods and reproduction](METHODS.md) · [Initial design](DESIGN.md) · [Earlier study of openings](../crossings/FINDINGS.md)

**The position of a descending stroke is a better clue than its measured length.** The association reaches inside the next line's words. When an extra letter precedes the place where a tall letter could go, the strongest association moves right by roughly the width of that extra letter.

## Start with one line

On [f34v, line 3](inspect.html#switch), words 4 and 10 read `olchdy` and `okchdy`. The difference is a single letter. Above the first, the end of `dychedy` comes down near the `l`. Above the second there is room for the `k` to rise. Both positions have the same estimated spacing between rows, 27.5 pixels. ZL, IT and RF agree on the two lower readings. The upper `y` scores just below the cutoff for tracing its length, so this illustrates the position comparison only.

Here and below, EVA strings label written forms. A plain bench reads `ch`, a marked bench `sh`. I count `k t p f` as tall letters or gallows, including forms that begin with a covering `c`. These labels imply no pronunciation. See [Patrick Feaster's discussion of the signs](https://griffonagedotcom.wordpress.com/2020/08/24/ruminations-on-the-voynich-manuscript/) and [Yale's MS 408](https://collections.library.yale.edu/catalog/2002046).

## Does the length matter?

I traced how far the ink continued below the fitted head of each letter. I compared longer and shorter traces of the same upper letter on the same folio face. A positive number means more plain `ch` openings below per five extra pixels of descent. The intervals resample whole sheets.

| Upper letter | Aligned positions | Change in plain ch | Approx. 95% interval |
|---|---:|---:|---:|
| Initial q | 440 | +0.1 percentage points | −2.7 to +3.1 |
| Final y | 890 | −1.0 | −2.9 to +0.5 |
| Final l | 353 | −3.2 | −9.1 to +0.8 |

Across [1,683 positions](locations.csv) on 147 faces, none showed a reliable rise in the main test. [Two instances of qokain on f75v](inspect.html#drop) have estimated drops of 14 and 24 pixels, both over plain `ch`. [All slopes](trends.csv) · [Counts](bins.csv)

**There is a possible exception for q.** I went back through all 440 windows at a depth of 22 pixels, with the lower readings hidden. I could judge 286. Another 75 seemed to meet other ink, 29 were uncertain and 50 had an unclear letter or a poor fit. Among the 286, `ch` occurred below 70 of 190 reaching the cutoff and 27 of 96 stopping short. The page-adjusted difference was +4.8 points with a wide interval from −5.6 to +22.8.

The continuous trace on just those 286 gave +5.5 points per five pixels (interval +1.3 to +11.1). Including possible contacts reduced it to +1.2. Matching the exact upper word within a face left only 65 informative positions and reversed the sign. Excluding contacts can select cases according to what was written below. This makes a general rule based on length hard to defend. [Contact judgments](contact.csv) · [Sensitivity to selection](contact_tests.csv)

The bottom edge of the whole upper word rectangle gave a much stronger result, +9.3 points per five pixels for `q`. But the correlation between that depth and the traced drop was only 0.072. A word rectangle can encompass several strokes. Its boundary can also reflect how someone separated the lines. [Comparison of measures](length_checks.csv)

There is a second problem inside words. Under an upper `y`, the automatic trace was **more** likely to hit its 30-pixel limit if a tall letter sat below it (63/198 versus 16/116). In the scans the two strokes can merge, allowing the trace to continue into the lower letter. I would give little weight to length estimates at these intersections. [Interior traces](landing.csv) · [Tests](landing_tests.csv)

## Which letters show the effect?

At the predicted opening below, an initial `q` above was associated with 21.5 points more plain `ch` than an upper initial `o`. A final `y` above was associated with 10.9 points more than a final `n`. A final `l` gave only +0.25 points against the same `n` comparison. Only initial `q` and final `y` passed the correction across the 17 upper-letter comparisons. None of 30 separate tests of other lower openings passed its own family correction. These tests compare letters at the word opening. Looking farther into the word reveals another pattern. [Letter comparisons](letters.csv)

## The location moves with the prefix

I estimated the lower opening from the preceding word's right edge. I then moved the test point across the word in small steps, looking for a likely upper `q` or `y` near each point. The location calculation never uses the width of the word being predicted. The table gives raw counts at the two positions of strongest decline. The last column compares like positions on the same face and type of line.

| Lower prefix | Tall letter with q or y above the slot | Elsewhere | Adjusted difference |
|---|---:|---:|---:|
| o | 157/338 (46.4%) | 1,634/2,466 (66.3%) | −21.4 points [−29.2, −15.1] |
| qo | 263/349 (75.4%) | 1,813/2,033 (89.2%) | −13.6 points [−16.8, −10.8] |

The location matters even when the same positions are used throughout the scan. Distances are fractions of that face's median word width to the right of the estimated opening.

| Test point | Tall after o | Tall after qo |
|---|---:|---:|
| +0.20 widths | **−21.4 points** | −7.3 points |
| +0.40 widths | −8.3 points | **−13.6 points** |

Swapping the two positions weakens both associations. The sum of the two changes is 19.5 points [11.2, 28.9]. Comparing only words **on the same line** still gives declines of 20.4 and 16.4 points at the respective positions. Using each target word's own left edge also gives the shift, though the minimum for `o` moves to +0.10. These are exploratory comparisons on the same pages. The intervals do not account for the search over offsets. [Full scan](scan.csv) · [Same-line checks](prefix_tests.csv) · [Paired differences](shift_tests.csv)

- **Which forms take their place?** After `o`, the frequency of `l` rises from 21.2% to 35.2%. After `qo` it rises from 4.5% to 12.0%. Both `k` and `t` decline in the adjusted comparison. The decline is larger for `t`. A smaller decrease in tall letters appears after `ch` and `sh` as well. [Counts and hand breakdown](replacements.csv)
- **What if the rest of the spelling is identical?** Holding face, position class, prefix and exact remainder fixed leaves 24 groups with variation in both alignment and the choice of a bare gallows versus `l`. The matched odds ratio for a gallows is 0.21 under a projected stroke. Only 117 positions in those groups inform this odds ratio. [Exact comparisons](exact.csv)
- **Could any word boundary above do this?** Matching the upper edge's horizontal distance in narrow bands, the lower tall letter is less frequent under initial `q` than initial `o` (−19.9 points) and under final `y` than final `n` (−18.1). The checks for upper final `l` and `r` are inconclusive. [Edge controls](specificity.csv)
- **Does every hand do it?** Hands 2 and 3 show both declines. In Hand 1 the estimate after `o` is negative but uncertain and the estimate after `qo` is slightly positive. Hand 5 has little material and Hand 4 has no eligible examples for these two comparisons. A universal rule would be premature.

## Room between rows also predicts the form

I estimated spacing at 14,562 positions on 169 faces using ink to the left and right of the test point. For each five extra pixels between rows, plain `ch` fell by 2.9 points, a tall opening rose by 2.1 points, and the share of marked `sh` among the two benches rose by 5.6 points. These are within-face comparisons. The pooled raw counts can obscure the pattern. [Row tests](rowtests.csv) · [Other forms](otherforms.csv)

The direction is specific. At 12,238 sites with estimates on both sides of the lower row, a larger gap **above** accompanied more tall openings (+2.07 points per five pixels). The gap **below** showed little association (+0.12). The increase with room above is visible in each of Hands 1, 2 and 3, including when no overhead `q` or `y` is required.

I also picked the first instance of each of two spellings on a face with matching word position and remainder. Choosing the one with the wider gap above worked as follows. Ties are omitted.

| Which spelling has more room above? | All pairs | At least 5 pixels apart |
|---|---:|---:|
| sh over ch | 152/261 | 61/91 |
| Bare gallows over ch | 59/92 | 28/37 |
| Gallows through the bench over ch | 34/69 | 16/27 |
| Added bare gallows following the same prefix | 43/68 | 19/22 |
| Bare gallows in place of l following the same prefix | 42/68 | 16/17 |
| Bare gallows in place of d following the same prefix | 21/50 | 8/20 |

The small subsets with large spacing differences are suggestive. See [qoeedy and qokeedy on f84v](inspect.html#more) and [a contrary example on f79v](inspect.html#exception). [Opening pairs](choices.csv) · [Inside words](inside_tests.csv)

## Could the scribe simply move a word?

There is a hint of sideways movement. When a projected upper stroke is just left of the expected tall letter, the space before the word averages 0.014 median word widths wider than when the stroke is just right. Matching the previous ending changes the estimate to 0.010 with an interval including zero. The result is small against the coarseness of the rectangles. An analysis matching exact lower words also finds a shift in the group without gallows. [Spacing checks](slide_tests.csv)

**My working interpretation** is that part of what looks like a spelling rule reflects the space available between lines. A copyist could change the spacing, choose a shorter variant or lower a row to fit a planned word. A person composing on the page could do the same. The photographs cannot decide among these actions, establish stroke order, or tell us whether the variants carried different meanings.

The most useful next test would measure the actual horizontal position and height of the tall stroke within repeated identical words, using independently marked upper endpoints. That could distinguish sliding or shortening an unchanged spelling from changing which form appears. The strongest prediction to carry forward is the move from `o` to `qo`, with the two positions fixed in advance.
