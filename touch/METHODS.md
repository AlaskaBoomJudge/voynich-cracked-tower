# Following ink across rows

[Report](FINDINGS.md) · [Viewer](inspect.html) · [Initial design](DESIGN.md) · [Prior sampling and spacing method](../room/METHODS.md)

## Sample and photographs

The original 4,489 eligible positions in [room/sites.csv](../room/sites.csv) include bare EVA k, t or l following o or qo in ordinary paragraph writing. I kept every main position with a projected upper q or y within 0.12 of a median word width of the projected tall sign. With P the end of the preceding lower word and s the face’s median word width, the projection is P + 0.48s for o and P + 0.68s for qo. There are 407 k/t positions and 161 l positions. Conditioning on the actual lower form rules out inferring whether an individual writer changed a planned letter.

The k/t windows cover 93 folio faces on 36 sheet groupings in the existing project. The IDs give folio, numbered transcription locus and one-based word number. A locus can depart from the physical line. Hand assignments, transcriptions, alignment and sheet groupings are inherited from [prior work](../crossings/METHODS.md). The estimates of horizontal and vertical space come from [room/pitch.csv](../room/pitch.csv), including the corrected f115v registration. The principal spacing split is below 32 pixels at a reference page width of 1,400. The estimates use nearby rows and omit the lower target box. A blocked case has a projected obstacle at both ±0.08s trial offsets, roughly six pixels. Smaller movements can remain open.

I used full-size JPEGs from [Yale MS 408](https://collections.library.yale.edu/catalog/2002046), 19 existing pages and 74 additional pages from the [local Yale manifest](../data/raw/beinecke/manifest.json). For each crop the link, x and y in [windows.csv](windows.csv) specify the source and upper left corner. The crop is 174 × 148 native pixels. The predicted lower center lies at (87,115). Crops contain no marks or contrast edits. The projections are approximate. For instance, [#290](inspect.html#290) is poorly registered and is coded unclear. The viewer can show the context beyond the crop.

## Reading and checking ink

I reviewed the 407 crops visually in grids, originally shuffled with seed 1819 and grouped by original scan availability. [cases.txt](cases.txt) freezes the order. [first.txt](first.txt) records this pass without labels for hand or the blocked flag. I had seen some examples earlier. [second.csv](second.csv) records a selected review of 105 cases including uncertain readings and disagreements with the automated check. Sixty-six strings changed, including removal of question marks. I had access to the scores and context during review. There was one observer and no independent second reader. The first-pass join codes with a qualifying path would give 196 contacts. The reviewed codes give 194.

- R and L denote the right and left upright or loop of the lower letter. B denotes a middle or bar join. These describe apparent location, independent of pen direction. X was an occasional note for possible extension and was too unevenly applied to use as a count.
- N and G denote apparent near and wider gaps, pooled for analysis. O indicates another lower sign, D another upper stroke, U insufficient evidence. A question mark in the first pass indicates uncertainty.
- [paths.py](paths.py) computes darkness as (85th percentile of crop luminance − pixel luminance) divided by the larger of 40 and the distance between percentiles 85 and 2. Luminance uses RGB weights 0.299, 0.587, 0.114. This is a local scale. A threshold is neither an ink probability nor a physical reflectance.
- A smoothed horizontal ink profile and prior spacing estimate locate upper and lower row centers. The upper seed spans ±17 by ±5 native pixels around the projected stroke. The lower seed spans ±19 by ±6 around the projection or a previously fitted stem if its landmark scores reach 0.53 and its center falls within the prescribed bounds. The search extends 27 pixels either side of the horizontal range between centers and six pixels beyond the row estimates vertically. [paths.csv](paths.csv) preserves the centers and scores.
- A path exists when the same connected group of dark pixels intersects both seed boxes. Diagonal neighbors count in the main check. The path score is the highest tested threshold with such a connection, in steps of 0.05 up to 1.20. I used 0.40 and checked 0.25, 0.55 and four-neighbor continuity. An automated path can follow an unintended letter or miss a fine stroke. For [#194](inspect.html#194) the main score was 0.05 and manually placed points yielded 0.65. I kept its original unresolved classification.
- A supported contact requires both a visual R/L/B and a score ≥0.40. A supported gap requires N/G and a score below 0.40. Of 52 disagreements, 48 were visually joined with a low score, four visually separate with a high score. All 407 remain in denominators for supported-contact rates. Unresolved and other cases do not count as gaps. [readings.csv](readings.csv) contains all inputs and decisions.

## Measurements after review

I took [manual landmarks](ruler.csv) on all 46 members of groups with both a supported contact and gap and identical sheet, hand, lower word and upper sign. An additional 16 are examples only. Coordinates are relative to the crop, with y increasing downwards. The height proxy is the distance from the cap to the estimated oval center level at the upright, divided by native scan width / 1,400. Manual seed disks of radius four pixels gave the same side of 0.40 for all 46. Each group contributes one difference of means. Only five groups allow comparison on the same face. Conditioning on contact can itself select taller forms. [Measurements](measured.csv) · [Groups](pairs.csv) · [Estimates](height.csv)

The two-loop check covers the 77 supported contacts or gaps involving t. I marked approximate top positions of both loops in magnified crops and omitted four pairs where both apexes could not be read confidently. The relative rise of the right loop is (left y − right y) / scale. A tie is a tie in rounded pixel positions. Merging makes the apex particularly uncertain on the side of contact. [Coordinates](apex.csv) · [Summary](caps.csv)

The two middle q–t examples were selected after review. [audit.py](audit.py) uses a five-pixel-wide corridor under the bar and allows a one-pixel horizontal step per row. It also checks for three dark peaks with lighter gaps on each scan row within marked left, middle and right ranges. This checks a visible continuation locally. It cannot identify which pen stroke owns the middle trace. [Row values](under_bar.csv)

## Controls and uncertainty

The l comparison was added after the main study. Six of the 161 eligible l sites were on other faces, and f75v.63.6 lacked a measured row spacing. Thus 154 l windows entered the common comparison. I disabled the earlier fitted stem for **all** 561 cases and repeated the automated test. The lower box is centered horizontally at x = 87 for every crop. The counts measure local connections anywhere in the search strip. They do not require direct contact with the named sign. The short-letter IDs start at 408, with 437 omitted for missing spacing. [Window scores](control.csv) · [Counts](control_rates.csv) · [Matched results](control_effects.csv)

The additional [tail check](other_tails.csv) uses the earlier [trace method](../descent/METHODS.md) on other words in the same faces assigned to Hands 2 and 3. It excludes the upper words in the main sample. It requires a head shape score of at least 0.65 and initial q or final y. Traces can follow other ink. The two templates and maximum trace lengths differ, so compare differences between hands cautiously.

[compare.py](compare.py) aligns ZL to IT and RF in the same paragraph locus, masking the k/t distinction after o or qo for pairing only. A matched block must span two or more words, or have the same index in equal-length lines. Agreement requires exact unmasked readings for both upper and lower words. There were 171 supported contacts in 362 agreeing windows. These are different readings of one source. Blank alternatives may mean alignment failed. [Transcriptions](transcript.csv) · [Earlier comparison rechecked](prior.csv)

[study.py](study.py) uses the [previous matched analysis](../room/tests.py). In each stratum with both exposures the difference in proportions receives weight n₁n₀/(n₁+n₀). Confidence intervals use the 2.5th and 97.5th percentiles of 6,000 whole-sheet bootstrap draws. Direct hand rates standardize over shared strata, resampling sheets within hand. [audit.py](audit.py) compares within-hand effects by resampling the union of contributing sheets. With few sheets, imperfect registration, multiple exploratory checks and hands tied to sections, the intervals do not capture all uncertainty. They are descriptive and unadjusted for multiple testing.

[Counts](counts.csv) · [Within-face contrasts](contrasts.csv) · [Standardized hand comparison](hands.csv) · [Differences of effects](hand_contrasts.csv). In these tables q compares q to y, k compares k to t, short denotes the closer rows, center denotes both trial shifts covered, firm is the joint contact criterion, and visual uses just the reviewed contact reading. In control tables tall compares k/t to l.

## Reproduction

Run from the project root with Python, NumPy, SciPy, Pillow and the earlier workspace inputs. The photographic judgments and ruler coordinates are saved inputs. The local viewer uses the original JPEGs and [evidence.js](evidence.js) and works offline. Run `python -B touch/native.py` only if a required native JPEG is missing. It uses curl.exe and the Yale manifest.

```powershell
python -B touch/windows.py
python -B touch/paths.py
python -B touch/compare.py
python -B touch/study.py
python -B touch/control.py
python -B touch/audit.py
```

[windows.py](windows.py) and [control.py](control.py) produce disposable RGB arrays in row-major order. Each case occupies 174 × 148 × 3 bytes. The short-letter array retains the unmeasured case for stable indices. The browser does not require those arrays.
