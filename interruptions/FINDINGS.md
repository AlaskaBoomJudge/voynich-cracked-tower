# Across the drawing

**Spelling can tell us which fragment goes on the left. It barely helps us choose which of two neighboring rows supplies its continuation.** That distinction puts a useful constraint on any proposed method for writing Voynichese.

[Inspect 516 recorded lines alongside the available scans](viewer.html) · [Methods, sources and reproduction](METHODS.md) · [Earlier work](../START_HERE.md)

[Do the writers share a way of restarting?](HANDS.md) A model trained on Hand 1 located 43 of 103 hidden interruptions in Hand 2, against 13.4 expected by chance. The effect transfers in reverse as well.

## A rule to try by hand

Take two pieces from a single interrupted line. Keep the word order inside each piece.

1. Add one point to a piece if it begins with `qo` or a bare `k`, `t`, `p` or `f`.
2. Subtract one if its last word ends in `m` or `g`.
3. Put the higher score on the left. Abstain on ties.

For instance, [f8r, locus 4](../data/raw/beinecke_half/f8r.jpg) passes across the stem just below the flat green shape. The reading in ZL3b is

> **qotor** chor chor sheey  │  dchol shesed chof chy **dam**

The four-word piece scores +1 for `qo`. The five-word piece scores −1 for the ending of `dam`. Length alone would reverse them. The estimated gap is 0.81 of that page’s median word width. Notice the `d` before `ch` where the writing resumes.

The rule gives a wrong answer on [f1v, locus 4](../data/raw/beinecke_half/f1v.jpg). The left piece ends in `dam` and the right piece ends in `chokody`. A final `m` can occur at a drawing, especially a wide one. The measured gap here is 2.69 median word widths.

| Sample | Correct | Wrong | Tied |
|---|---:|---:|---:|
| ZL3b, later lines of paragraphs | 172 | 16 | 236 |
| Among those, equal numbers of words in both pieces | 20 | 2 | 24 |
| IT2a, later lines | 166 | 17 | 242 |
| RF1b, later lines | 170 | 16 | 239 |
| ZL3b, paragraph openings, kept separate | 69 | 0 | 12 |

**91.5% right when it decides, with decisions on 44.3% of the 424 later lines.** The sampled sheets give a descriptive 95% range of 87.1–95.3% for accuracy on decisions. I chose these cues after exploring this manuscript. This is a compact description of the evidence.

There is a strong layout bias. Simply putting the longer piece first gets 308 right, 70 wrong and 46 ties. Where length and spelling directly disagree, spelling wins 29 times and length wins 12. Applying the spelling rule first and using length for ties gives **345 right, 55 wrong and 24 unresolved**.

These results depend partly on the real page margins. I kept each line intact and exchanged break locations among lines of the same word count and hand. On the 401 usable rows the spelling rule earned 273.5 points giving half credit for ties. The exchanges averaged 254.1. Tightening this to the same page left 142 rows and a smaller difference of 97 versus 93.9. The outer edges alone already convey useful information.

[Every ordering decision](orient.csv) · [Checks and alternative models](orient.txt) · [Exchanging the break locations](countercuts.txt)

## Can we put the right half back on the right row?

Imagine two consecutive lines on the same page, in the same paragraph, each interrupted once. Cut both at the illustration. Swap the right pieces. All four fragment edges are still there. The only way to tell the two arrangements apart from the contact is if some endings prefer particular starts.

I scored both arrangements using the frequencies of ending and starting glyphs at ordinary spaces on other physical sheets. Then I repeated the comparison one space to either side. All three tests use **the same 273 pairs of rows**, with at least two words in every fragment. A tie earns half a point.

| Join being tested | Correct | Wrong | Tied | Score | 95% range by sheet |
|---|---:|---:|---:|---:|---:|
| One space before the drawing | 118 | 45 | 110 | 63.4% | 59.5–66.9% |
| Across the drawing | 80 | 76 | 117 | **50.7%** | 45.6–55.8% |
| One space after the drawing | 122 | 55 | 96 | 62.3% | 55.6–67.6% |

The average advantage of the two ordinary spaces over the drawing is **12.1 percentage points**, with a sheet bootstrap range of 5.1–18.8 points. IT2a and RF1b give 11.9 and 12.5 points respectively. Even training a new model specifically on genuine and swapped drawing contacts on other sheets gave 50.9% across the drawing.

Allowing shorter pieces gives 331 pairs. Removing the earlier prefix layer gives 50.0%. Also stripping candidate `d/s/y` before `ch/sh` and a final `y` after `r/l/s` gives 50.2%. Joining the two adjacent word readings and checking for an attested word elsewhere gives 10 wins, 12 losses and 309 ties. Matching fragments by shared reduced vocabulary gives 50.8%.

This is evidence that the immediate spelling relationship weakens sharply. An underlying sentence could still run across the picture. The test only detects information represented in the features it scores.

[Matched comparisons](pairing.txt) · [Every pair and score contrast](rejoin.csv) · [Other tests including disjoint pairs](rejoin.txt)

## How wide is the interruption?

I matched 584 readable ZL3b interruption contacts on 101 pages to adjacent word rectangles from the [Voynichese data archived by Rozanova and Temerev](https://github.com/lrozanova/voynich-units/tree/956a7c4fc39981f4d116fa3f4edfccce6d065571/data/voynich-units/morphometry_voynichese/voynichese_boxes). I measured from the end of the left box to the beginning of the right box, divided by the page’s median word-box width. This includes any blank space left around the drawing. It is not a measurement of the painted stem by itself.

Two choices both grow more frequent as the gap widens. Each percentage uses only words eligible for that particular choice.

| Gap in median word widths | Immediately before, extra y after r/l/s | Immediately after, d/s/y before ch/sh |
|---|---:|---:|
| Under ½ | 3/32 · 9% | **2/30 · 7%** |
| ½ to under 1 | 17/80 · 21% | **16/82 · 20%** |
| 1 to under 2 | 14/51 · 27% | **14/50 · 28%** |
| 2 or more | 13/44 · 30% | **13/27 · 48%** |

There are just 27 eligible right starts in the widest group. The more informative check treats width continuously and compares lines **within the same page**. For each doubling of distance the prefixed share on the right rises by an estimated **10.5 percentage points** across 158 comparable starts on 20 sheets. A sheet bootstrap gives +2.3 to +17.5 points. The estimate is +7.1 for IT2a, +10.1 for RF1b and +11.3 when uncertain spaces in ZL3b are joined. Both halves of the sheet split give positive estimates. On the left, the main estimate is +9.0 points with a wider range including zero.

Could adding a glyph itself change the measured gap? For single interruptions I estimated width using only the rows immediately above or below in the paragraph, wherever one or both had a single measured gap. With this substitute the right-side association remains positive in all three readings, with substantial uncertainty. The left-side result vanishes. Neighboring rows can share other traits, and the adjacent gaps need not cross the same part of the plant.

The rise is specific. One word farther into the right piece the prefixed counts are 3/17, 5/48, 1/40 and 1/29. There is no corresponding increase. A bare tall glyph is already exceptionally rare immediately after even a small interruption.

[All distances and boxes](measured.csv) · [Eligible examples at each offset](scaling.csv) · [Continuous estimates and checks](scaling.txt)

## Did the writer change the spelling or choose where to stop?

A writer with a fixed row of words could select a convenient stopping point. Moving the break alone cannot increase the total number of prefixes in those words. I therefore hid the break and counted `d/s/y` before `ch/sh` anywhere after the first word of each line.

On 399 fully readable one-break lines with matched coordinates I found 68 such starts, 38 immediately after the drawing. In the same-page comparison, controlling for word count, eligible opportunities and paragraph position, the model estimates about **6.5 additional occurrences per 100 lines for each doubling of the gap**. That is a hint of a change in the inventory. The interval includes zero when comparing only lines of exactly equal length on the same page, when using the neighboring rows to estimate width, and in IT2a with the original controls. A fixed sequence can also be split into different lines as the available space changes.

**I would keep both selection and spelling changes in play.** The evidence is much stronger for where these marks occur than for how they got there.

[Line inventories](stock.csv) · [Alternative controls](stock.txt)

## Four interruptions in a single line

Look at the penultimate row of writing on [f96r](../data/raw/beinecke_half/f96r.jpg), just above the green star-like part of the plant. In ZL3b, locus 12 reads

> dcheor cheol cheodaiin ol  │  dy  │  d  │  chs  │  archeody

The spelling model recovered all four breaks between the green points. I supplied the **number** of breaks and hid the locations. The position model also found all four on this row. IT2a marks two additional interruptions earlier in the same row, a reminder that the editors differ.

On [f9v, locus 7](../data/raw/beinecke_half/f9v.jpg), the spelling model correctly placed all three breaks in `qo chol chol ctchy daiin │ otal │ dor │ daim`. Position and length together found only two. On [f36r, locus 5](../data/raw/beinecke_half/f36r.jpg), the spelling model got only two of four. It missed both boundaries of the isolated `o` in `s │ o │ r`.

Of 98 lines with multiple markers, 92 were fully readable with an ordinary space left as an alternative. The predictor was trained on single interruptions on the opposite half of the physical sheets.

| Information supplied | Breaks found out of 216 | All breaks right out of 92 | Whole pattern placed out of 91 |
|---|---:|---:|---:|
| Uniform chance, expected | 70.4 | 3.7 | 17.3 |
| Position and adjacent word lengths | 108 | 16 | 30 |
| Spelling and word lengths, no position | **136** | **26** | **59** |
| Spelling, word lengths and position | 143 | 31 | 61 |

In the last column I gave every method the true number of words **between successive interruptions**. It had to slide that fixed pattern along the line and choose the best starting point. One line had only one legal placement and was excluded. The gain from spelling over position and length is 31.9 percentage points with a sheet bootstrap range of 18.5–47.0. This easier test separates finding the location from discovering the pattern’s shape.

[All 92 guesses](multiple.csv) · [Fixed pattern results](slide.csv) · [Comparisons in other readings](slide.txt)

## A possible writing procedure

The simplest working hypothesis has two parts. Keep track of the full row, especially the outer margins. Within a continuous stretch of writing, let the immediately preceding mark influence the next spelling. When crossing open space, reduce that dependence and draw on a limited set of restart forms. A wide interruption raises the chance of a more conspicuous restart.

There is a way to test the distinction. [Patrick Feaster studied changes in spelling across a line](https://griffonagedotcom.wordpress.com/2021/08/18/rightward-and-downward-in-the-voynich-manuscript/). I learned position preferences on uninterrupted rows, then asked whether they predicted paired spelling choices better when counting the full row or starting the count again at the drawing. The full row better predicts the relative placement of `ch` versus `sh` and final `m/g`. Counting each piece separately better fits the extra `y` after `r/l/s` on average, with wider uncertainty. [Detailed comparison](progression.txt).

This would be quick to apply by eye. It supplies neither the underlying sequence of words nor a translation. A copyist adapting the writing to the page, a writer generating text, and someone encoding meaningful content could all use such habits. The measurements cannot tell us how long the writer paused or which came first, text or illustration.

[Methods and the ordinary-space experiment](METHODS.md) · [Audit results](verify.txt)
