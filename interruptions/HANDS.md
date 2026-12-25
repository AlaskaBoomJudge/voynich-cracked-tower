# Do the writers share a way of restarting?

**A model trained on one attributed hand can locate interruptions in another hand’s text.** The clearest evidence concerns Hands 1 and 2. A shared writing convention or a common exemplar could explain this. There is no way to identify a mental condition, motive, or degree of formal training from these patterns.

[Lisa Fagin Davis’s handwriting analysis, summarized by Yale](https://library.yale.edu/news/alumna-joins-long-search-unlock-enigmatic-15th-century-manuscript), proposes five scribes. I used the page assignments in the transcription’s [$H field](https://www.voynich.nu/software/ivtt/IVTFF_format.pdf#page=20). These assignments come from paleography. Five people copying could be working from a single person’s composition. The model does not independently establish the number of people.

## Train with one hand, hide a drawing in another

I repeated the [single interruption test](../replication/FINDINGS.md) on readable lines with one interruption and at least three possible spaces. Each test line has a known break count. The goal is to pick the correct space. Only one hand’s examples enter training. Sheets represented in the target set are excluded from training. The models see neither coordinates nor the gap labels on the target lines. Ties earn proportional credit.

| Training → test | Lines tested | Expected by chance | Position and adjacent lengths | Spelling and lengths | Spelling, lengths and position |
|---|---:|---:|---:|---:|---:|
| 1 → 2 | 103 | 13.4 | 17 | 43 | 44 |
| 2 → 1 | 336 | 50.8 | 68 | 112 | 115 |
| 1 → 2, herbal pages only | 49 | 6.6 | 9 | 19 | 20 |
| 2 → 1, herbal pages only | 318 | 48.0 | 72 | 85 | 99 |

The combined model beats position and length by 26.2 percentage points going from 1 to 2 and 14.0 points in reverse. Resampling the test sheets gives approximate 95% ranges of +6.1 to +40.6 and +8.4 to +19.5 points respectively. The other two transcriptions also show gains in both directions. All are readings of the same pages. Hand 2 contributes only four test sheets in the herbal comparison. Hands 3, 4 and 5 have just two, one and two test sheets respectively across the whole sample. Their individual transfer estimates are too fragile to generalize.

## Shared restrictions, different frequencies

The next table uses later lines of paragraphs on pages containing an interruption. I counted words beginning with k, t, p or f, either bare or preceded immediately by o, y or qo. These are the grouped tall-glyph starts from the [earlier study](../junctions/FINDINGS.md). The entries count **bare** forms among the eligible words. The first word of each paragraph is outside this comparison.

| Attributed hand | Ordinary positions within a fragment | Immediately after a drawing | Beginning of a continuation line |
|---|---:|---:|---:|
| 1 | 363/1,137 | 0/107 | 65/311 |
| 2 | 157/1,016 | 0/55 | 47/142 |
| 3 | 13/76 | 0/12 | 5/9 |
| 4 | 3/23 | 0/3 | 3/5 |
| 5 | 32/126 | 0/22 | 6/20 |

All five use bare forms elsewhere. Across the 199 eligible restarts shown here, all have a prefix. Two exceptions on paragraph-opening lines led to the earlier choice to separate openings. The zeros should be read with that selection in mind.

Another example is the d/s/y prefix before ch/sh. On later lines the share rises from 66/1,509 ordinary positions to 34/145 restarts for Hand 1, and from 6/700 to 8/29 for Hand 2. These baseline rates differ even though the change goes in the same direction. Section, subject, available room and hand are intertwined.

The [gap-width result](FINDINGS.md) is less secure hand by hand. Including all paragraph positions with matched coordinates, the share of prefixed ch/sh starts rises from 16/100 below one median word width to 19/54 at or above it in Hand 1. Hand 2 gives 2/11 and 5/16. There are very few usable measured examples for the other three hands. A uniform distance rule for all five would go beyond the evidence.

[Code](hands.py) · [Line-level scores](hands.csv) · [Full results and sensitivity tests](hands.txt). Run `python -B interruptions/hands.py` from the project root. The CSV contains hit credit for the four predictors on each target row. The model types are the same as those in the [methods](METHODS.md).
