# The line above predicts a word opening

[Inspect the scans](inspect.html) · [Methods and data](METHODS.md) · [Previous plume study](../plumes/FINDINGS.md) · [Research index](../START_HERE.md)

**A plain `ch` is unusually common directly below the likely path of a descending stroke in the previous line.** The striking part is what happens to the total number of words beginning with either version of this shape. That total rises. Simply dropping the little mark above `sh` would leave the total unchanged.

In EVA transcription, a pair of short shapes joined by a bar is often called a bench. The plain form is `ch` and the version with a plume is `sh`. The letters label what we see and carry no assumed sound. [Patrick Feaster illustrates the forms](https://griffonagedotcom.wordpress.com/2020/08/24/ruminations-on-the-voynich-manuscript/) and describes an association with a `q` in the **following** word. The new question here concerns a `q` **one row above**. The scans are from [Yale University Library, Beinecke MS 408](https://collections.library.yale.edu/catalog/2002046).

## Look at these two lines

On [f77r, lines 33 and 34](inspect.html#conflict), the lower line begins `qokaiin shedy chedy qolchedy`. Look at the two words ending in `edy`.

* The [earlier rule](../span/FINDINGS.md) favors a plume on the word just before `qolchedy`. That guess is wrong here.
* Follow the long stroke of the upper `q` down. It meets or nearly meets the left end of the second bench. The plume is on the first bench, farther left.

This is a useful exception, and a warning about the measurements. The mark falls within range using the lower word itself or a typical gap estimated from other lines. The simpler fixed distance used for the main counts misses this particular stroke. [Folio 76v](inspect.html#twins) gives a cleaner matched example, with `qol sheedy okeeedy` on line 13 and `qol cheedy otedy` on line 14. The upper `q` comes down just above the plain bar on line 14. On [f77r, line 11](inspect.html#exception) a plume still fits to the right of a descending stroke.

## What would a missing plume explain?

I used the **end of the preceding word** to estimate where the next opening would go. I flagged the spot if it lined up with the likely downward stroke of an initial `q` or a final `y` one numbered line above. This test can run without the lower target word's own rectangle. It estimates alignment, not actual ink contact.

Among [16,422 eligible positions](contexts.csv) on 199 folio faces, `ch` begins 603 of 2,267 words at flagged spots (26.6%) and 2,516 of 14,155 elsewhere (17.8%). For `sh` the rates are 8.3% and 9.4%. If we start by looking only at benches, that difference appears as a sizable fall in the share carrying a plume, from 34.7% to 23.8%. We would miss the larger increase in plain benches.

I then matched **the same preceding word, on the same folio face, in the same position class**. For instance, a word following `qol` inside a line competes with other inside words following `qol` on that face. There were 666 groups with both sorts of positions, 2,476 words in total. I kept the actual mix of openings in each group and asked how many of each would fall in the 814 flagged positions by chance.

| Opening | Observed | Expected | Difference | Approximate 95% range for difference |
|---|---:|---:|---:|---:|
| Plain `ch` | 227 | 173.2 | +53.8 | +26.9 to +85.4 |
| Marked `sh` | 71 | 77.3 | −6.3 | −18.3 to +5.8 |
| **Either bench** | **298** | **250.5** | **+47.5** | **+19.5 to +81.4** |
| Tall openings | 32 | 40.5 | −8.5 | −17.2 to +0.1 |
| All other openings | 484 | 523.0 | −39.0 | −74.2 to −9.9 |

The bold row combines the first two. [Ranges resample whole sheets](balance.csv). The matched odds of a plain `ch` were **1.99 times** as high at flagged spots, with an approximate range of 1.56 to 2.52. Most flagged positions still had other openings.

The increase in plain benches is much larger than the estimated loss of marked benches. A writer sometimes withholding the plume, or a reader missing it where strokes touch, could still contribute. Either mechanism operating alone on a fixed set of benches would have trouble explaining the surplus of **both forms combined**.

## What changes when we move the test?

I kept the same preceding word and compared the real projection with four alternatives. Each row below uses positions where both projections could be evaluated. A ratio of 1 means no association with a plain `ch`.

| Alternative | Directly above | Alternative position |
|---|---:|---:|
| Half a typical word to the left | 1.98 | 1.22 |
| Half a typical word to the right | 2.21 | 0.91 |
| Two rows up | 1.99 | 1.17 |
| One row down | 2.32 | 1.04 |

[Offset tests](placebos.csv) · [Alternate readings](context_tests.csv)

The association is local. Three further checks help narrow the interpretation.

1. **Hold the upper word edge in roughly the same place.** When a beginning is already overhead, a `q` gives 3.43 times the matched odds of a lower plain `ch` compared with an `o`. At an ending, the ratio for `y` versus `n` is 2.43. These comparisons match the page, position class and a narrow horizontal band. They answer a different question from matching the previous lower word. [Edge tests](edges.csv)
2. **Hold the rest of the upper spelling fixed.** For pairs like `qotedy` and `otedy` on the same page with the same lower position class, 37 of 118 lower words begin `ch` under `qo…`, against 16 of 99 under the corresponding `o…`. The matched odds ratio is 2.66. Only 14 sheets contribute informative groups, with a wide resampling range of 0.95 to 6.69. The result is suggestive. The analogous terminal `y` test has too few pairs. See all three occurrences on f43v, [with q](inspect.html#prefix), [without q](inspect.html#without) and [another without q](inspect.html#another). [All paired locations](upper_pairs.csv)
3. **Remove obvious tall competitors.** Comparing `ch` with openings whose first two EVA characters come from `a e i n o r y`, the association remains after matching page and position class (odds ratio 1.96). This is a crude proxy for height. Restricting further to identical preceding words leaves just 88 informative positions. [Lower-shape checks](low.csv)

## Does this transfer across writers?

The labels refer to [attributed scribal hands](https://ceur-ws.org/Vol-3313/keynote2.pdf). For each hand I learned the strength of the association from the others, then asked where to place a known total of plain benches within matched groups in the omitted hand. A positive gain means that the model assigned more probability to the observed placement than uniform allocation did.

| Omitted hand | Informative groups | Gain in bits |
|---|---:|---:|
| 1 | 29 | +1.53 |
| 2 | 131 | +14.36 |
| 3 | 157 | +8.99 |
| 4 | 0 | Unavailable |
| 5 | 1 | +0.66 |

[Conditional prediction results](ch_predictions.csv). The total is 25.54 bits over 1,361 positions. Hands 2 and 3 supply most of the evidence. The data cannot establish a shared rule in all five hands. The same test of association with the preceding word held fixed gives odds ratios of 2.10, 1.90 and 2.03 under three [alternate readings](context_tests.csv) of this same manuscript.

A harder task asks which bench carries the plume **once the rest of the spelling is known**. At 4,644 benches, matching page, position and remainder gives an odds ratio of 0.58 for `sh` under a projected stroke. With the next word's `q` status also held fixed, it is 0.62. In a separate subset using the usual gap on other lines, the upper clue adds 8.86 bits to our next-word model on 983 positions, of which 7.74 come from Hand 2. Using the actual word position instead gives a smaller, uncertain gain. In the [seven same-line comparisons](line_pairs.csv) where the upper cue and the next `q` disagree, the split is only four to three. There is no demonstrated rule about which cue wins.

## What about stroke order?

I screened [190 candidate windows on 106 folio faces](search.csv) for a plume crossing a stroke belonging to the following word. [Folio 8r](inspect.html#26) shows how a long flourish can reach back across a space without establishing a crossing. Twenty-four windows were poorly aligned or unusable. The others yielded no convincing example that establishes a later return to the plume. [A visible gap](../plumes/FINDINGS.md) still tells us little about the timing of that stroke.

Nor is there much evidence that the writer simply nudged a word sideways at the last space. Among 1,365 marked openings, using actual gaps instead of typical gaps takes 42 out of the projected path and puts 45 into it. Earlier spacing decisions, differences in the strokes themselves and planning during copying remain possible.

## A working model

The simplest model worth testing now gives the writer a choice of several word openings. **When a descending stroke is already in the way, give a plain bench extra weight.** Keep the following-word preference as a separate, weaker clue about whether a bench carries a plume. Such a choice could be made by eye. The counts cannot tell us whether the writer chose another word, another written form of a word, or a different place to put it.

The most useful next measurement is how far each upper stroke actually descends. Have one reader measure upper strokes with the lower line hidden and another classify lower openings with the upper line hidden. Compare short and long strokes in otherwise similar positions. A stronger effect for strokes that physically reach the writing zone would support an explanation based on available space. An equally strong effect for strokes ending well above it would shift attention to repeated arrangements of text or how the positions were recorded.
