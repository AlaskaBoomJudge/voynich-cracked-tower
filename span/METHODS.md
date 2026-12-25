# Testing the first mark against the next word

[Findings](FINDINGS.md) · [Original transition definitions](../restrictions/METHODS.md) · [Page coordinates and image alignment](../interruptions/METHODS.md)

## Material

The scripts reuse the [project's running-text reader](../changes/moves.py). ZL3b with uncertain spaces split is the primary reading. ZL joined, IT2a and RF1b describe the same manuscript. They test transcription sensitivity. The hand labels, role priorities and folded-sheet split are unchanged. A location like `f103v.19#2` counts from the beginning of the transcription row, including words before a drawing.

There are 32,127 tokens in fully readable, attributed P0 and P1 rows. Of 27,683 ordinary spaces, 7,244 have a preceding token beginning with the literal EVA string `ch` or `sh`. These are the source words. An ordinary space stays inside one uninterrupted stretch. The target is the next word, except where an offset or interruption is explicit. `ch`, `sh`, covered tall forms such as `ckh` and runs of `e` or `i` are each one unit. The fixed reduction used in the previous study removes selected initial spellings and some terminal `y` marks. Its output is called the core. Only the special `qok/lk` comparison treats `l` as a candidate alternative to `qo`.

Prior work includes [Patrick Feaster's 2020 opening-to-opening counts](https://griffonagedotcom.wordpress.com/2020/08/24/ruminations-on-the-voynich-manuscript/) and [Smith and Ponzi's analysis of adjacent word edges](https://agnosticvoynich.wordpress.com/2019/06/04/new-article-glyph-combinations-across-word-breaks-in-the-voynich-manuscript/). I found the raw `sh` pattern while studying length, then checked the literature. All subsequent contrasts are exploratory. I examined multiple openings, suffixes, distances and subgroups. An apparent dip at offset +5, for example, occurs among many opportunities and is weak in the sheet check. Holding out hands tests fitted predictions. It does not provide an independent discovery corpus.

## Physical span

[material.py](material.py) uses the [cached word rectangles](../interruptions/boxes.json.gz) from the Voynichese Project in [Rozanova and Temerev's archived data](https://github.com/lrozanova/voynich-units/tree/956a7c4fc39981f4d116fa3f4edfccce6d065571). It aligns exact token blocks independently by page, with the same coordinate checks as the [earlier reader](../interruptions/coordinates.py). The primary sample requires both words in successive boxes, positive sizes, forward horizontal order and vertical centers within 1.5 page-median word widths. The source span is its horizontal box width divided by that page's median word width. The gap starts at its right edge. The right-hand shape can change the measured gap. Gap size never enters the predictive models.

- `pair` includes the 22,035 contacts matching those conditions. `strict` additionally requires at least four consecutive exact matches in the block and a gap from −0.1 up to, but excluding, 0.5 median widths.
- `any` only requires the source to have a valid box. `left` requires two preceding words of the same row to align consecutively and does not require an exact target. Sequence alignment itself still uses the full page.
- `image` uses [the earlier image segmentation](../results/ink/aligned.json), ZL joined, uninterrupted rows, consecutive indices, exact readings and both fit errors at most 0.25. It covers only 15 pages. Just 19 observations remain in informative groups after exact word and role matching for `s/l/r`. It supplies little independent precision.

[widths.py](widths.py) centers the `q` indicator within groups and calculates the slope of physical span on it. A group with only one outcome contributes no information. The two displayed raw means among informative groups are descriptive. The slope weights groups by within-group variation and can differ from their raw difference.

The predictive models forecast a literal next `q` with logistic regression and a unit quadratic penalty. The base uses the source's last character, both roles and the interaction of the last character with target role. The `start` study also supplies the exact source spelling after removing `ch/sh`. The `slr` study restricts the source ending and the `first` term distinguishes `ch/sh/other`. Count is categorical, capped at seven. Width is a piecewise linear function with bends every quarter median width from 0.5 through 1.5, clipped to 0.12–2.5. The hand test fits four hands and evaluates the fifth. The two-way sheet test adds the hand and the section/variety/hand group. Loss is negative log base two probability. Positive gains mean the extension assigned more probability to the observed outcomes.

## Exact comparisons

[direction.py](direction.py) matches page, source remainder after `ch/sh`, source role and target role. In the shared-window comparison, both the anchors and those matching keys are identical at offsets −2, −1, +1 and +2. The role used is always that of the immediate successor. The source must have two words on either side within a stretch. The free windows use each offset's available rows and its own target role. Across wraps or marked gaps the same-page version is extremely sparse, so the table also reports pooling within a hand. The width control adds the exact recorded box width on that page.

For each group let `N` count contacts, `S` count `sh` sources, `Q` count the target outcome and `a` count both. An informative group has variation in both indicators. Its expected joint count is `SQ/N` and the conditional variance is `SQ(N−S)(N−Q)/(N²(N−1))`. Sum these over informative groups. The Mantel–Haenszel odds ratio divides the sum of `a(N−S−Q+a)/N` by the sum of `(S−a)(Q−a)/N`. A blank ratio has a zero denominator. The `difference` column uses within-group centered regression on the informative groups only. Selection for both outcomes can inflate that difference compared with a population risk difference.

[families.py](families.py) separates a tall core start `k/t/p/f`, a particular core start and the choice of written prefix. For example `q|k` compares `qok` against all other written starts for a core beginning in `k`. The more restrictive `q|ok` compares `qok` and `ok` alone. `same_hand` matches the current remainder and the next core within a hand, replacing the role controls. `same_page` adds a page restriction. For `o` comparisons the target key strips only initial `q`. [switches.py](switches.py) tests `l` and `r` starts separately and together, including after excluding every `q` target. `paragraph` adds whether the source row opens a paragraph. `progress` adds a quarter of the row based on token position. `body_page` requires the same page and the same two bodies. [twins.csv](twins.csv) lists all nine ZL contrasts in seven groups. Three of them reuse one occurrence on f111v.

## Two openings on one row

[rows.py](rows.py) enumerates pairs in ascending source position. The words must have identical remainders, one `ch` and one `sh`. Their successors must differ in `q` status. The two pairs cannot share a token. Individual contacts never cross a drawing. Two contacts on one row can lie on opposite sides of one. The first lexicographic pair is kept for each of the 60 eligible lines. Requiring both on a single stretch gives 39/57. Exactly one eligible contrast on a line gives 34/50. The 70 unfiltered comparisons may share words across comparisons. The two-choice reference rate of 50% assumes exchangeability of openings. The Fisher check treats rows as independent and is only a nominal diagnostic.

For the position model use distinct rows, match the two roles, page and remainder, and require different openings without selecting the following `q` pattern. The weight is one over the number of source occurrences in that group. Position features use row fraction, capped positions from both ends, and selected edge indicators. Prior context adds whether the preceding word starts `q`, its grouped length and selected endings. Predict which member is `sh` from the difference of features by conditional logistic regression, with no intercept and a unit penalty. Adding next `q` gained 15.04 weighted bits, with a sheet interval of 6.93 to 23.98. Adding it after the next tall-core flag gained 6.37, with a range of 0.42 to 12.47. Alternate readings weaken the latter comparison.

## Generative check

[placement.py](placement.py) fits the placement of `S` marks among `N` candidate positions within each page, remainder and pair of roles. Candidate slots fall into three categories by next initial, `q`, `l/r` and other. For an allocation of `j` marks to `q` and `k` marks to `l/r`, multiply the three binomial coefficients for the number of possible subsets by `exp(bj + ck)`. Sum over the feasible counts for the normalizer. Fit by conditional likelihood with a unit quadratic penalty, withholding each hand. The single-parameter model sets `c = −b`. Competitors are uniform, `q` alone, `l/r` alone and two separately fitted coefficients. Groups without a possible change in counts add zero to the comparison.

The benchmark draws 32 full samples in `parts` mode from the existing [offline generator](../persistence/machine.js) trained on opposite sheet halves for Hands 1–3. No manuscript words are supplied to it. Exchange positions of `ch/sh` within each generated job, requiring identical remainders and both roles. Pooling across pages of that job gives rare words more opportunities to move. Sample counts from the distribution above then choose positions uniformly within classes. The procedure preserves the word multiset and every `q` location. It uses knowledge of the following word and the generated inventory. This diagnostic tests whether the observed association can arise under another order of construction.

Scores in the generator table pool successes and opportunities over the 32 runs. The reported frequency contrasts are differences between the pooled conditional proportions. Intervals elsewhere resample complete physical sheets with replacement and keep fitted scores fixed. Matched counts spanning sheets keep the observed centering fixed. With one or two sheets an interval has little practical meaning.

## Reproduction

From the project root, run with the project's Python, NumPy, SciPy, Node.js, the local transcriptions, the box cache, and the existing [model jobs](../persistence/jobs.json).

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
foreach ($study in 'material','widths','direction','families','rows','switches','placement','verify') {
    python -B "span/$study.py"
    if ($LASTEXITCODE -ne 0) { throw "Failed $study" }
}
```

The scripts regenerate the CSVs. The included text logs are snapshots of console summaries. [verify.py](verify.py) checks the source alignments, selected lines, offsets, examples, conditional allocation and generator comparisons.
