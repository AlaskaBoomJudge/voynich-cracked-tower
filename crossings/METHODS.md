# Measuring alignment between lines

[Results](FINDINGS.md) · [Scan viewer](inspect.html) · [Data provenance and coordinate limitations](../interruptions/METHODS.md)

This is an exploratory analysis. The geometry, questions and subsequent checks were developed using this manuscript. The held-out tests refit coefficients only. Replication across transcriptions uses the same object and coordinate source. No reported interval accounts for the search over hypotheses.

## Material

[ZL3b](../data/raw/zl/ZL3b-n.txt) is the primary EVA reading. The [running-text reader](../changes/moves.py) uses fully readable P0 and P1 rows attributed to a single hand 1–5. It splits uncertain spaces in the main reading. The alternatives join uncertain spaces in ZL or use [IT2a](../replication/IT2a-n.txt) and [RF1b](../replication/RF1b-er.txt). [The transcription catalogue](https://www.voynich.nu/transcr.html) describes these sources. For the main test a pair of words stays within one uninterrupted stretch. A site is classed as second, inside, immediately before a break, or last on the line, using the reader's priority order. All spellings refer to that reader's normalized output.

The [word rectangles](../interruptions/boxes.json.gz) come from the Voynichese Project via [Rozanova and Temerev's archive](https://github.com/lrozanova/voynich-units/tree/956a7c4fc39981f4d116fa3f4edfccce6d065571). The inherited page alignment requires a run of at least four identical tokens. A matched rectangle must be at least six coordinate units in each dimension. The row above is the preceding numbered locus on the same face. Near illustrations and curving lines it can be a poor proxy for actual vertical adjacency.

## Three ways to locate the lower opening

Let s be the median rectangle width on that face. A potential downward stroke is placed 0.10s inside the left edge of an upper word starting with q or 0.12s inside the right edge of an upper word ending in y. A flag is set when the horizontal distance to the projected lower site is at most 0.12s. These are estimates from bounding boxes. They do not measure the bottom of the ink.

1. [Main test](prior.py) starts with the right edge of the preceding word, then adds 0.28s for an allowance of 0.10s for space plus 0.18s into the next word. There must be at least two matched words in the preceding row and a matched upper word over the site, allowing a 0.10s margin. Neither the lower target box nor a vertical distance cutoff is required. The alignment of the preceding word can still depend on nearby readings, and s uses widths from the entire face. There is no claim of a blind reading. [16,422 targets](contexts.csv) include [4,644 benches](prior_only.csv) on 198 faces for that subset.
2. [Actual-position test](overhead.py) starts 0.18s inside the lower target box. Require vertical separation of box centers between 0.15s and 1.8s for adjacent lines, plus the same upper word margin. Includes line starts and gives [4,983 benches](overhead.csv). [Tests by hand](by_hand.csv) and [row and lateral controls](overhead_tests.csv) use this version. Under the flag, 183 of 769 are marked, against 1,521 of 4,214 elsewhere. The matched odds ratio is 0.519 within the same page, position and spelling after ch or sh.
3. [Typical-gap test](position.py) requires matched previous and target words. Allow observed gaps between −0.10s and 0.50s. Estimate the gap using the median of at least five gaps before either bench on other lines of the same face. Require an uninterrupted run of upper words extending at least 0.25s beyond both the actual and estimated positions. [4,130 benches](estimated.csv) on 187 faces qualify. The estimated-site rates are 142/650 and 1,223/3,480. Compare [alternative projections](robustness.csv), [gap changes](movement.csv) and [substituted gaps](other_gaps.csv). The last test borrows other lines' actual gaps from the same opening class and requires at least three alternatives with coverage. Of 1,184 marked benches, 132 are flagged against 142.2 expected. The [horizontal scan](offsets.csv) keeps at least 0.65s margin for every tested shift and uses the actual position as center.

In the primary data, `j` counts from one within a transcription row, `prev` is the preceding word and `tail` drops the first two EVA characters. Use that tail as an ending only for benches. `q` refers to the following word, with −1 for no ordinary continuation. `hit` is a projection above. `upper_q` and `upper_y` may overlap. The optional [pitch check](pitch.csv) estimates separation from nearby word centers, leaving out the lower target and upper words over it. The three thirds give odds ratios of 0.48, 0.73 and 0.67 for a marked bench, with page and role held fixed. This gives no clear monotone gradient.

## Two different outcomes

**Any opening.** [neighbors.py](neighbors.py) compares plain ch with all other starts. The second model compares sh with all other starts, and the third counts both together. Tall means an initial k, p, t or f, optionally preceded by c. [context_tests.csv](context_tests.csv) matches face and position class, then optionally the exact preceding word. `same_row` instead matches face and line number. `prev_and_next_q` adds whether the following word starts q and requires an ordinary continuation. [placebos.csv](placebos.csv) repeats each offset and the unshifted test on their common eligible rows. Informative strata may differ even on those same rows.

**Marked given a bench.** [prior_tests.csv](prior_tests.csv) compares sh with ch, holding constant the same page, position class and remainder after the two letters in `word` mode. Mode `q` adds the next q flag. [twins.csv](twins.csv) also holds the preceding spelling constant and retains groups that vary in both opening and flag. It is a list of examples selected by outcome. Use [prior_uncertainty.csv](prior_uncertainty.csv) for the broader tests.

For a group of n words, m flagged and k of the specified kind, the expected count in the flagged set under random placement is mk/n. If a of that kind are flagged, the Mantel–Haenszel odds ratio is the sum of a(n−m−k+a)/n divided by the sum of (m−a)(k−a)/n. Groups constant in outcome or exposure add nothing to either sum. The [balance table](balance.csv) keeps all 666 groups varying in exposure, even when a particular outcome is fixed, to make the differences additive. For plain ch alone the 318 informative groups give 204 vs 150.18. Including the constant groups adds 23 to each side, giving 227 vs 173.18.

[allocation.py](allocation.py) and [prior.py](prior.py) use 20,000 draws of whole folded sheets with replacement for approximate 2.5th and 97.5th percentiles. Counts, odds and score gains have separate intervals. Columns `z`, `cluster` and `tail_p` are diagnostics. The hypergeometric tail assumes independent groups and ignores spatial dependence, so the interpretation relies on sheet resampling. Very small subsets give unstable or unbounded intervals.

## More specific controls

[edges.py](edges.py) considers positions with exactly one nearby upper start for the q test, or end for the y test. It excludes a simultaneous prediction of the other type. The controls include other starts or ends in the same band. `bin` divides the signed ±0.12s range into four bands of width 0.06s. [edges.csv](edges.csv) keeps position-class, sub-band and preceding-word matches separate.

[pairs.py](pairs.py) compares aligned upper qo and o words after stripping one initial q, with a minimum remainder length of two. The y comparison removes one final y and excludes doubled final y. [upper_pairs.csv](upper_pairs.csv) includes all page, lower role and upper remainder groups with both variants. [upper_tests.csv](upper_tests.csv) counts only informative groups. The 217 q/o positions in 76 groups include 121 positions in 37 groups varying in lower ch. [low.csv](low.csv) compares plain ch with several short-looking alternative starts. `two` requires two initial characters from aeoinry for alternatives. `all_low` requires every character after ch, or every character of an alternative, to come from that set. This is approximate typography.

## Conditional prediction

[allocation.py](allocation.py) gives each group its observed total of ch, then weights each possible placement by exp(b × number of flagged ch). [forecast.py](forecast.py) gives the marked total instead, holding fixed the face, spelling remainder, and roles of this and the next word. An ordinary continuation is required. It weights each marked location by exp(b₁ × next cue + b₂ × upper flag), where the next cue is +1 for q, −1 for l or r, and zero otherwise. Both procedures sum over all legal placements with their multiplicities. They optimize conditional log likelihood with a penalty of half the squared coefficient norm using the other hands. Scores are summed held-out log probability differences in bits. The resampling ranges use fixed fitted scores. These are conditional allocation tasks and do not forecast the total number of occurrences.

[Plain ch forecast](ch_predictions.csv) · [Plume forecast](prediction.csv) · [Fitted multipliers](weights.csv) · [Line pairs](line_pairs.csv). The last table uses the first eligible contrasting pair per line and the simpler next-q vote. Positive votes favor the observed sh. There are 74 such ZL lines.

## Search for a later stroke

[register.py](register.py) uses local contrast and cross-correlation followed by a small correction to horizontal and vertical scale and translation, giving [approximate locations](maps.csv) on 176 Yale scan files. These transforms serve only to find visual windows. All statistical tests use the original word coordinates.

[search.py](search.py) selects from 23,760 word pairs in [the existing measurements](../interruptions/measured.csv). Of 3,218 with sh somewhere in the first word, 2,886 have a scan. Criteria overlap. The first word ends in sh (13), has exactly one character after sh with a gap at most 0.10s (121), precedes a word beginning p, f, cp or cf (63), or begins sh with at most 0.55s between word starts (9). The union is [190 windows](search.csv). The initial window is 258 × 106 pixels starting at x2 − 150 and y − 63. The viewer also allows a wider view.

[First-pass codes](first_pass.txt) follow ascending search IDs with whitespace ignored. V means no persuasive reach to the plume in this view (142), A means faint or ambiguous and checked again at larger scale (24), X means poorly located or unusable (24). These are subjective screening notes. A and V do not certify an unobstructed glyph. No image result here establishes relative stroke order.

## Reproduce from the project root

Python with the project's existing NumPy, SciPy and Pillow is sufficient. The prepared coordinates, transcriptions and photographs already exist locally. The first two commands rebuild the photo coordinates and candidate list. Preserve search ID order when using the existing manual codes.

```powershell
python -B crossings/register.py
python -B crossings/search.py
python -B crossings/overhead.py
python -B crossings/position.py
python -B crossings/prior.py
python -B crossings/neighbors.py
python -B crossings/allocation.py
python -B crossings/forecast.py
python -B crossings/edges.py
python -B crossings/pairs.py
python -B crossings/audit.py
```

[audit.py](audit.py) can run on its own against the saved CSV files. It independently reconstructs the key matched counts and writes the local scan index for [inspect.html](inspect.html).
