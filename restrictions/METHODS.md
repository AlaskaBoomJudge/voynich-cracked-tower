# Methods for the transition tests

[Findings](FINDINGS.md) · [Previous word and edit definitions](../changes/METHODS.md) · [Line lab methods](../persistence/METHODS.md)

## Material and scope

The primary input is [ZL3b](../data/raw/zl/ZL3b-n.txt) with uncertain spaces split. I used [the project's reader](../changes/moves.py) and existing sheet, hand, section and Currier labels. IT2a, RF1b and joining uncertain spaces are sensitivity checks on the same manuscript. There was no new paleographic assignment. The bundled page images in the findings are inspection aids. The counts are from the transcriptions.

I kept fully legible paragraph rows P0 and P1 with known hands. The 32,127 tokens give 27,683 ordinary adjacent pairs and 23,424 triples, each within one uninterrupted stretch. A marked gap, row wrap or excluded row ends a stretch. The 50 physical sheets in these rows separate into 27, 11, 8, 2 and 2 for Hands 1–5. A location such as `f46r.4#2` denotes word 2 of transcription locus 4 on f46r, counting through any gap. Position classes distinguish paragraph and other line starts, resumptions, stops before gaps, endings, second words and remaining interior words.

Length counts grouped EVA units, including `ch`, `sh`, covered tall forms such as `ckh` and runs of `e` or `i` as units. Literal features use the transcribed spelling. For the reduced form I used the earlier fixed convention. Remove one initial `d` from `da`, `qo/o/y` before `k/t/p/f`, `q` from remaining `qo`, or `d/s/y` before `ch/sh`. Also remove final `y` following `l/r/s`. All operations are hypotheses about structure.

## Rare combinations

[atlas.py](atlas.py) explored 22 feature combinations, including raw and reduced forms, before I focused on some striking absences. [scan.csv](scan.csv) contains this initial screen. It retains at most 90 common categories per side and reports cells with at least three expected and variance above 0.05. The scan and individual probability tails are exploratory. No family-wide error threshold was used. Holding out a hand protects the estimated rule list for that test. It does not undo exploratory choices of features, contrasts and cutoffs.

Within each page and target position class, let `N` be the number of joins. If `m` have ending A and `k` have opening B, independent reassignment of the right side expects `mk/N` occurrences with hypergeometric variance `mk(N−m)(N−k)/(N²(N−1))`. A singleton group contributes zero variance. Add expectations and variances over groups.

[shared.py](shared.py) selects combinations using only the other four hands. Expected count must reach 20, observed count must be at most a third of expected, and the shortfall must reach three conditional standard deviations. This selection is fixed before evaluating that hand. For the test, shuffle whole words within page and position class or shuffle the interior of each stretch while retaining the end words. The reference mean from permuting labels can differ from shuffling whole words. The latter keeps a word's two edges together. Monte Carlo lower tail is `(1 + number at or below observed)/(1 + trials)`, with 999 trials for primary and 199 for alternate readings. [checks.py](checks.py) separately matches page, position class and exact width or page and ordinal position.

The nine recurring end–start cells are `n→k/l/r`, `r→l/r/t`, `s→d/q` and `y→a`. Even these vary by hand. For example, Hand 4 has two `s→q` against 1.94 expected. For reduced last-to-first units the withheld Hand 4 has one rare join against 2.34 after within-stretch shuffling. No reduced opening-to-opening cell met the training cutoff in any fold.

## Short forms, spacing and q

[single.py](single.py) conditions on the prior final unit, page and next position class. A group is informative only when both singleton status and the next `q` flag vary. The wider search takes adjacent readable tokens from any row, keeping the paragraph and other material separate. See [outside.csv](outside.csv) for the raw readings. RF has `cheo,r.qokey` on f102v1.8, `cheea,l.qokaiin` on f107r.11 and `qokeo,l.qokal` on f111r.42. A comma marks uncertain separation.

[agreement.py](agreement.py) keeps a primary pair if both whole tokens match an adjacent pair in the same locus in each joined reading. It additionally requires identical concatenated row text on at least one side of that pair for alignment. This conservative filter also discards disagreements outside the relevant boundary. [attachments.py](attachments.py) tries attaching an isolated `s/l/r` to the word on either side, checking membership in the other four hands. Permuting the identities `s/l/r` within each page gives 267.9 expected right attachments against 289 observed out of 460 interior examples. Holding the following first unit fixed gives 289.9 expected, with only 35 tokens in groups of nonzero variance. Neither comparison resolves segmentation.

[lengths.py](lengths.py) restricts to prior `s/l/r` endings. Two-unit comparisons remove singletons. The suffix control matches the full two-unit ending of both short and longer predecessors. For predictive tests the base logistic regression has final unit, source and target role, and the interaction of final unit with target role. The extension adds a categorical length capped at four. Fits use a unit quadratic penalty and omit the test hand. The `o` subset compares `o…` with `qo…`, adding the next spelling without initial `q` and the unit following `o`. Width adds 30.9 bits over 2,813 such choices. Excluding singletons reduces this to 14.5 bits with a sheet resampling interval spanning zero. The all-joins prediction asks a broader question, since the next family is unknown.

Positive bits mean more probability assigned to the recorded outcomes on withheld material. Intervals in [length_validation.csv](length_validation.csv) and [sequences.csv](sequences.csv) resample physical sheets 4,999 times with replacement, holding fitted predictions fixed. These are descriptive intervals. Different folds share training data. Two sheets cannot support reliable estimates of variation between writers.

## Which k spelling?

[spelling.py](spelling.py) compares bare and prefixed starts after multi-unit words ending `l` versus `y`. Group by page, reduced target and target role, optionally adding exact prior length. Expected bare counts after `l` again use fixed margins. Hand 5 contributes three exact-length informative groups, six tokens, one observed against 1.5 expected. Hand 4 contributes none. The same-line list further requires the same row for both pairs but drops the length constraint. Excluding overlap prevents a target from doubling as the next predecessor.

[variety.py](variety.py) uses a conditional odds model for bare `k`. Given fixed margins, weight the hypergeometric probabilities by `odds^x`, where `x` counts bare starts after `l`. Fit a single odds ratio separately to Hands 1 and 2. The strict grouping here is page, reduced target and role, without predecessor length. Compare the two likelihoods on each remaining page. Positive scores favor Hand 2. The labels A and B and section S were used to summarize results afterward. The A evidence rests on one leaf, just six informative groups. A weak preference for Hand 1 can also mean an absence of the strong Hand 2 effect.

## Testing sequences of edits

The preliminary window shuffle in [scan.csv](scan.csv) has an important trap. In `A B B C` the same `B B` can supply both the incoming and outgoing repeat. This makes imaginary threefold repeats too easy. For example the initial page-and-middle-word calculation gives 8 literal repeated triples against 58.4. Do not interpret that as a prohibition.

[sequences.py](sequences.py) compares `A B C` and `D B F` on separate rows. Both middle tokens must have the same exact spelling, page and role. Exchange `C` and `F` to obtain `A B F` and `D B C`. Both incoming pairs and both outgoing pairs are unchanged as a collection. This is a local comparison. It does not create a fully shuffled manuscript. Each unordered pair gets weight `1/(group size − 1)` before dropping same-row pairs. Frequent middle words therefore contribute roughly in proportion to occurrences. The 9,251 eligible centers gave 16,956 comparisons with total weight 4,491.65. Literal repeat then repeat is 4.54 weighted occurrences against 4.58 exchanged. The largest missing combination of two specific nonidentity edits retaining an edge has exchanged weight only 2.0 in literal text and 2.15 after reduction.

The classifier uses two actual feature counts minus two exchanged counts for each pair of edits. Features describe retained side, extent, addition/deletion/substitution, sign of length change and length change capped at ±2. Fit penalized conditional logistic odds on four hands, then score the fifth without an intercept. A separate model uses equality of the two outer openings, remainders and complete forms, plus versions excluding equality to the middle. Ties give zero information. Accuracy refers to weighted non-ties. Average gain includes ties and compares to even odds. The default penalty is one, with sensitivity runs at 10, 100 and 1,000. At 1,000 the literal edit model gains 0.00051 bits per weighted comparison with interval −0.00008 to 0.00119. The reduced outside-match model gains 0.00275 with interval −0.00005 to 0.00575. This leaves room for small effects. [attachments.py](attachments.py) checks the apparent interior-change then left-addition zero against all locally readable P0/P1 triples.

## Generator and reproduction

[simulate.py](simulate.py) runs the existing JavaScript generator, with no supplied words, on its six original hand-by-sheet-half jobs for Hands 1–3. For each of 32 fixed seeds [short.py](short.py) also applies a left-to-right adjustment to the default output. In the other four hands estimate the chance of `q` after an `s/l/r` ending, overall and by prior width one or two, with `(hits+0.5)/(total+1)`. Keep `q` with probability equal to the width-specific rate divided by the overall rate, capped at one. Only `qo` spellings that preserve the reduced target when `q` is removed are eligible. Use a uniform random subset of eligible positions within each generated hand as a count-matched control. These are post-generation edits. They target the observed discrepancy and give no independent proof of how the manuscript was written.

From the project root in PowerShell, using the project's Python with NumPy and SciPy, Node.js and the existing [generator jobs](../persistence/jobs.json), run the following.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
foreach ($study in 'atlas','single','shared','checks','spelling','agreement','variety','attachments','lengths','sequences','simulate','short','verify') {
    python -B "restrictions/$study.py"
    if ($LASTEXITCODE -ne 0) { throw "Failed $study" }
}
```

The scripts write tables into this directory. The included text logs record the original console summaries. [verify.py](verify.py) rechecks the primary counts, held-out lists, cross-row restrictions, examples, model comparisons and local report links.
