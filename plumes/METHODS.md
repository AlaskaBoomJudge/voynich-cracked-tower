# Checking the plume against the original scans

[Findings](FINDINGS.md) · [Local viewer](inspect.html) · [Earlier matching procedure](../span/METHODS.md)

## Sampling and review order

[The existing word aligner](../src/ink_align.py) supplied 1,982 regions in [aligned.json](../results/ink/aligned.json). Its widths come from page images, and the readings come from ZL3b. Of 538 words beginning with literal `sh` or `ch`, the stored alignment cost cutoff of 0.25 left 197 and 320 respectively. I kept all 197 `sh` cases and 103 `ch` controls. The control selection uses a fixed polynomial hash on the location string, with a different suffix for presentation order. It is a reproducible subset rather than a representative random sample. The counts by attributed hand follow the project's [running-text reader](../changes/moves.py).

[Sample code](sample.py) sorts by folio face and then by the presentation hash. The location string uses a zero-based word index. The reader and tables display a one-based index, with uncertain spaces joined. An earlier comparison using split spaces can therefore have different numbers for identical words. The `pair` field records the earlier position for an exact match of the page, row, word and following word in the selected comparisons. Only f105v.23 has both members in this sample.

The source photographs are [Yale University Library's MS 408](https://collections.library.yale.edu/catalog/2002046), in [the local full-size scan collection](../data/raw/beinecke/manifest.json). All image operations read the original JPEGs. The native window is 98 × 85, beginning 12 pixels left of the estimated word and 57 pixels above the estimated middle of its body. I reversed [the alignment shear](../src/ink.py) at the left part of each word using its left edge plus 30 pixels. That is an approximation to the strip-based shifts used in the original alignment. No image warp or smoothing is used in the pixel measurements.

The initial visual pass used 30 windows at a time, five across, with each pixel doubled for display. [Viewports](viewports.csv) contain only positions and page geometry. The assigned word, class and continuation were hidden. Small amounts of adjoining writing can still be visible. Prior work had exposed some of these pages and examples. There was one reviewer, the assistant, with no independent paleographer or second rater. [The locked judgments](ratings.txt) are read from left to right, top to bottom.

| Code | Criterion |
|---|---|
| D | A mark above the bench with a clear band of parchment between them |
| C | An apparent connection to the bench, including a faint but traceable line |
| U | A plausible plume with an uncertain connection |
| N | An ordinary bench with no visible plume |
| X | Wrong region, obstruction or unclear glyph identity |

The ratings remain as recorded even where a wider view suggests an error. Possible strokes from above are particularly visible in cases 123, 139, 148, 173 and 254. Cases 126 and 288 look misaligned. The reader flags them. No visual class is a claim about pen order.

## Continuity

Before revealing the transcription assignments I picked one point on the upper stroke and one on the bench for all 23 D cases. For each I also took the nearest unused C in masked order on the same folio face, resolving ties toward the earlier ID. One face, f104r, had no C. [Seeds](seeds.csv) therefore cover 23 D and 22 C windows. Case 139, retained in this group, appears to be a descender from above. Restricting the comparison to the 21 transcribed `sh` contacts still leaves two separated at 15%. These are calibration examples selected by visible appearance.

[The continuity code](verify.py) uses luminance 0.299R + 0.587G + 0.114B and the window's 80th percentile as local background. Darkness is one minus luminance divided by background. Each seed moves to the darkest pixel within a four-pixel radius. At each threshold, connect all retained pixels with eight-neighbor adjacency. If the two seeds are in different components, measure the minimum Euclidean distance between pixel centers in the two components. The number is zero for a connection. It is not an estimate of nib width or an exact count of intervening blank pixels.

The `link` column gives the highest threshold permitting any path inside the window, to 18 bisection steps. Its median is 0.060 for D and 0.302 for C. The `relative` field divides by the lighter of the two seed darknesses. At one quarter of that lighter peak, all D and one C remain separate. Faint ink, compression, and even an unrelated nearby stroke can change connectivity. Every threshold choice is exploratory.

## Following-word review

Only a fully readable, attributed text row in the joined ZL stream with another word after an ordinary space qualifies. This excludes wraps, drawing breaks, and incomplete rows. Of 300 openings, 277 qualify. I took all 206 among those marked C, D or N. The second review used separate native windows of 186 × 85 beginning nine pixels before the assigned right endpoint and 39 pixels above the word center, in a different hash order across pages. The first review and its preliminary results had already been seen. Only the windows were shown during this pass. [Following labels](following.txt) are Q for a visible `q`, O for another start and X for unclear.

The two binary judgments disagree with the automatic alignment in [36](inspect.html#36), [42](inspect.html#42) and [55](inspect.html#55). In 36 the target appears one word earlier than assigned. In 42 there are consecutive `shedy` forms and the image appears to begin on the first. In 55 even the row appears wrong. In [94](inspect.html#94) the endpoint appears to include the following word, leaving no visible continuation. Matching the q classification cannot guarantee the correct row or identity. Uncertain and obstructed examples, and apparent contacts over transcribed `ch`, are excluded from the D vs C comparison of `sh`.

[The page test](audit.py) conditions on the numbers of D and C, and q and other, separately on each page. Under independent within-page reassignment, the number of D cases followed by q has a hypergeometric distribution on each page. The exact distribution of the sum is the convolution of these distributions. Pages where either trait is constant have no information and are omitted from both observed and expected totals. The two-sided tail counts absolute departures at least as large as observed. Exchangeability within a page is a simplifying assumption. This test does not control all word choices, line dependence, or the exploratory search.

## Ink shade

[Ink analysis](shade.py) uses 175 `sh` windows marked D, C or U. The 44 already pointed to in the continuity check retain their original upper seed. [Additional upper points](tops.csv) cover the other 131. These extra points were taken after the outcomes had been seen. The sample for this question uses more uncertain cases to allow within-row comparisons.

The plume measure averages the ten darkest pixels in a disk of radius six around the upper point, clipped to rows 0–43 and columns 0–76 of the viewport. The base uses rows 44–71, columns 12–58. The two sides use columns 12–33 and 37–58, and the tail starts at column 74 and requires at least 20 pixels of width before the word endpoint. The plume background uses the whole upper rectangle. Each lower region uses its own background. For each, darkness uses the region's 80th percentile. Alternative columns use the darkest three pixels, the unadjusted brightness scale, and the estimated background alone. Fixed regions are imperfect for slanted writing and may contain unrelated ink.

A row supplies one comparison between its first and last eligible `sh` words. The two shade differences have matching signs if the darker of the two plumes is above the darker base. The subset marked `both_clear` excludes a U at either endpoint after selecting the endpoints. `gap` requires a D at either endpoint. The exact binomial intervals in the output assume independent rows. Resampling whole page faces 20,000 times gives 58–83% for all 48 rows, a descriptive range based on only 12 faces. The linear adjustment separately regresses each of the two contrast differences on an intercept and both background differences before correlating residuals.

The offset check uses the previous and following aligned words' existing density measurements. It requires an adjacent index on both sides on the same row with alignment cost at most 0.25 and all local measurements available. It is a physical placement check, separate from the ordinary-space test. It subtracts per-page averages for each feature on the eligible sample and omits faces with fewer than two observations. The neighbor ink measurements use a different region and estimator. Their correlations cannot measure time elapsed.

## Reproduction

Run from the project root with Python, NumPy, SciPy and Pillow installed, using the existing project data. The four recorded annotation files are inputs. Running these scripts reproduces the tables from the judgments, without simulating a new observer.

```text
python -B plumes/sample.py
python -B plumes/verify.py
python -B plumes/shade.py
python -B plumes/audit.py
```

Open [inspect.html](inspect.html) in a browser. Keep it beside the generated catalog and the project scan folder. The optional `node plumes/smoke.cjs` checks the reader with an installed Chrome and a resolvable Playwright package. It opens local files only.
