# Methods and data for Across the drawing

[Return to the findings](FINDINGS.md) · [Inspect individual examples](viewer.html)

## What counts as a break

The primary data are [ZL3b](../data/raw/zl/ZL3b-n.txt), using P0 and P1 running text and the transcription’s literal `<->` markers. They represent an editor’s judgment of an interruption, usually at an illustration. They carry no timing information. The EVA symbols are readings of marks on a page. In this study a word is a transcribed token. The main convention splits at uncertain spaces. A sensitivity check joins them. The [shared reader](../replication/readers.py) also supports [IT2a](../replication/IT2a-n.txt) and [RF1b](../replication/RF1b-er.txt). RF inherits paragraph boundaries from ZL3b by locus. See the [transcription catalogue](https://www.voynich.nu/transcr.html).

Of 3,957 ZL3b rows, 3,341 have no interruption, 518 have one, 68 have two, 28 have three and two have four. There are 744 markers and 740 pairs with both neighboring words readable. Each experiment uses its own required subset. The other transcriptions describe the same object. They are sensitivity tests. Models use the existing 25 versus 25 sheet split, so the other side of a leaf and partner pages of a folded sheet remain in the same group. All analyses are exploratory. Features and tests were suggested by this manuscript. A held-out model tests transfer under those choices.

## Measuring the page

[Liudmila Rozanova and Alexander Temerev’s research archive](https://github.com/lrozanova/voynich-units/tree/956a7c4fc39981f4d116fa3f4edfccce6d065571) includes word coordinates from the Voynichese Project. Their [preprint on the units of Voynichese](https://arxiv.org/abs/2608.17096) discusses why the interpretation of separators and dependence between edge glyphs needs testing. The measurements and comparisons here were computed afresh. The archive’s third-party data retain their original terms. The page images are the existing local Beinecke scans.

[coordinates.py](coordinates.py) reads the JSON data arrays in the archive’s `voynichese_boxes` directory and stores only word readings and rectangles. It never executes downloaded source. The small local [cache](boxes.json.gz) covers 37,464 entries on 223 pages. The SHA-256 digest of its uncompressed JSON is `270141790d16151199af5ee1bf532c7a1e1a25ba48204b774ddd154de170d39c`. The source revision is pinned in the script. If the cache is absent the script retrieves the archive, requiring curl and network access.

Word sequences are aligned page by page using exact matching blocks. Both adjacent readings must match consecutive boxes in forward horizontal order. Both boxes must have positive dimensions and their vertical centers must differ by at most 1.5 page-median word widths. Of 584 marked contacts, 566 occur in exact runs of at least four words. This stronger subset gives similar broad results. Repeated text can still be misaligned. Uncertain readings and missing pages can affect which examples survive. Box positions are coarse. The gap is the difference between the two facing x coordinates divided by the page median of all word-box widths. In ordinary text, some rectangles overlap. The term “width” below always refers to relative horizontal distance in this coordinate system.

The project’s earlier [ink alignment](../results/ink/aligned.json) uses image segmentation and joined uncertain spaces. For the scan comparison I use only consecutive word indices with both alignment errors at most 0.25, exact readings and no interruption anywhere on that line. The widths use each page’s median aligned word width. This is a second measurement procedure on a smaller subset of the same manuscript. Its gaps have a different numerical scale and are truncated at the small end by the image segmentation.

## Does ordinary spacing show the same dependence?

For each held-out half I learned a table of the last grouped glyph of one word and the first of the next using ordinary contacts on the other sheets. The score in bits is the log base two ratio of the conditional start probability to the overall start probability, with 80 observations’ worth of shrinkage toward the latter. [The scoring code](../replication/breaks.py) includes the exact formula. For every width bin I subtract the expected score of randomly reassigned continuations **from the same page and bin**, using the exact shuffle expectation. Singletons are excluded. A high score means that ends and starts fit one another better than expected from the two separate frequencies. It is a predictive contrast, not a direct estimate of entropy.

| Unmarked space in median word widths | Scored contacts | Excess score per contact |
|---|---:|---:|
| Below 0.10 including touching or overlapping boxes | 8,939 | 0.537 bits |
| 0.10 to below 0.20 | 9,556 | 0.280 bits |
| 0.20 to below 0.30 | 4,078 | 0.152 bits |
| At least 0.30 | 540 | 0.063 bits |

The decline holds when uncertain spaces are joined and in both other readings. On the separate sample of 1,367 scan contacts, splitting the gaps into quarters gives **0.560, 0.511, 0.273 and 0.194 bits**, from tightest to widest. The corresponding scored counts are 339, 341, 342 and 341. A concrete example from the box data is the choice between `qo` and `o` after a word ending in `y` other than a freestanding `y`. The share with q drops from 1,029/1,224 at the tightest ordinary spaces to 36/168 in the widest group.

On 22,526 ordinary nonoverlapping gaps below half a word width, I removed additive effects for the exact left word, exact right word, line and position. The remaining correlation between distance and contact score was −0.109. Both sheet halves give negative results. On 1,340 similarly filtered contacts measured from the scans, it was −0.095. Conditioning additionally on the **exact pair of facing glyphs** leaves little additional distance signal in how often the two full words occur together on other sheets. The residual correlation is −0.014 in ZL3b and +0.001 with uncertain spaces joined. The latter comparison uses words of at least two grouped glyphs each and a separate smoothed pair-frequency score implemented in [deeper.py](deeper.py).

This leaves room for the mechanics of how strokes fit together, segmentation conventions and spelling choice to contribute at once. A glyph may itself make a measured space narrower. The curve does not establish that the writer saw a gap and then used its width to choose a glyph.

Among marked gaps the shortest bin below 0.5 has some remaining end-to-start association at +0.141 bits on 72 scored contacts. But measuring the difference below versus above one median word width gives +0.014 bits with a range of −0.047 to +0.074. The evidence for a rise in the restart prefix is clearer than the evidence for continued weakening of contact across already-wide interruptions.

[Ordinary spacing output](spacing.txt) · [Deeper spelling comparisons](deeper.txt) · [Marked and unmarked width bins](distance.txt) · [Coordinate checks](coordinates.txt)

## Statistical details

- **Swapping right halves.** For two consecutive rows, subtract the score for the two crossed joins from the score for the two real joins. The separate preferences for individual left and right words cancel. Rows must be in the same paragraph, have a single interruption and consist of readable words. Adjacent pairs can overlap. The disjoint check in [rejoin.txt](rejoin.txt) uses every other pair within each run. The [direct pairing test](pairing.py) also trains a separate regularized logistic model for each of three joins. Features are interactions of the facing glyphs, first and last two, outer glyphs, word lengths, reduced starts and reduced words. Swapping the right pieces reverses the signed feature vector. No intercept is fitted.
- **Order.** [orient.py](orient.py) requires only the first and last word of each fragment to be readable. A bare tall start means a literal initial k, t, p or f. The comparison models score signed feature differences under a two-fold sheet split. [countercuts.py](countercuts.py) fixes every word on its actual line and randomly exchanges break indices within groups 4,999 times. It requires fully readable lines and a group with more than one break position.
- **Repeated interruptions.** [multiple.py](multiple.py) uses the earlier conditional choice model trained on 490 single-break lines, predicting each half with the other half only. ESCW uses terminal and initial glyphs, their pairing, two-glyph endings and starts, outer glyphs, prefix class and grouped lengths. PL uses position, distance from the end, fractional position and adjacent lengths. No true break flags enter the test score. The top k spaces are selected given k recorded interruptions. Ties get proportional credit. [slide.py](slide.py) instead sums log scores over the legal shifts of the true pattern. These are ranking scores. The method does not assume that gaps are statistically independent. A location feature can help when the number of neighboring words at a margin differs from the interior.
- **Width and spelling.** [scaling.py](scaling.py) estimates linear probability slopes against log base two distance after subtracting within-page means. Each slope is an average trend over the observed range. It should not be extrapolated. The expanded model adds paragraph opening and ending, fractional position, multiple gaps and one-token pieces to either side. For the proxy it averages the available widths of directly adjacent single-gap rows in the same paragraph before taking logs. The correlation between log observed and proxy distance is 0.84 on 329 rows. [stock.py](stock.py) counts all eligible starts except word one or all eligible endings except the last word. Its full comparison controls for total words, eligible count and paragraph role within each page. Rows without any eligible word still enter. Its exact comparison conditions on each separate page and word count. A line having a single measured interruption and at least four readable words is required.
- **Progress across a row.** [progression.py](progression.py) compares every pair with one instance of each outcome, one on each side of a single break, on later paragraph lines. It fits logistic scores on uninterrupted lines of the opposite sheet half using first, second, last, penultimate and fractional positions. Predicting from whole-line versus restarted positions gives 0.861 versus 0.985 bits of loss for which member of 182 mixed ch/sh pairs is ch. Lower loss is better. For the 85 mixed r/l/s pairs with exactly one added y the losses are 0.715 versus 0.423. The latter difference’s 95% range touches zero. Multiple pairs can share words. The raw counts are comparisons, not independent trials.
- **Uncertainty.** Unless otherwise noted, ranges resample complete physical sheets with replacement, including their repeated examples. Held-out scoring functions are treated as fixed. In the width regressions the within-page coefficients are refitted. Hand-level comparisons center within hand before resampling. Ordinary spacing regressions use approximate sheet-clustered standard errors. Small-sample ranges and exploratory permutation tests are descriptive. There is no correction for selecting hypotheses after examining the manuscript.

## Reproduction

From the project root with Python 3.12, NumPy and SciPy, run `python -B interruptions/verify.py` to audit the saved data. Run the following scripts with the same Python command, in order, to regenerate the data. The linked text files contain the console results. The scripts read the existing project’s shared research code and data. Use `OPENBLAS_NUM_THREADS=1` for the small sparse fits if the local BLAS runtime is slow.

| Task | Script | Output |
|---|---|---|
| Repeated breaks | [multiple.py](multiple.py), [slide.py](slide.py) | [Scores](multiple.txt), [shifts](slide.txt) |
| Coordinates | [coordinates.py](coordinates.py) | [Matched boxes](measured.csv) |
| Matching neighboring rows | [rejoin.py](rejoin.py), [pairing.py](pairing.py) | [Comparisons](rejoin.txt), [matched subset](pairing.txt) |
| Gap width | [distance.py](distance.py), [scaling.py](scaling.py), [stock.py](stock.py) | [Bins](distance.txt), [slopes](scaling.txt), [inventory](stock.txt) |
| Ordinary spaces | [spacing.py](spacing.py), [deeper.py](deeper.py) | [Scan check](spacing.txt), [deeper contacts](deeper.txt) |
| Whole row or fragment | [progression.py](progression.py) | [Position scores](progression.txt) |
| Fragment rule | [orient.py](orient.py), [countercuts.py](countercuts.py) | [Decisions](orient.csv), [shuffles](countercuts.txt) |
| Inspection and audit | [examples.py](examples.py), [verify.py](verify.py) | [Viewer](viewer.html), [audit](verify.txt) |

Open the viewer directly from its folder with [lines.js](lines.js) alongside it. The [optional browser test](check.cjs) uses Node, Playwright and headless Edge. It accepts a Playwright module path as its first argument. The viewer itself requires no server.
