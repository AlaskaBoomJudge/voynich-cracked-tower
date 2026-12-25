# Was the plume a separate stroke?

[Inspect the photographs](inspect.html) · [Methods](METHODS.md) · [Previous word-pair study](../span/FINDINGS.md) · [Index](../START_HERE.md)

**Some plumes are visibly separate from the letter below them. The scans do not tell us which stroke came first.** That distinction matters for the idea that a writer might construct the main line and return to add marks after seeing the next word.

In the EVA transcription the bar joining two small shapes is often called a bench. With a plume, the opening written `ch` becomes `sh`. [This study of Voynich transcription, p. 10](https://alumniacademy.yale.edu/sites/default/files/2021-07/Character%20Entropy%20in%20Modern%20and%20Historical%20Texts%20Comparison%20Metrics%20for%20an%20Undeciphered%20Manuscript.pdf#page=10) describes the distinction and a way to record the plume separately. The labels make no claim about sound. The photographs come from [Yale University Library, Beinecke MS 408](https://collections.library.yale.edu/catalog/2002046).

## Three examples worth seeing

1. **[f105v, line 23](inspect.html#101)** has `chees aiiin shees qopdaiin`. The two words ending in `ees` occupy nearly identical widths, 131 and 130 pixels between the estimated endpoints. The second has an arch hanging over its bar. The closest pixels in the two components are 12 pixels apart at the middle darkness threshold. This is one of the [60 same-line comparisons](../span/lines.csv) from the prior study. It is the only one with both members in this 300-opening review.
2. **[f104v, line 19](inspect.html#79)** has `sheedy qokchy` with an apparent connection. **[Line 35](inspect.html#73)** has `sheedy qotchedar` with a visible gap. **[Line 17](inspect.html#89)** has `sheedy orain` with a gap too. The first two hold spelling, page and next initial constant while the pen trace changes. The last two hold the gap and spelling constant while the next initial changes. On line 17 the space in `or,ain` is uncertain. Both readings begin in `o`.
3. **[f103r, line 35](inspect.html#25)** has two neighboring marked words in `sheol shedain qokeedy`. The first mark touches and the second appears separate. For an example from Hand 2, compare [f76r, line 6](inspect.html#217) with [line 47](inspect.html#237). Both have `sheey`.

There is variation even in a run of repeated words. On [f104v, line 27](inspect.html#77), the transcription has `shor sheol sheol sheol qokchedy`. The middle `sheol` has a small loop with a visible gap. The other two have thinner marks whose attachment I could not judge reliably. Only the last precedes `q`.

## What the photographs support

I rated the openings with transcription labels and next-word labels hidden, then compared the ratings against them. The 300 positions came from 15 folio faces in the existing image alignment. The sample deliberately includes more marked forms. It covers only attributed Hands 2 and 3.

| Transcribed opening | Visible gap | Apparent contact | Uncertain connection | No plume seen | Obstructed or misaligned |
|---|---:|---:|---:|---:|---:|
| `sh` | 23 | 115 | 37 | 0 | 22 |
| `ch` | 0 | 7 | 1 | 79 | 16 |

The 23 visible gaps occur on ten faces, six cases in Hand 2 and seventeen in Hand 3. All 23 agree with the transcription that a plume is present. Some of the seven apparent contacts over `ch` expose a trap. On [f106v, line 44](inspect.html#139) a descending stroke from above reaches the bar. In a small window it resembles a plume. Other cases expose errors in the automatic word coordinates.

I then checked the original pixels in all 23 apparent gaps and 22 comparison windows judged to show contact. For each pair of strokes I looked for any continuous path of dark pixels, including diagonal and curving paths.

| Minimum darkness relative to local parchment | Gap cases still separated | Comparison cases still separated |
|---|---:|---:|
| 10% · includes faint traces | 22/23 | 1/22 |
| 15% | 23/23 | 2/22 |
| 20% | 23/23 | 4/22 |

At 15% the median gap in the first group was nine pixels between the nearest component pixel centers. At 10%, [one case](inspect.html#200) gained a faint bridge. I would give more weight to examples like [f104v.17](inspect.html#89), which still has a 12-pixel separation at 10%. The two groups were chosen by eye. This measures sensitivity to faint ink. An independent review would require another observer.

A visible break is consistent with a separate pen movement. There could also be missing or faded ink, a moment of very light pressure, a dry nib or a fine stroke lost in digitization. A connected trace could come from two strokes that touch. **The 23 gaps are photographic observations, never a count of proven pen lifts.**

[Every opening](review.csv) · [Pixel results](continuity.csv) · [Original visual ratings](ratings.txt)

## Does the gap distinguish a following q?

[Patrick Feaster](https://griffonagedotcom.wordpress.com/2020/08/24/ruminations-on-the-voynich-manuscript/) reported that `q` begins the next word more often after `sh…` than `ch…`. Our [earlier comparisons](../span/FINDINGS.md) found that this preference survives matching the rest of the spelling. Here the narrower question is whether the attachment of a **present** plume predicts the next opening.

I read 206 following word starts separately, in a different order. I could classify 205 as `q` or other. Of those, 202 agreed with the assigned text. All 22 eligible gap cases agreed. The scan-based counts below keep the visual reading when the two disagree.

| Hand | Next visible opening is q after a gap | After contact over transcribed sh |
|---|---:|---:|
| 2 | 2/6 | 18/44 |
| 3 | 8/16 | 17/60 |
| **Both** | **10/22** | **35/104** |

The two hands point in opposite directions on this narrower comparison. Only seven pages had variation in both attachment and the next opening. On those pages nine gaps preceded `q`, against 7.36 expected if the two traits were unrelated within each page. The two-sided exact comparison gives 0.43. Using the assigned transcription changes 35 to 37 and leaves the page comparison unchanged. The sample is small enough to miss a moderate effect.

A rule that requires a detached plume before every `q` following `sh` would miss 35 contact cases. A rule that makes every separated plume a cue for `q` would miss 12 of the 22 eligible gaps. A writer who adds plumes later could still draw them down to the bar.

[Second visual pass](continuations.csv) · [Counts using the transcription](rates.csv) · [Page comparisons](within_page.csv)

## Can ink shade tell us when the mark was drawn?

For each of 48 lines with at least two usable marked openings, I picked the first and last. **The darker plume was over the darker base on 33 of 48 lines.** The comparable number for the far end of the word was 26 of 46. This local resemblance is worth following up.

There are serious limits. The nearby parchment brightness also changes together above and below the bar. A linear adjustment for the two background estimates leaves a correlation of 0.53 between the plume and base differences, compared with 0.49 before adjustment. Shared nib angle, pressure, surface, and local image contrast remain plausible sources. In the eight comparisons where at least one of the two marks visibly floats, the darker plume picked the darker base only five times.

A different check used the 109 cases with measurements on both sides and at the far end of the current word, on pages with repeat observations. After subtracting each page's average, plume darkness correlated 0.45 with the previous word's ink measure, 0.42 with its own base, and 0.38 with the next word. The windows and measurements differ. Those numbers give no reliable ordering of the strokes.

[Measurements](shade.csv) · [Line pairs](same_row.csv) · [Sensitivity](same_row_tests.csv) · [Neighbors](offsets.csv)

## Consequence for a generator

Keep two decisions separate in the model. First decide whether a bench receives a plume. The following opening is informative for this decision. Then decide how that plume is drawn, including how far its stroke extends. The evidence so far gives little reason to force the second decision to depend on `q`. This model can describe the visible result with either an immediate mark or a later return.

The most useful next timing test would concentrate on crossings where the plume intersects a separate, identifiable stroke. Even an ordered crossing with the bench would only tell us which part of the same glyph came first. A crossing with a stroke belonging to a **later word** would be far more informative about a delayed return. These scans alone do not resolve ink layers at those intersections.
