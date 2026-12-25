# A change in the zodiac labels

**A spelling change divides the zodiac labels almost in half.** It occurs on turning the foldout from f72r3 to f72v3, between the Cancer and Leo diagrams. It is much smaller in the circular writing that surrounds them. The labels also get shorter. These observations suggest testing separately how labels and running text were produced.

[All readings](readings.csv) · [Numbers per panel](zodiac.csv) · [Clock positions](clock.csv) · [Checks in two other transcriptions](../replication/readers.txt)

## A pattern visible without a model

Read each label as one item, ignoring any internal spaces. Count whether it contains the EVA sign called a and whether it contains the sign called e. These are shapes in a transcription alphabet. No vowel sounds are assumed. A label can contain both.

| Label group in transcription order | Readable labels | Containing a | Containing e | e without a |
|---|---:|---:|---:|---:|
| f70v2 through f72r3 | 146 | 124 (85%) | 31 (21%) | 4 (3%) |
| f72v3 through f73v | 147 | 53 (36%) | 95 (65%) | 80 (54%) |

The sharpest simple contrast is in the last column. For an example, compare the sequence `okalar okal okaly okal` on f72r2 with `ykeedy okeey okeedy ykeeory` on f73r. The files give the exact order. Six of 299 labels have a rare or uncertain reading and are omitted here.

Restricting the test to the **same foldout**, the three recto panels on f72 have a in 66 of 72 labels and e in 15. On the verso it is 36 and 54 out of 88. In their circular text, a goes from 123/283 to 94/228 and e from 138/283 to 126/228. All of these panels have Hand 4 in the file metadata. See Zandbergen's [physical arrangement and panel descriptions](https://www.voynich.nu/q11/index.html) and [earlier work on differences between labels and running text](https://www.voynich.nu/extra/labels.html). The shift coincides with several changes at once. It cannot tell us whether the writer switched lists, changed a spelling convention, used a different source, or responded to the subject. Transcription order need not be writing order.

Checks on the first seven versus last five panels give a similar result.

- For labels starting with ot, a occurs in **50/58 versus 7/23**. For ok it occurs in **26/34 versus 14/41**. Other starts give 48/54 versus 32/83.
- For exactly six EVA characters, a occurs in **30/33 versus 11/42**. The sign change survives at lengths five and seven as well.
- Using only single-token labels gives a in **92/112 versus 48/141**. The proportion of multi-token readings also changes. No grammar or physical width follows from a character count.
- [Takahashi's readings and the reference file](../replication/readers.txt) both place the largest change after the seventh panel. These measure reading sensitivity on the same object.

## How unusual is the order?

I scored each whole label +1 for a, −1 for e, zero for both or neither. I averaged per panel and did the same for individual circular words. To avoid committing to a breakpoint chosen by eye, I tested **every** cut leaving at least three panels on each side. The score is the absolute difference between the two group means times the square root of the product of their panel counts divided by the total panel count.

| Quantity | Largest split after panel | Fraction of all panel orders as extreme |
|---|---:|---:|
| Label score | 7 | 0.00253 |
| Circular text score | 6 | 0.62440 |
| Label score minus circular score on that panel | 8 | 0.00404 |

These are exact permutation fractions under free exchange of the twelve panels, computed by counting valid paths through subsets. For the label-minus-circle comparison, the first **eight** panels all have a positive difference, the last four all negative. Leo is transitional because its rings are unusually rich in e. Distinguish this result from the seven-panel split in labels alone.

I noticed a/e after looking at the manuscript. I therefore repeated the search across all 153 pairs of 18 frequent EVA characters and all allowed cuts, standardizing each contrast across panels. In 99,999 shuffles, the adjusted fractions for a/e are about **0.049 for labels alone and 0.0045 for labels relative to circular writing**. This adjustment covers that particular search. It cannot cover every idea explored in the project. Free panel exchange ignores neighboring panels sharing a sheet or diagram format. There are only three gatherings represented. Treat the counts as the central evidence and the probabilities as diagnostics.

## Do the rings act like a wheel?

ZL3b gives approximate clock positions for 298 labels. I compared nearby positions on different rings, rotating each ring's order by a random number of slots. I also rotated whole panels by a common approximate angle across their rings for a comparison across panels. The tests exclude three short top arcs and a lone label. Clock readings are approximate and one on f72v1 is out of order. A 20-minute tolerance means ten angular degrees. It does not establish the true orientation.

**No convincing spelling match appeared along a spoke.** For 81 readable cross-ring pairs on the same panel, 19 shared their first two grouped symbols, compared with about 16 expected. Across panels, 14.8% matched versus 14.4% expected. There is no general test here of wheels with unknown offsets, hidden readings, or other mechanisms.

Neighbors in a ring do have similar **lengths**. On 258 readable consecutive pairs in transcription order, the average absolute difference is 1.35 grouped symbols versus 1.55 in 19,999 within-block shuffles. Dropping labels longer than eight units gives 1.09 versus 1.21. Single-word labels alone give 1.08 versus 1.19. The effect survives on either side of the change in spelling. Equal lengths by themselves are unexceptional. Available space, similar figure spacing or a local writing habit might all contribute. [Angle tests](angles.txt) · [Length checks](lengths.txt)

## Do plant labels name something repeated nearby?

On the pharmaceutical panels, I paired a run of labels with the next contiguous block of paragraph writing in file order. This is a proxy for proximity. Some paragraphs may refer to more than one row, and a trailing row can lack a matching block. I restricted the comparisons to 12 panels with at least two candidate pairs each, leaving 32 groups, 173 labels and 180 readable tokens. I shuffled entire text blocks within the same panel 49,999 times.

| How often a label token reappears | Observed | Average after shuffling | Central 95% |
|---|---:|---:|---:|
| Exact spelling | 4 | 7.3 | 3–11 |
| After the three prefix edits | 8 | 10.8 | 7–15 |

The four exact hits are `okol`, `chol`, `sheol` and `doldam`. See [every hit](rows.csv). This offers little support for looking up a plant name by taking a nearby repeated word. A name could still be used only once, inflected, or unnecessary in the accompanying text.

There **is** a weaker connection at the scale of a whole panel. I counted sequences of three grouped symbols, including start and end markers, and measured how similar the label and paragraph counts were by cosine similarity. On 12 of 15 panels the correct text scored above the average within its gathering. Summed similarity was 5.17 versus 4.75 in the shuffles. Only three panels identified their own text as the best match. The result is driven in part by common starts such as ok and cho. It persists after removing any label token whose normalized form occurs anywhere in the candidate texts of that gathering. It also appears in both gatherings separately. Restricting exchanges to the same folio weakens the evidence considerably, with a one-sided fraction of 0.058 or 0.124 after excluding shared forms. Common style or subject across nearby panels remains plausible. The corresponding whole-panel comparison did little on zodiac and bathing pages.

## Reproduce

From the project root run `python -B labels/panels.py`, then [angles.py](angles.py), [lengths.py](lengths.py), [matches.py](matches.py) and [motifs.py](motifs.py) the same way. The source is [ZL3b](../data/raw/zl/ZL3b-n.txt). Counts use the first alternative reading. Grouping of glyphs follows the project parser, including ch and sh as units. Detailed logs are [panel order](panels.txt), [pairings](matches.txt) and [fragment tests](signal.txt). Tests other than the order scan are exploratory, with multiple comparisons. The program uses seeded randomization. Nothing in these tests provides a translation.
