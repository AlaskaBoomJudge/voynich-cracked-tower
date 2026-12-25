# Comparing the same spelling in different positions

[Findings](FINDINGS.md) · [Viewer](inspect.html) · [Initial design](DESIGN.md) · [Earlier geometry](../descent/METHODS.md)

## Source and selection

This study uses the project's existing [Yale MS 408](https://collections.library.yale.edu/catalog/2002046) copies, [word coordinates](../descent/boxes.csv), [normalized EVA readings](../descent/words.csv) and [eligible row contexts](../descent/rows.csv). The [earlier source notes](../crossings/METHODS.md) explain the transcription and alignment, including the original coordinate data via [Rozanova and Temerev](https://github.com/lrozanova/voynich-units/tree/956a7c4fc39981f4d116fa3f4edfccce6d065571). Pixel distances refer to the local 1,400-pixel-wide photographs. They are neither physical lengths nor distances traveled by the pen. The hand labels are the inherited attributions.

There are 6,058 mapped words beginning ok, ot, qok or qot. Requiring an eligible preceding word, a mapped upper row, local pitch information from the previous study, a box gap between −0.05 and 0.40 median word widths, and upper coverage at the test point and 0.20 widths to either side leaves [3,689 sites](positions.csv). Coverage allows a 0.14-width margin at an upper box. The number of sites in Hands 1–5 is 470, 1,348, 1,771, 0 and 100. The previous eligibility filters can themselves depend on scan alignment. They are held fixed here.

Let s be the median word width of that face and P the preceding lower word's annotated right edge. Following [the previous study](../descent/FINDINGS.md), project the tall letter at P + 0.48s for o or P + 0.68s for qo. The site is exposed if exactly one upper initial q or final y is within 0.20s. The q anchor is 0.10s from the left edge of its upper word and the y anchor is 0.12s from the right. The upper row is the preceding numbered locus. It may fail to identify the physically adjacent writing in complex layouts. These positions were determined before joining the new lower measurements. The earlier scan of offsets informed their selection.

The direct sample requires both directions on the same face for the exact same lower EVA spelling. In 52 such groups there are 141 nonzero projected offsets as rounded in [positions.csv](positions.csv). One, case 105, is within 0.01 px of zero and is omitted as a numerical tie for the main estimate. Keeping it changes the total from 2.94 to 2.88 px. This leaves the same 52 groups. The separately marked upper-ink check can use all 141.

## Registration correction

A review of the initial [windows](windows.csv) exposed 23 unidentifiable targets. The original registration aligned the dense bodies of rows. On some pages that allowed a sideways error of approximately one word. In [align.py](align.py) I re-estimated the page transformation using the spaces between annotated adjacent words. The score favors a pale center and dark writing on both sides. A coarse two-dimensional correlation across scales and translations is followed by a local affine fit. Neither the spelling nor the upper stroke assignment is a predictor in this score.

I used odd numbered rows to fit each transformation and even rows to decide whether it improved the original. The even rows are a selection check and cannot serve as a final independent test. I tried a narrower averaging window first. It scored centers of letters too highly and missed known line positions. Its unused output is [alignment.csv](alignment.csv). The retained score uses a 67-pixel region with the central 13 pixels omitted for the flank average. It must improve the odd and even scores by more than 0.008 and 0.006, respectively, and achieve an even score above 0.024. On the 117 faces with enough pairs, 83 corrections passed. Twelve passed with horizontal displacement above 35 px in absolute value at the reference point. The score is a diagnostic, not a probability of identifying the correct word. [Accepted and rejected fits](gaps.csv)

The correction changes where a word is sought in the image. The original relative locations of the upper and lower boxes determine the comparison groups throughout. The two registered line excerpts are displayed at equal scale. The viewer translates the crops without changing the underlying ink.

## Two kinds of measurement

**Manual ruler.** I read the last visible ink of the preceding word, the first ink of the lower word, the center of the round o and the midpoint of the two tall uprights at body height. These four horizontal coordinates are p, l, o and k in [ruler.csv](ruler.csv), where k denotes the midpoint even for the letter t. The gap is l−p, the leading portion is o−l, the span is k−o and their sum is k−p. For a word starting with o, the leading portion includes the distance into that oval. Flourishes, joins and uncertain divisions can affect a reading by several pixels.

The first pass was shuffled, with a native pixel ruler on windows enlarged threefold. The upper classifications and lower text labels were hidden. Some neighboring ink was visible. [First readings](rulers.txt) are relative to x in [windows.csv](windows.csv). An X marks an unidentified word, a dash indicates a clipped preceding end and a question mark marks uncertainty. After the first analysis I [re-read 42 windows](revisions.txt) covering unidentified, clipped or doubtful readings, disagreements about o versus qo and shifts over 20 px on either axis. These coordinates use x in [corrected.csv](corrected.csv). In cases 26 and 27 the larger surrounding lines were required. A negative location denotes a point left of the corrected window. These were assistant readings from one reviewer. The recheck was informed by the earlier results.

I also made a [separate upper reading](upper.txt) with the lower labels hidden and the expected upper letter class indicated. A narrow strip ending near the upper baseline plus 21 px usually concealed most of the lower word. I estimated the descending stroke's horizontal position partway down, roughly 10 px below its head. The estimate is not an exact tip location. An X means unresolved and a slash separates multiple candidates. In multiple-candidate windows the one closest to the projected upper anchor is used. The stricter check drops those windows and requires an offset over four pixels. Among 135 resolved windows, 119 agreed with the projected side including the near-centered case. This is a check on an already selected sample, not fresh replication.

**Automatic landmarks.** [measure.py](measure.py) fits an oval and two nearly parallel uprights using local contrast and template correlations. The detector uses the lower spelling and word box. It does not use the upper label or projected side. After template selection each side of the oval and each post is refined locally. The distance between the posts, their midpoint and their drift between the oval center and a point nine rows higher give different measurements. The gap from the oval's right ink ridge to the first upright is measured center to center between ridges. It is not the number of blank pixels. [Registered landmarks](registered.csv)

A [140-window sample](sample.csv) of the original placements, stratified across Hands 1, 2, 3 and 5, revealed false matches to adjacent letters. In the [ratings](review.txt), G means both landmarks looked plausible, U doubtful, X misplaced. Among 120 passing the initial loose threshold, 96 looked plausible. I chose a stricter cutoff of 0.65 for both scores after seeing this check. Of 78 passing it in the same sample, 76 looked plausible. This is calibration. In the separate direct ruler sample after registration, 86 of 141 passed the stricter cut. In all 86, both the fitted o center and tall midpoint are within four pixels of the ruler values. Errors below that threshold still matter for the small mean effects.

## Analysis

[Manual comparisons](manual.py) use the mean of all left instances minus the mean of all right instances for each exact spelling on a face. Each group gets one vote and one equal contribution to the average. Values greater than zero favor movement in the predicted direction for total displacement. The interval comes from 16,000 draws of physical sheets with replacement. Differences between hands are also drawn jointly by sheet. The direct analysis has only five contributing sheets for Hand 2 and six for Hand 3. [Per-group results](groups.csv) · [Sensitivity tests](ruler_tests.csv) · [Hand differences](hands.csv)

The [automatic site data](aligned_sites.csv) retain only fixed box assignments for the primary projection. For the separate comparison, exclude every face and spelling in the manual sample. Within the remaining groups, subtract means by face and spelling, then fit two indicators for a left and a right exposure against clear sites. This is an indirect contrast. Since all groups with both sides were removed, each indicator compares its side against clear sites in its own groups. We assume the two sets of groups are comparable. The same face or sheet can occur in both studies. The stricter cutoff yields 104 informative groups with 300 occurrences. The pixel comparison of Hands 2 and 3 uses their 291 occurrences. The left and right contrasts use all contributing instances with weights from the within-group predictor variation. They are not equally weighted group means. [Separate groups](supplement.csv) · [Hand estimates in pixels](other_hands.csv)

In the automatic tables all horizontal outcomes are in hundredths of a median word width except for [other_hands.csv](other_hands.csv), converted to native pixels with the initial face scale. The corrected scale varies slightly from this scale. The main and alternate exposures are a_ for projected q/y, o_ for a point 0.22s past the fitted o, ref_ for upper o/n with no q/y there, far_ for two rows above, and plus_ or minus_ for horizontal shifts of 0.50s. Controls do not have perfectly identical coverage. The [full automatic tables](aligned_tests.csv) also include a near-versus-clear comparison at ±0.12s, and pitch estimates inherited from the original registration. Treat the pitch results as diagnostic. The old [tests](tests.csv) predate the correction. The initial tip_ checks use the earlier trace coordinates and are omitted from the revised analysis.

Intervals are percentile ranges from sheet resampling. The automatic tables use 3,000 draws and the raw pixel hand comparison uses 12,000. No interval accounts for the exploratory search, selection of measurement methods, multiple outcomes or systematic scan errors. A preceding word with a different ending can change how the next one fits. A writer could change word placement, form, or even which spelling to use. Selection on observed tall letters can itself alter the apparent spacing pattern. None of these tests determines causation or stroke order.

## Reproduction

From the project root with the existing earlier studies, Python, NumPy, SciPy and Pillow, run `python -B fit/check.py` for the quick audit. The full sequence below rebuilds the main tables from the existing source data and saved readings. It overwrites derived results inside fit. Recheck the sampled images before reusing ratings with changed inputs.

```powershell
python -B fit/measure.py
python -B fit/positions.py
python -B fit/positions.py --attach
python -B fit/sample.py --pixels
python -B fit/repeat.py --pixels
python -B fit/contrast.py
python -B fit/align.py
python -B fit/recheck.py --crops
python -B fit/recheck.py
python -B fit/contrast.py --corrected
python -B fit/manual.py
python -B fit/check.py
python -B fit/difference.py
```

The RGB arrays are raw review data in scan order, with dimensions 140 × 44 × 80 × 3 for sample, 141 × 64 × 120 × 3 for repeat, and 141 × 110 × 135 × 3 for both. The viewer reads [catalog.js](catalog.js) and the original local scans directly. It does not require a server.
