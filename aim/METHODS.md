# Testing contact geometry

[Findings](FINDINGS.md) · [Comparison viewer](inspect.html) · [Design](DESIGN.md) · [Earlier visual protocol](../touch/METHODS.md) · [Page registration](../fit/METHODS.md)

## Positions and selection

Sources are the project's copies of the [Yale MS 408 scans](https://collections.library.yale.edu/catalog/2002046), inherited hand and sheet assignments, EVA transcriptions, position tables and previous contact judgments. Each ID gives folio, transcription locus and word number. Distances use a reference page width of 1,400 pixels, with no claim that this corresponds to a uniform physical size. The previously used 32-pixel spacing band comes from surrounding rows. The newly measured head-to-body gap is a different quantity.

1. The starting set consists of all 407 previously photographed bare k or t signs after o or qo with a projected upper q or y nearby. Fourteen lacked a matching lower box. [locations.py](locations.py) located 393 head and body pairs, including 338 for Hands 2 and 3. It uses the prior page corrections including f115v, the earlier [upper template detector](../descent/heads.py) and the [lower detector](../fit/measure.py). The upper point is at the base of the head of an initial q or final y. The lower point is between the two stems at the preceding oval's center level. Both detectors can be influenced by nearby ink.
2. Of 338, 247 had upper template correlation ≥0.60 and minimum of oval and upright correlations ≥0.53. A visual check excluded [21 doubtful placements](doubtful.txt), leaving 226 on 47 faces of 15 sheets. The first review used the full photographs. I knew the earlier contact results. I did not use the side predictions to choose this initial set.
3. After seeing errors, I checked all 338 again, in strips centered on the upper head and lower stems, with the intervening image removed. This was a check by the same observer, with prior knowledge of some exceptions. [92 cases](bands_exclude.txt) had doubtful, clipped or displaced landmarks. The remaining 246 include 208 in the first set and 38 additions. The union of 264 is in the viewer. The original 226 and its results are preserved, including problems such as the misplaced upper anchor in [#45](inspect.html#45) and lower anchor in [#331](inspect.html#331). There was no independent blind validation.
4. [prediction.csv](prediction.csv) includes all 338. The flags clean, bands and initial denote membership of the main comparison, second check and initial numerical cut respectively. [side.csv](side.csv) uses main, bands, both, extra and quality for the original 226, second 246, intersection, 38 additions and 247 passing the initial numerical cut. The full set without quality checks gives 126 correct of 154 side contacts, including three ties counted as misses.
5. For [transfer.csv](transfer.csv), [transfer.py](transfer.py) applied the same numerical cuts to Hands 1 and 5 and required a head-to-body gap of 20–52 reference pixels. It averaged the probabilities obtained from the two reference hands. This is a small descriptive check. Some correct side predictions occur even when the model expects very few overlaps, particularly #376.

## Ordinary shapes

I excluded all upper and lower word IDs in the original 407 from the reference bank. Other occurrences may be on the same rows or sheets. The reference pool comes from the same 54 faces occupied by Hands 2 and 3. The first 50 shuffled, page-balanced examples per hand and sign were reviewed. Selection used seed 80971. The q/y templates require head correlation ≥0.63. Lower k/t examples require ≥0.60 on both fitted parts, an eligible lower position and no projected q/y within 0.32 median word widths. [Sampled positions](donors.csv)

The full-size JPEGs were resampled at two raster pixels per reference pixel for the simulation. The 100 by 96 windows are centered horizontally at x = 50. The upper point is at y = 24 and the lower at y = 74. [ends.csv](ends.csv) marks a usable lower form with 1 and gives the approximate last visible depth of each upper tail in raster pixels. A zero omits a form. [reject.txt](reject.txt) lists further exclusions after looking at segmented masks, mostly for an extraneous sign or a badly fitted fragment.

[forms.py](forms.py) uses local darkness relative to the 85th and second percentiles of luminance with minimum scale 40. It thresholds at 0.34 and selects connected pixels in a bounded region around each letter. A three-pixel morphological closing determines component membership only. The actual silhouette contains only thresholded foreground. The q corridor allows near-vertical travel and y allows a widening left curve. Upper masks start one reference pixel below the head. Lower masks include strokes up to 32 reference pixels above the body. A clear isolated tail can be easier to identify when short, and faint strokes can fragment. The model is sensitive to those choices. [282 forms from 277 other word positions](forms.csv)

## Placing the shapes

[geometry.py](geometry.py) pairs every applicable upper and lower form within hand. It translates them without stretching, rotating or bending, rounding relative distances to the nearest half reference pixel. The comparison uses 295,749 placements for the 226 sites. These are simulations from a small shared bank. They do not increase the number of independent observations.

An overlap requires a common foreground pixel. To assign a location, search from the upper head downward for the first row of overlap. Use the leftmost overlap plus half the count of additional overlapping pixels along the next six consecutive upper pixels on that row. The center of the lower form is estimated halfway between the left and right median ink positions in a strip roughly 5–10 pixels above the body. The central band extends two reference pixels either side. Alternatives use one or three. An apparent meeting on a loop in the photograph can differ from a location defined by this band. First overlap in the downward search has no implication for pen order.

Each site receives model frequencies p, L, B and R for any overlap, left, middle and right. The predicted side is the larger of L and R when the earlier review classified a supported lateral contact. It ignores the size of p for this specific comparison. A tie counts as a miss. Confirmed contacts require a visible join and path score ≥0.40 in the earlier native scan review. Nonconfirmed sites include uncertain cases and are never assumed to be observed gaps. Initial sight readings of the contacts predate the shape simulation. [Calibration](calibration.csv) · [Counts](residuals.csv) · [Conditional estimates](conditional.csv)

[expectations.csv](expectations.csv) includes comparisons at the actual relative locations with the other hand's bank, and using 0.24 and 0.46 darkness thresholds. The side scores use all signs in each bank, even when a donor was measured on the target page. The probability model has no fitted outcome parameters. The leaves of this comparison are still drawn from a single manuscript.

## Separating placement from local steering

The basic model fixes the head and the base. That retains any adjustment to spacing or placement. The separate exchange test keeps the upper point and vertical separation but replaces the horizontal offset of the lower stem from the earlier prediction. The prediction uses the preceding word's right edge plus 0.48 median word widths for o or 0.68 for qo. I take the mean over other comparable sites and weight each recipient once.

- face matches page, lower k/t and prefix. type adds q/y. prior instead adds the preceding word's final sign. word matches page and the exact lower reading. sheet matches sheet, hand, lower sign, prefix and upper sign.
- oval exchanges the distance between the oval and the uprights while fixing the oval. j1 through j12 average symmetric sideways shifts, in reference pixels. [Displacements](displacements.csv) · [Second set](bands_expectations.csv)
- [peak.py](peak.py) compares the decrease in overlap after a sideways shift with that same decrease at exchanged placements. The calculation uses the common eligible sites, so the figures differ from shifting all 226. [Results](peak.csv)

[rays.py](rays.py) separately measures straight sections in the native q windows. I fit brightness-weighted centers 2–8 reference pixels down from the head and 0–8 up from the lower body, requiring a gap of at least 22. I exclude weak and inconsistent fits. The sections do not overlap. The test compares their extrapolated horizontal separation at the vertical midpoint to the nearer of two uprights, with an exploratory tolerance of two reference pixels. A swap substitutes the local slope and intercept offsets around the retained anchors. Alternatives use thresholds of one or three pixels and points 12 or 16 pixels above the body. [Segments](rays.csv) · [Results](angle_tests.csv)

[lean.py](lean.py) asks which way the lower shape would have to move to increase its overlap frequency. With shifts of two pixels left and right, a difference of at least 0.10 defines a distinct opportunity. A positive measured lean means the upright center nine reference pixels above the body lies farther right. Its contrast is against the mean of other occurrences of that letter on the same face. A positive product of this centered lean and right-minus-left overlap means the sign leans toward the direction of greater expected contact. No photograph is selected for actual contact here. The diagnostic gain estimate extends the lean contrast linearly to a height of 16 and multiplies it by the local finite difference of the modeled contact probability. The measured lean and position share the body point, a possible source of error.

[randomize.py](randomize.py) shuffles the lean contrasts within matched groups 6,000 times. Each shuffle preserves the lean distribution and measured positions. Permutation probabilities are two-sided distances from the shuffle mean. The direction threshold, angles and condition restricting the head-to-body separation to at least 29 pixels are exploratory. [Sites](direction.csv) · [Tests](permutation.csv) · [Alternative tolerances](tilt_checks.csv)

[curves.py](curves.py) measures eight y examples discovered after seeing model errors. I estimated the junction in a magnified contact sheet with origin at the upper head and grid spacing of five reference pixels. [points.csv](points.csv) stores display coordinates from the optional tips function in [check.cjs](check.cjs). [curves.csv](curves.csv) gives the number of same-hand y silhouettes with any foreground within each radius of that point. This cannot establish the precise endpoint of a stroke once ink overlaps. These selected exceptions are unsuitable for an independent significance test.

## Uncertainty and reproduction

[results.py](results.py) uses percentile intervals over 6,000 resamples of whole target sheets. Most statistics average differences per site. Columns observed and expected are totals, with diff expressed in percentage points unless measuring distance. For angles, counts in the expected column can be fractional. For the side score the comparator is always choosing the right. [hands.py](hands.py) standardizes over shared strata with weights n₂n₃/(n₂+n₃) and resamples sheets separately within each hand. These intervals hold the donor forms and within-page comparisons fixed. They omit uncertainty from sampling different donor shapes or from the visual coding. They are descriptive. Section and hand are intertwined, with few sheets and many unadjusted comparisons. The shuffle and the sheet resampling ask different questions.

From the workspace root, with the earlier project files, Python, Pillow, NumPy and SciPy, run the following commands. No download is required. The landmark reviews and mask endpoints are saved inputs. Running the initial step regenerates the 400 reference windows and can take a few minutes.

```powershell
python -B aim/locations.py
python -B aim/forms.py
python -B aim/geometry.py
python -B aim/rays.py
python -B aim/results.py
python -B aim/hands.py
python -B aim/transfer.py
python -B aim/peak.py
python -B aim/lean.py
python -B aim/randomize.py
python -B aim/curves.py
python -B aim/gallery.py
python -B aim/verify.py
```

[inspect.html](inspect.html) runs offline with data.js and the original full-size photographs. The optional review sheets require Node and pngjs. [verify.py](verify.py) checks sample membership, counts, source paths, and gallery coverage. The browser's own overlap calculation was also compared with the Python results at all 264 displayed positions.
