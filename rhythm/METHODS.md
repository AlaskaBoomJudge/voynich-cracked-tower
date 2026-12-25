# Measuring short-range resemblance in handwriting

[Results](FINDINGS.md) · [Study plan](DESIGN.md) · [Photograph viewer](inspect.html) · [Earlier tail protocol](../tails/METHODS.md)

## Sample and positions

[Collect](collect.py) uses the local [Yale MS 408 photographs](https://collections.library.yale.edu/catalog/2002046), earlier [registration](../fit/METHODS.md) and [text and box assignments](../crossings/METHODS.md). The symbol y denotes a transcription label. Words, paragraphs and uninterrupted segments use the project's default ZL reading with uncertain spaces split. The numbered hand and physical sheet codes come from that same dataset. No hand is inferred from the curves.

Of 10,264 registered running-text boxes ending in y, 8,685 have a head match of at least 0.60 and meet margin and duplicate checks. These include all 6,514 from the [preceding study](../tails/heads.csv). Other faces use the same detector, accepting one hit per six-pixel neighborhood. Page width is standardized to 1,400 pixels. Patches use interpolation at half-pixel intervals. The same center is also sampled from the larger JPEG where available. [Scan files](scans.csv) · [Locations](locations.csv)

[Ruler](ruler.py) follows connected horizontal ink runs near the previous center, allowing for the previous direction. Ink is evaluated against a light patch percentile (88th) and a dark head percentile (fifth) with a minimum luminance difference of 40. The global threshold is 0.26 on this local scale. Blank rows, a run wider than 5.5 pixels, a jump above 1.8 pixels relative to the extrapolation, a mean width below 0.72 or an initial displacement above 1.85 fail the screen. The main sample requires a head score of 0.66 and a continuous path from depths 1 through 8.5. Cases on f103r and f116r were withheld as specified in the plan. The complete comparison restores both.

At depth d take the mean horizontal center at d−0.5, d and d+0.5. Positive values increase to the left. The early sweep is the center at 8 minus the center at 2. The bend is the sweep from 5 to 8 minus the sweep from 2 to 5. These are geometric measurements, with no assumption about the actual direction of pen travel. The pen measure is mean peak normalized darkness times local contrast. It does not measure pressure or ink chemistry. The viewer marks the center of the ink at each integer depth, so its guide can differ slightly from a value averaged over three half-pixel rows.

[Strokes](strokes.csv) includes flags ok, use, strict, main and corresponding large-scan measurements prefixed hi_. Paths beyond the first failing row should be ignored. One observer inspected a deterministic sample of 25 retained traces per represented hand and all ten illustrative groups. This was a spot check without exclusions. Weak strokes and mislocated loops remain possible. Across the 3,576 main tails also traceable on the larger scans, agreement is high for sweep. The correlations by hand range from 0.96 to 0.98. The comparison reuses the same head anchors. [Robustness checks](robust.py) also use independent dark peaks in two fixed horizontal bands with no tracking history. That estimate correlates 0.91 with the primary measure across 4,355 tails and gives 9.1% for immediate neighbors.

## Pair design

[Pairs](pairs.py) uses only different normalized spellings with the same hand on the same face in the main analysis. Positions count **all words**, including those without a measured y. Same-line comparisons must be in a continuous segment, separated by more than 12 pixels in x in reading order and fewer than 32 in y. A wrap requires the actual last and first words, a consecutive locus number, consecutive positions in the text stream and a wrap in the inherited paragraph data.

A next-line comparison uses all eligible pairs in adjacent numbered loci of the same paragraph. Near requires a vertical separation of 15–70 reference pixels and a horizontal distance within one face-specific median word width. Across requires a horizontal separation of at least four word widths. Adjacent numbered lines can be poor proxies for actual neighbors around illustrations. Near and wrap are subsets of next. [Individual pairs](pairs.csv) intentionally lists a pair twice when it fits two relations.

For each relation and face compute the mean absolute difference in sweep. The reference is the face's mean absolute difference among all possible distinct pairs satisfying the spelling condition. Both averages are then weighted by the number of target pairs on that face. Closer is 100 times one minus the ratio of those averages. Negative values indicate greater differences than the reference. [By face](by_page.csv) · [Combined](results.csv)

The reference in the inside-only check also uses inside positions. Other means that the sign immediately before y differs between the two words, with an empty prefix in its own group. Short and long end at depth 6 or 10. Strict requires score 0.72, maximum width 4.5, peak above 0.38 on every row, and initial deviation under 1.35. Native requires both the standard and large-scan tracks. The adjusted comparison subtracts a ridge regression within hand using page-centered measurements and predictors. Predictors include word, preceding sign, role, head score and scale, ink width, darkness, contrast and x and y position, with quadratic terms for numeric variables. Whole word indicators require six instances in that hand. The penalty is 5. These fits use the study sample and are sensitivity checks. [Results](checks.csv)

## Local controls

- [Matched comparisons](matched.py) keep one end fixed, take the average distance to all eligible alternative tails and average the two possible directions where both qualify. Word_row replaces a neighbor by a tail at least three word positions away in the same segment. Word_radius uses another line in the same paragraph at least 15 pixels away vertically and at a Euclidean distance within 0.20 median word widths of the original distance. Word_strip uses five or more lines away and the same horizontal neighborhood as the replaced word. Vertical_row uses another location on the very same opposite line, at least two word widths from the held tail. These are scan-space distances without correction for parchment distortion.
- [Repetitions](repeats.py) fixes one end and replaces the other by the same spelling or one with the same penultimate sign, at least three lines away or at least four positions distant on the same line. The skip_clean comparison uses the complete intervening word and requires no y anywhere in it. [Middle](control.py) separately checks only its final sign.
- [Shuffles](shuffle.py) hold the chosen positions and labels fixed and exchange measurements uniformly within a face and hand or within an uninterrupted line segment. Segments with fewer than two measured tails cannot change. The line shuffle preserves all line-level means. This differs from the page reference, which uses only eligible pairs. The 4,000 draws use a two-sided absolute deviation from the shuffle mean with a plus-one correction. The adjusted shuffles exchange precomputed residuals. They do not fit a fresh spelling model on each draw.
- [Smooth trend](robust.py) fits x, y, their squares and product within each face, with x scaled by 600 and y by 800 before centering the polynomial columns. The ridge penalty is 1. [Refitted trend](trend.py) permutes residuals within a face, adds the smooth prediction back, refits and compares with 3,000 such draws. The result is sensitive to how much genuine local behavior gets absorbed by a smooth trend.
- [Alternate forms](alternate.py) uses the y tracking algorithm on q and the earlier [upright measurement](../fit/measure.py) on k or t after o or qo. The latter uses both correlations at least 0.60, excludes f115v with a known registration problem, and rescales its nine-pixel lean to six. [Slant](slant.py) uses a normalized dot product of deviations from the respective means of each shape on each face. This auxiliary comparison needs at least three samples of each shape per face and has slightly different pair counts. Centering in small samples can bias it downward. Use the matched absolute differences in [controls](controls.csv) for hand estimates.
- [Uprights](uprights.py) independently finds two separated intensity peaks one and eight pixels above the body on each available larger scan, requiring a visible valley and consistent motion of the two stems. Of 2,199 positions, 1,390 pass. Their lean correlates 0.70 with the original. [Direct checks](direct.csv) · [Original estimates on this subset](robust.csv)

## Uncertainty and reproduction

Intervals use percentiles over 5,000 draws of whole contributing sheets with replacement, or 3,000 in some sensitivity comparisons. Hand differences use 10,000 separate draws within each hand. The output omits intervals for fewer than four sheets. These calculations preserve the grouping of reused tails within a sheet and treat the measurements and fitted controls as fixed. A few sheets carry much of the weight. Hand 2 and Hand 3 often occur in different sections. The additional contrasts were chosen during exploration. Permutation probabilities are descriptive, without correction for the number of comparisons. These are observations from a single manuscript.

Run from the project root with Python, NumPy, Pillow and SciPy. All source data are local. The optional numbered diagnostic grid uses Node and @napi-rs/canvas. The offline viewer uses data.js and the relative paths to the original page scans. The 10 examples are selected to illustrate both similarities and exceptions. The other choices enumerate the measured pairs in their group.

```powershell
python -B rhythm/collect.py
python -B rhythm/ruler.py
python -B rhythm/pairs.py
python -B rhythm/matched.py
python -B rhythm/shuffle.py
python -B rhythm/alternate.py
python -B rhythm/slant.py
python -B rhythm/control.py
python -B rhythm/uprights.py
python -B rhythm/repeats.py
python -B rhythm/robust.py
python -B rhythm/trend.py
python -B rhythm/gallery.py
python -B rhythm/verify.py
```

The compressed image arrays are rebuildable intermediates generated by collect.py and uprights.py. After running collect.py, these optional commands reproduce the 100-stroke inspection grid.

```powershell
python -B -c "import numpy as np; np.load('rhythm/patches.npz')['small'].tofile('rhythm/grid.raw')"
node -e "const g=require('./aim/check.cjs').csv('rhythm/strokes').filter(r=>r.main);require('./rhythm/audit.cjs')([1,2,3,5].flatMap(h=>g.filter(a=>a.hand==h).sort((a,b)=>Math.sin((a.index+22)*174.223)-Math.sin((b.index+22)*174.223)).slice(0,25)))"
```
