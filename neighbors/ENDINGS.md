# Does a writer mark where the pen has to stop?

**The strongest new clue is a final y after r, l or s.** It becomes much more common just before a drawing interrupts the text, at the right edge of a line and at the end of a short label. This is a pattern shared by several layouts. It does not tell us how long anyone paused, whether the y was added separately, or how any glyph was pronounced.

[Source examples on both sides of a drawing](before.csv) · [Same-page contrasts](contrasts.csv) · [Circular predictions](rings.csv) · [How prefixes behave on resumption](../replication/FINDINGS.md)

## One line to look at

The [scan of f75r](../data/raw/beinecke_half/f75r.jpg) has a tall central illustration interrupting the upper text. In [ZL3b](../data/raw/zl/ZL3b-n.txt), locus 12 includes

```text
ssheckhy qokal oly   [drawing]   shey r ol cheey shey …
```

The same line has **oly** immediately before the interruption and **ol** in flowing text to its right. The other two readings agree on this part. The reverse can happen too. On [f40r](../data/raw/beinecke_half/f40r.jpg), locus 9 has `or [drawing] dain`, while locus 11 has `ory dal` inside the line.

## The counts

I compared r with ry, l with ly and s with sy at word ends. Only these six endings enter the denominator. The letters are EVA transcription conventions. In the main page comparison I took all 111 pages with a marked interruption inside a P0 or P1 text line. A wrap ends a line but continues the paragraph. Final means the last line in the paragraph grouping.

| Last part before the possible y | Ordinary space | Drawing | Line wrap | Paragraph end |
|---|---:|---:|---:|---:|
| r | 12/1,549 | 13/64 | 33/140 | 9/26 |
| l | 57/1,714 | 25/125 | 44/178 | 5/27 |
| s | 11/339 | 17/71 | 13/69 | 0/6 |
| **All three** | **80/3,602 (2.2%)** | **55/260 (21.2%)** | **90/387 (23.3%)** | **14/59 (23.7%)** |

The comparison across the first two columns is about a **9.5-fold** increase. A page bootstrap gives a 13.3 to 24.6 percentage point difference. This was an exploratory search and the interval does not account for selecting these endings. Only **55 of all 741** readable words before drawings have one of these y endings. The tendency could never locate every drawing on its own.

- Restricting the base to more than one grouped symbol gives 78/3,403 versus 39/211. The single s versus sy comparison contributes, but does not carry the finding.
- For **ol/oly** alone the numbers are 3/150 before an ordinary space, 8/16 before a drawing, and 10/25 before a wrap.
- Keeping only comparisons of the **same remaining letters on the same page**, there are 88 eligible sites before drawings on 47 pages. Different spellings give 63 pairings with y only at the drawing and one with y only inside text. These reuse words. They come from **22 distinct positive gap sites on 15 pages, and one reverse site**. Only two contrasting pairs are on the very same line. One depends on an uncertain space.
- In the [other transcriptions](../replication/FINDINGS.md), IT gives 86/3,593 versus 56/269 and RF gives 82/3,579 versus 57/265. With ZL's uncertain spaces joined, 79/3,217 versus 55/260. The pattern is strong in the first two major hands. There are few eligible gaps in the others.
- The effect is specific. For d versus dy on these pages, y is actually **less** common at the drawing, 142/187 versus 1,417/1,548 inside text. Very few n endings take y anywhere.

## A check outside the running paragraphs

The same six endings occur in labels and circular and radial writing. Here “last” means the final word of the recorded item. No paragraph text enters these counts.

| Text type | y inside | y last |
|---|---:|---:|
| Multiword labels only | 2/92 | 21/60 |
| Labels including single words | 2/92 | 134/435 |
| Radial texts | 3/81 | 17/60 |
| Circular texts | 72/1,055 | 12/39 |

The multiword result remains 1/64 versus 18/53 when uncertain spaces are joined. A label or a radial text could be its own grammatical unit. A drawing cutting through an ordinary paragraph makes the physical interpretation worth testing alongside that possibility.

## Where would you start reading a ring?

I treated the last word as adjacent to the first, removed the identity of the recorded start and ranked every readable junction by how much it resembled a line boundary. The primary model learned from **2,480 ordinary paragraph lines** without drawing breaks or paragraph openings, excluding Hand 4. Each training line was joined end to beginning in the same way. It saw the two adjacent words' features, with no position, angle, illustration or gap width. A second model was trained on the 490 interrupted paragraph lines from the [hidden drawing study](../replication/FINDINGS.md). Neither model trained on any circular or label text.

I used 73 circular loci with a readable recorded junction and at least five readable candidates. There were 28.9 candidates on average. The predictions were compared to the **recorded start**, which can depend on a transcriber's judgment. The [description of Quire 10](https://www.voynich.nu/q10/index.html) discusses visible gaps. The local transcription notes uncertainty on f70r1 and f71v. Several circular items are arcs or parts of a larger design. I do not assume they form perfect continuous circles.

| Procedure | Correct first choices, ties split |
|---|---:|
| Uniform choice per ring | 3.30 expected |
| Prefer a break after ly, ry or sy | 8.86 |
| Also accept m and g | 13.19 |
| Paragraph line model | **14** |
| Drawing model | **15** |

The simple rules split credit equally among preferred sites, or among all sites if none qualify. On 50 fully readable rings the paragraph model gets 11 versus 2.49 expected. Restrict both the recorded junction and candidates to those without the five special endings and the paragraph model gets 6 on 53 rings, versus 2.48 expected. **Much of the success comes from a few endings.** This last comparison is a sensitivity check with changed candidate sets. Most rings were still missed. Model probabilities can be overconfident. On all 73 rings its mean log score was only 0.16 bits above uniform, and on some other readings it was worse than uniform for complete rings.

Both models put the break between `okaikaly` and `osheo` first on f71v.1 and between `chokary` and `soees` on f72v3.1. Both missed f71r.1. Across the 33 eligible zodiac circles the paragraph model gets 7 correct versus 1.67 expected. Transcription choices may use the appearance of the writing itself, so this cannot certify a historical starting point.

A separate rotation test on 132 readable labels of two or more words gave 93 correct for the paragraph model, 107 for the drawing model, versus 60.70 expected. For 98 radial items the corresponding figures are 65, 69 and 36.95. The higher rate for labels partly reflects shorter items.

## Is the writer saving space?

Final m and g are known [right-margin features discussed by other researchers](https://www.voynich.ninja/thread-4018-page-2.html). On our 111 pages those endings together occur at 113/9,448 ordinary spaces, 21/741 drawing breaks and 203/1,304 wraps. They are much more specific to an actual line end than ly, ry and sy.

I compared line endings a/o followed by m, plain r/l or ry/ly. I estimated the space already taken **before** the ending in three ways, using character counts, grouped signs and the project's [width estimates](../results/ink/glyph_widths.json). I excluded opening lines, lines interrupted by drawings and pages with fewer than four usable continuing lines. On the same page after the same final a or o, m followed an estimated 2.2 percentage points more line fill than plain r/l, with an interval from −0.2 to 4.7. The longer ry/ly spellings followed about 4.4 points less line fill. This weakens when also matching word count. Hand 3 does not show a consistent difference. Width estimates are noisy, especially with irregular margins.

I also audited the older [image alignments](../results/ink/aligned.json). They join uncertain spaces, and their last matched word can precede the last detected image word. Requiring the rightmost word and excluding paragraph openings left just 12 m and 13 ordinary r/l tokens, with four comparable pages and no long endings. The estimated difference in where the final word starts goes in the opposite direction, with wide uncertainty. This is insufficient to establish a space-saving rule. Seven aligned internal ly/ry/sy examples are also too few for a physical spacing conclusion.

## Reproduce

From the project root run `python -B neighbors/closing.py`, then [rings.py](rings.py), [simple.py](simple.py) and [room.py](room.py) in the same way. See [closing counts](closing.txt), [all ring predictions](rings.csv), [transfer results](rings.txt), [simple rules](simple.txt), [width summaries](room.txt) and [width data](widths.csv). Use the scripts and counts for comparison. The exploratory simulations do not adjust for every hypothesis entertained here.
