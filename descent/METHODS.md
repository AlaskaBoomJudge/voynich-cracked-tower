# How the measurements were made

[Findings](FINDINGS.md) · [Photographs](inspect.html) · [Design recorded before joining the length estimates to the lower readings](DESIGN.md)

## Data and scope

The observation is a word position or an aligned pair of word positions. The [earlier study](../crossings/METHODS.md) defines the running-text sample, allowable within-line transitions, normalized spellings, hand assignments, position classes and geometry. This analysis starts with [that study's contexts](../crossings/contexts.csv) and reuses its registration of the [Yale MS 408 photographs](https://collections.library.yale.edu/catalog/2002046). The images in [beinecke_half](../data/raw/beinecke_half) are 1,400 pixels wide. Pixel values here refer to those copies. No conversion to physical length was attempted.

The main text comes from [ZL3b](../data/raw/zl/ZL3b-n.txt) with uncertain spaces split. Word boxes derive from the Voynichese Project through [Rozanova and Temerev's archive](https://github.com/lrozanova/voynich-units/tree/956a7c4fc39981f4d116fa3f4edfccce6d065571). See [coordinate provenance](../interruptions/METHODS.md). The numbered locus immediately above can be a poor proxy for actual adjacency near diagrams or curved rows. The present tests omit unsupported positions. Hand and section are confounded. A face identifier refers to one side of a folio. An identifier like f34v.3.4 means face f34v, line 3, word 4 of that reading.

## Position first

Let s be the median annotated word width on the face. For a lower word, estimate its opening at the right edge of the previous lower word plus 0.28s. This allows 0.10s for a space and 0.18s to reach the relevant part of the opening. The alternative uses the actual target left edge plus 0.18s. Both are approximations. Neither is a directly observed glyph position.

The candidate upper anchors are 0.10s inside a word's left edge for initial q and 0.12s inside the right edge for final y. For the opening test, keep projections within 0.12s of the anchor and within the upper box expanded by 0.10s. Analogous edges are used for other letters. [Links](links.csv) include off-center controls. [Locations](locations.csv) lists aligned links with traces before final quality exclusions, including initial y for checks. The primary sample selects near links with shape at least 0.65, only initial q and final y or l. A site can have more than one aligned edge.

For the [screen of upper letters](letters.csv) use a unique nearby edge per side, excluding competing q or y on the opposite side. Compare initial letters with o and final letters with n in corresponding four distance bands of width 0.06s, matching page and word position class. Groups with both exposure and outcome variation contribute to Mantel–Haenszel odds. Adjusted differences in percentages also include groups where only exposure varies. Sheet sign flips are enumerated for up to 14 nonzero contributions and simulated otherwise. Bonferroni adjustment is separate for 17 upper-letter and 30 lower-opening contrasts. This correction does not cover other analyses.

## Following a stroke

[Head fitting](heads.py) uses the upper word box, the upper reading and normalized correlations between local ink contrast and small analytic templates at different scales and skews. A distance penalty discourages far matches. The q head is triangular, y rounded, l a crossing. The reference point is near the bottom of the head. Automatic confidence is a shape score and carries no probability interpretation.

[Tracing](trace.py) follows local darker ridges down one scan row at a time, with a preference for a near-vertical q and a leftward curve for y and l. It compares foreground and flanks to suppress horizontal crossings. The main threshold is the larger of 4 contrast units or 14% of the head reference, with one missed row allowed after the first few rows. Maximum drops are 33, 30 and 21 px respectively for q, y and l. The other variants relax the cutoff to 9%, tighten it to 22%, or allow no skipped row. The output is vertical displacement. It does not measure the path traveled by the pen. The [alternative proxy](length_checks.csv) subtracts the fitted head height coordinate from the annotated word bottom.

### Review windows

I scored scan windows in shuffled order with the readings hidden, using a single visual review per pass. These are assistant ratings, with no independent second reviewer. I had already seen some example photos and aggregate results before subsequent passes. Crops can include fragments of nearby writing. Exact scan windows, instructions and judgments are available in the [viewer](inspect.html).

- [Pass 1](checks.csv) samples 300 q, 300 y and 150 l before quality filtering. The crop ends 18, 14 or 8 pixels below the reference point. R means reaches the bottom, S visibly short, X unclear letter or incorrect alignment and U uncertain. Among clear windows the main automatic cutoff agreed in 177/202, 126/176 and 76/105 respectively. The many reaching cases make raw agreement optimistic. See [sensitivity and specificity](accuracy.csv).
- [Pass 2](check2.csv) samples distinct upper word and letter combinations absent from pass 1. It requires a fitted head near the estimated row, row spacing of 25–43 pixels and the primary shape cutoff. The last visible row is the rounded local spacing minus 12 pixels below the reference. There were 494 clear windows and 405 agreements. For upper q, ch appeared below 56/140 reaching and 4/29 short cases. For y, the figures were 39/164 and 39/161. Matching page and letter gave a pooled difference of +8.5 points [−2.2, +18.0]. Further matching position class gave +13.4 [4.2, 21.1]. The result depends on sparse groups. [Counts](second_counts.csv) · [Models](second_tests.csv)
- [Pass 3](contact.csv) reuses all 440 primary q cases at 22 pixels. C marks possible contact with other ink. This check was added after seeing the conflict between automatic traces and word bottoms. The clear-only continuous association is especially vulnerable to selection on the lower writing.

The [1,800-window index](catalog.js) covers 1,390 distinct upper word and letter combinations. Repeated views are diagnostic. They do not count as fresh evidence. Review order and scores are stored in [ratings.txt](ratings.txt), [second.txt](second.txt) and [contact.txt](contact.txt). Keep them paired with the corresponding ordered windows.

## Spacing and interior letters

[Local row spacing](rows.py) uses a robust fit of two parallel lines to neighboring box centers, omitting the target and centers within 0.38s of the estimated opening. It requires four or more centers, a plausible slope, fitted pitch 18–80 px and median residual at most 9 px. In the photograph, estimate pairs of local darkness peaks using [six strips](spacing.py) spanning −1.82s to −0.50s and +0.98s to +2.30s. Take the median separation over at least two successful strips. This avoids reading the center of the test site. Long words or slant can still affect the side strips. The separate [clearance analysis](clearance.py) excludes both target boxes in fitting the lines. Row comparisons use the above gap, the gap immediately below and the one between the two rows above, restricted to common support for each comparison.

The [offset scan](scan.csv) moves the projected opening horizontally in steps of 0.05s. The same position set is used across a profile. Require an annotated upper word within 0.14s at each 0.10s grid point from −0.30s through +0.70s. Interpret only this central interval. Output beyond it is retained for diagnostics. A hit puts a q or y anchor within 0.12s of the current point. [Prefix sites](prefix_sites.csv) use offsets +0.20s for o, +0.40s for qo and +0.30s for ch or sh. A tall form matches the regular expression `^c?[ktpf]` on the remainder. The cursor is anchored to the previous word for the primary comparison. The prefix itself is known, so this is conditional prediction. [Shift tests](shift_tests.csv) resample the same sheets jointly for both prefixes and both offsets.

For the [sideways movement check](slide.py), restrict the measured gap to −0.05s through +0.40s and compare a single q or y within 0.20s left of the predicted position with one on the right, excluding exact centers. Compare o and n controls only when no such q or y falls there. The outcome is the actual interword gap divided by s. Measurements share the preceding right edge, and grouping on whether a tall letter occurs can induce selection effects. Geometry and box quantization limit interpretation.

## Inference and prediction

The main estimators remove group means from exposure and outcome and fit a common slope. For a binary exposure this weights each group by its size times its exposure variance. The outcome is a percentage of positions, with continuous spacing or drop scaled per 5 px. Columns n and used distinguish all eligible sites from sites with variation in the predictor inside a group. For odds-ratio tables, n instead counts positions with both factors varying. Group definitions appear in the match column. Position class distinguishes second, inside, before a break and line end according to the existing reader. Row type uses the role of the first word of that line.

The approximate 95% intervals use percentile resampling of physical sheets, keeping contributions from the same sheet together. Most main slopes use 6,000 draws, the offset profiles 3,000 and the paired contrasts between offsets 10,000. Small numbers of contributing sheets, uncertain readings, adaptive tests and the choice of cutoffs limit precision. Leave-one-sheet extremes are recorded for the main slopes. These are associations in a single manuscript.

For [opening pairs](pairs.csv) and [interior pairs](inside.csv), take the first of each spelling class within face, word role, prefix where relevant, and remainder. Spacing is not used to choose which instance comes first. Each comparison uses its own set of pairs. Groups with an absolute spacing difference of at least 5 pixels are an exploratory subset. [Cross-hand prediction](transfer.csv) fits paired logistic models on other hands. A model using next q versus l or r and the upper alignment picked the marked bench in 169.5/276 pairs with half credit for ties. Including the gap above gave 183/276, a gain of 12.0 bits [−2.3, 26.6]. This is a modest uncertain improvement. It presupposes the two candidate spellings and geometry.

## Reproduction

Run from the project root with Python, NumPy, Pillow and SciPy and the existing upstream files, including the registered scans and [contexts](../crossings/contexts.csv). For a quick verification, run `python -B descent/audit.py`. It independently recomputes the main coefficients from grouped sums, checks label alignment and writes the offline viewer index. To rebuild the analysis in PowerShell, use the saved judgments with the same inputs and script versions.

```powershell
$steps = 'locate','heads','windows','trace','validation','reach','letters','spacing','clearance','rows','rowtests','paired','transfer','floor','review','inside','shift','effects','checks_extra','threshold','contacts','slide','audit'
foreach ($step in $steps) {
    python -B "descent/$step.py"
    if ($LASTEXITCODE -ne 0) { throw "Failed at $step" }
}
```

Running the full sequence replaces the derived tables. A changed registration, input text, crop definition or sample order requires a fresh visual review. The optional pilot uses `python -B descent/heads.py --pilot`. Open [inspect.html](inspect.html) directly with the catalog and the original project directories in place.
