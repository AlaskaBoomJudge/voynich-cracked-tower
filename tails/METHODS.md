# Measurement notes

[Findings](FINDINGS.md) · [Initial plan](DESIGN.md) · [Compare photographs](inspect.html) · [Earlier contact method](../aim/METHODS.md)

## Fixed inputs and screening

The sources are the existing project copies of the [Yale MS 408 photographs](https://collections.library.yale.edu/catalog/2002046), EVA spellings, word boxes, page corrections and hand and sheet codes. The y is a transcription label. Each ID gives the page, locus and word index in the project. The target IDs here identify the upper word. The earlier study indexed by the word below. The contact numbers are unchanged.

[Sample code](sample.py) reuses the [earlier detector](../aim/locations.py) on the 54 faces in the previously photographed Hand 2 and Hand 3 encounters. It starts from 7,301 word boxes ending in y. It requires head correlation at least 0.60, a full surrounding patch and one match per head within six reference pixels in each coordinate. All eight earlier coordinates are retained. A final y can be the entire word. Like the earlier study, all geometry uses the scan width divided by 1,400 as the local scale. It is not a physical unit. [6,514 candidate heads](heads.csv)

The main blank-space pool excludes both word IDs of every earlier encounter and all 400 sampled reference positions from the previous study. [Windows](windows.py) samples a 110 × 146 grid centered horizontally at column 60 on the lower-right edge of the loop, row 36. One step is half a reference pixel. Luminance is bilinearly interpolated from the full-size page. Darkness is measured from the 85th percentile of patch brightness, scaled by the distance to the fifth percentile near the head with a minimum of 40. The initial screening converts to grayscale before resampling. Traces use the RGB samples.

The paper test spans 18 pixels left to 9 right and 25–44 below the head. Of 2,145 grid samples, at most 43 may have darkness over 0.32. It is a screen for a blank interval under the letter. Writing elsewhere on the page, including farther down in the same column, is allowed. A long tail itself can enter the test strip. This screen may undercount long tails. The initial screen yielded 288 new candidates. I checked the actual photographs for foreign strokes, marginal cases and false heads and then inspected the paths. I removed 78 during the first check and nine more for poor placement or tracking. There was one observer with knowledge of the question. [Decisions](review.txt) · [All windows](windows.csv)

The 201 retained controls cover 20 faces in each hand, 13 sheets altogether. Some pages contribute many more than others. A stricter check limits the count to 10, and a wider one allows 86 dark samples across the entire patch width at the same depths. The final-line check uses the highest locus number in the available word table for each face. The 183 later-strip candidates marked check were set aside because they failed the original paper screen. Separately, seven of 12 additional same-page, same-word examples with writing below were usable for illustration. Neither group enters any blank-space denominator.

## Measuring the stroke

[Trace code](trace.py) starts at depth 1. It follows contiguous runs of dark pixels by proximity to a prediction from recent horizontal motion, taking the intensity-weighted center. It permits three missing half-pixel rows, then stops. The default threshold is 0.30. A trace can end early at a faint or broken stroke. The leftmost measured center is used even if the tip is lost. Heights between sampled rows are linearly interpolated. The endpoints of contacts are never treated as observed pen stops.

[Comparison code](measurements.py) uses the old [visually marked junctions](../aim/curves.csv) with leftward distances positive here. It compares each with all other eligible empty-space traces in the hand. Reaching as far at the same depth requires a center at least as far left as the marked point, with no tolerance. The nearest-ink counts instead use the minimum Euclidean distance to the tracked foreground. Changing the threshold to 0.22 or 0.40 leaves the count for case 28 at one. The count for case 267 is five at both alternative cutoffs. A one-pixel relaxation of the required horizontal distance gives three and 14, respectively. Counts with alternative thresholds retain the original review decisions.

For case 28, the only blank-space centerline to pass the strict threshold belongs to f113v.45.7. The strongest early drift comparison is f107r.51.11. Very short or broken tips complicate later measurements. The automatically suggested matches in counts.csv minimize early root mean square separation plus 0.45 times the distance to nearest ink. The viewer also includes manually chosen comparisons, especially repeated spellings and same-page examples. The displayed ring is for orientation and has a larger radius than the two-pixel test.

## Extra on-page check

After inspecting the principal results, I examined the two strongest early deviations. [Local sample](local.py) uses other candidates on f103r and f116r, excluding prior encounters, previous reference positions and everything in windows.csv. Of 319 additional candidates, I kept 102 and 95, respectively. I reviewed a marked strip from five to 14 pixels below each head, extending 15 left to five right. I excluded doubtful locations, traces and interference from nearby writing in the relevant portion. The judgments were visual and conservative rather than a precise foreground cutoff. These examples can have ink below the strip. The local tracks stop at depth 14. [Excluded numbers](local_excluded.txt) · [Local candidates](local.csv)

[Timing](timing.py) compares horizontal displacement over the interval starting one pixel down and ending three above contact. The shifted intervals use the same displacement threshold and vertical span moved farther down the reference curve. Only traces covering both ends contribute. [Sensitivity](sensitivity.py) varies the start and stop in both traces. The subpixel outputs are calculation precision. The scans, manual marks and registration do not support subpixel certainty. In particular a slight vertical shift moves the measured section along a bend. The first ten lines check on f116r was suggested by reading the results. No p-values are attached to these selected examples. The apparent contact does not identify stroke order.

## Reproduction

With the existing project data and Python, Pillow, NumPy and SciPy, run these from the workspace root. The review files are inputs. The optional review panel script uses Node and @napi-rs/canvas. The comparison viewer reads data.js and the existing page JPEGs locally. Numerical samples and their photograph IDs are saved, so the counts can be audited without rebuilding the raw samples.

```powershell
python -B tails/sample.py
python -B tails/windows.py
python -B tails/trace.py
python -B tails/measurements.py
python -B tails/local.py
python -B tails/timing.py
python -B tails/sensitivity.py
python -B tails/gallery.py
python -B tails/verify.py
```
