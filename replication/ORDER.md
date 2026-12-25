# Which part of the apparent memory survives?

**A line has its own mix of starts. Knowing that mix accounts for most of the striking alternations.** A small tendency to keep k or t together remains. For ch and sh, a strong left-to-right trend and the overall line mix are better supported than an instruction to repeat the last choice. This qualifies the [earlier two-choice interpretation](../sequences/FINDINGS.md).

## A stricter comparison

The earlier study showed that remembering the most recent member of each family helps a reader **who has not seen the rest of the line**. That reader could be estimating the local mixture. For instance, if a line has many sh forms, seeing one early on increases the odds of finding another even when no one is copying the last mark.

I now let the comparison see the entire line's counts of k, t, ch and sh after the [prefix edits](../vocabulary/FINDINGS.md). I also supply the exact positions of both families. In each comparison the letters within a family can trade places. This makes a stringent test of their order. It grants information that a real writer would still have to supply.

There are 572 four-word windows with alternating families, including overlaps. In 214 of them **both choices repeat exactly**. For 79 of the windows the result is already forced once the counts and family slots are given.

| What the comparison knows | Expected exact ABAB | Fraction reaching 214 |
|---|---:|---:|
| Ordinary adjacent transitions within each paragraph | 162.1 | 0 of 999 simulations |
| Each line's counts and family positions | 199.2 | 0.071 |
| Also position and spelling context | 200.2 | 0.080 |
| Also a tendency to repeat inside each family | 206.4 | 0.232 |

The first row comes from the [first experiment](../sequences/bursts.txt). The others use [4,999 new draws](reroll.txt). The comparisons preserve different information. Under the line counts alone we expect 353.7 repeats of k/t, versus 375 observed. We expect 326.0 of ch/sh, versus 325 observed. The overall ABAB excess under the new test also weakens in the other transcriptions, and when uncertain spaces are joined.

## Test the order of every mixed line

Patrick Feaster [described a progressive rise in ch relative to sh across the line](https://griffonagedotcom.wordpress.com/2021/08/18/rightward-and-downward-in-the-voynich-manuscript/). I accounted for this by fitting a model to every possible ordering of each family, conditional on the total count of each member. For example, a line with two k and one t has three possible orders. The context model uses first, second and final positions, fractional position in line, drawings, preceding y and presence of a prefix. The next model additionally rewards or penalizes matching successive members of a family, with separate weights for literal neighbors and pairs separated by other words. A drawing interrupts this repeat feature. Positions remain in the same line. The comparison keeps the spelling context fixed. It need not produce valid new words.

I fit the weights on the opposite 25 sheets. The test below excludes paragraph-opening lines. Positive gains mean the order became more predictable. The last column is a separate leave-one-sheet-out run. Intervals resample the sheets' held-out score differences with fitted coefficients fixed.

| Family | Lines containing both | Context gain over random order, bits per line | Extra repeat gain | Extra repeat gain leaving out one sheet at a time |
|---|---:|---:|---:|---:|
| k/t | 1,407 | 0.064 | +0.0114 | +0.0098 (0.0017 to 0.0177) |
| ch/sh | 1,070 | 0.116 | −0.0099 | +0.0002 (−0.0059 to 0.0073) |

The effect is small even for k/t. Dropping the first and last word of each line, or requiring different tails, leaves a positive estimate for k/t with intervals crossing zero. The two halves estimate substantially different adjacent ch/sh repeat weights. The direction of the sh position gradient is stable. This guards against interpreting every predictable sequence as deliberate step-by-step copying.

## Is anything carried across the line break?

Across 2,116 pairs of adjacent continuation lines, the last k/t above matched the first k/t below 1,263 times, versus 1,227 expected when reordering eligible rows within paragraphs. But if the first and last k/t above disagree, the last wins only 373/730 times. Reversing which row is treated as previous yields almost as many matches. For ch/sh the corresponding real and expected counts are 1,166 and 1,171. There is little directional evidence here. This differs from the [o/qo avoidance at the margin](../lines/FINDINGS.md).

## Comparisons with supplied generators

I took the first 34,367 tokens of each supplied output and put them in the same paragraph and line lengths as ZL. That restarts their lines at different places, so this comparison only addresses features surviving common reflow. The baseline for each row preserves that sample's own adjacent transitions and eligible slots. Variations in eligible vocabulary affect the counts. The d comparison asks how often a form starting a or da is written with d after the specified endings, excluding a standalone y.

| Sample | Literal four-start windows | ABAB observed | Expected | d after r/s | d after longer y |
|---|---:|---:|---:|---:|---:|
| Manuscript | 3,550 | 214 | 162.7 | 13% | 88% |
| Naibbe Pliny | 1,585 | 42 | 43.8 | 49% | 51% |
| Naibbe Caesar | 1,517 | 46 | 41.2 | 46% | 45% |
| Self-citation 1 | 1,227 | 36 | 36.0 | 26% | 30% |
| Self-citation 2 | 554 | 13 | 8.0 | 14% | 16% |
| Self-citation 3 | 1,523 | 44 | 37.6 | 25% | 30% |

The samples miss the combination of the sharp neighboring effect and the line-specific mixture. A generator with added position and spelling rules would be another experiment. The [earlier tests using supplied line boundaries](../junctions/FINDINGS.md) give a similar result for d. The generators' output does not decide whether the manuscript contains meaningful material.

## Reproduce

Use Python, NumPy and SciPy from the workspace root. Run [wraps.py](wraps.py) for [line break comparisons](wraps.txt), [lineorder.py](lineorder.py) for [exact choices](order.txt), [reroll.py](reroll.py) for [simulated alternations and sheet omissions](reroll.txt), and [controls_test.py](controls_test.py) for [the reflow comparison](controls_test.txt). See also the [input bundle](../data/raw/rt2026/README.md) and [Naibbe provenance](../data/raw/rt2026/data__controls__naibbe__PROVENANCE.md).
