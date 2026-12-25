# What survives removing the predictable marks?

**There is a small set of common shapes. There is also a lot of uncertainty in how to write them.** One attractive grouping covers half the text with just 39 forms. With those forms and their neighbors visible, the complete original spelling is recoverable by the model only 53% of the time among words subject to the edits.

[All 34,163 original and reduced spellings](spellings.csv) · [Ranked families and counts](families.csv) · [What happens at a drawing](ENDINGS.md) · [The line-order test](../replication/ORDER.md)

## How far can the vocabulary shrink?

I kept the variants in a separate record. In the compact display, L stands for final l or r, B for initial ch or sh, and K for initial k or t. They are placeholders, not proposed readings. Use them after the earlier prefix edits. The operations apply only to these positions.

| Grouping, each step cumulative | Distinct forms | Occurring once | Forms covering 50% | Forms covering 90% |
|---|---:|---:|---:|---:|
| Original EVA | 6,888 | 4,678 | 137 | 3,472 |
| [Prefix edits](../vocabulary/FINDINGS.md) | 5,893 | 4,039 | 75 | 2,477 |
| Group final l/r | 5,621 | 3,859 | 61 | 2,205 |
| Group initial ch/sh | 5,344 | 3,658 | 51 | 1,928 |
| Group initial k/t | **5,100** | **3,478** | **39** | **1,684** |

This grouping was chosen to probe how compact the common vocabulary might look. It cannot establish that two readings are synonyms. The 39 changes to 42 for both alternative transcriptions, and 53 with uncertain ZL spaces joined. The long tail is substantial in all of them. The closing-y finding came later, so the main reconstruction deliberately retains those y endings.

- The most common reduced form is **aiin**, with 803 daiin and 440 aiin tokens. The model guesses the exact spelling correctly 89% of the time.
- **KaL** comes second with 1,188 tokens. All sixteen combinations occur. They come from four prefix choices, two tall glyphs and two final glyphs. The most common variants include qokal, qokar, okal, otal, otar and okar. The model gets only 20% right.
- **Bedy** includes 486 chedy and 416 shedy tokens. Its accuracy is 60%. Predictability differs dramatically between the edits.

## How much can we restore?

I trained separate regularized models for each removed distinction on one half of the physical sheets and tested on the other, then swapped. The models see the whole remaining word, hand, section and the specified context. They do not receive the answer for any choice in the current word. A word is correct only if every choice is correct. All 34,163 readings can be reconstructed exactly when the separate record of removed marks is supplied.

| Inputs, with the current reduced word | All words exact | Exact among 30,005 words with a choice |
|---|---:|---:|
| Hand and section | 53.7% | 47.3% |
| Also position and boundaries | 55.2% | 49.0% |
| Also preceding reduced word | 58.2% | 52.4% |
| Both reduced neighbors | **58.5%** | **52.8%** |
| Actual preceding spelling and next reduced word | 59.1% | 53.4% |
| Both neighbors' actual spellings | 59.6% | 54.0% |

The first four rows could be used on a fully stripped line. The final two supply additional information as diagnostics. The predictions stop at drawings, line breaks and unreadable neighbors. Each component is fitted separately, so the joint prediction can be worse than a model that exploits associations between marks within a word. The remaining prediction loss is not a measurement of a hidden message.

## Which neighbor carries the clue?

In a second test I hid **one** choice at a time and let the model see the other letters of the word. This time it sees literal neighbors, only inside continuous segments. This isolates which side matters while allowing the distinction being tested to affect other parts of the text. The numbers below are reductions in prediction loss per choice on held-out sheets. Negative values mean the added predictors made forecasts worse.

| Choice | Cases | Add previous ending to word and context | Add next start after previous start and ending are known |
|---|---:|---:|---:|
| d before a | 2,513 | +0.327 bits | +0.011 bits |
| q before o | 9,415 | +0.078 | −0.003 |
| ch or sh | 7,200 | −0.004 | +0.025 |
| k or t, after accounting for prefix | 8,298 | −0.003 | −0.007 |
| Final l or r | 7,865 | −0.003 | +0.080 |

The strongest clues point in different directions. An r at the end of one word and a bare a at the start of the next are strongly associated. Either predicts the other. This cannot tell us which one the writer decided first. See also [prior work on combinations across word breaks](https://agnosticvoynich.wordpress.com/2019/06/04/new-article-glyph-combinations-across-word-breaks-in-the-voynich-manuscript/).

## Pairs that agree in all the other letters

For adjacent words inside uninterrupted segments, I held the hand and both remaining strings fixed. The rates weight groups by n₀n₁/(n₀+n₁), so groups with evidence on both sides count more. The first and second percentages use the first two alternatives in the left column, in order. The samples are the matched portions of much larger groups.

| Change to first word | What is counted in the second | Matched tokens | First | Second |
|---|---|---:|---:|---:|
| Ends r versus l | d before a | 432 | 29.7% | 65.2% |
| Ends r versus l | Any of o, y, qo before k/t/p/f | 309 | 90.0% | 70.0% |
| k versus t in first tall slot | t in the next tall slot | 698 | 31.5% | 52.8% |
| ch versus sh | sh | 280 | 27.1% | 55.6% |
| ch versus sh | q before o | 794 | 67.3% | 74.3% |

For instance, in Hand 1 the four forms for one exact pairing are `or aiin` (9), `or daiin` (1), `ol aiin` (1) and `ol daiin` (5). This is a tendency with real exceptions. For the tall-slot comparison the prefix is held exactly fixed. For the prefix comparison itself the positive category pools the three permitted prefixes.

The two same-family effects remain after excluding pairs whose masked spellings are identical. Tightening the matching to the same **page** leaves only 105 examples for k/t but a similar contrast. The ch/sh contrast disappears in only 40 matched cases. Also, the [within-line test](../replication/ORDER.md) found little extra benefit of a ch/sh repeat rule once line composition is supplied. A preference shared by a whole line or page can be mistaken for one word causing the next. The sh-to-q link weakens after controlling for section. The [full screen](table.csv) includes many comparisons and overlapping examples. Its permutation fractions are descriptive.

## Are there repeated phrases underneath?

I looked for identical consecutive sequences inside a literal line on opposite sets of physical sheets. This test keeps a drawing as a space and rejects sequences with an unreadable word. The counts below refer to distinct sequences, with each counted once even when repeated multiple times.

| Word grouping | Three-word sequences shared | Four words | Five words |
|---|---:|---:|---:|
| Original | 68 | 0 | 0 |
| Prefix edits | 129 | 2 | 0 |
| All three extra groupings | 438 | **17** | 0 |

One match in the last row is `chol s aiin okol` on f3r.20 and `chor s aiin okor` on f101v.20. The common rendering is `BoL s aiin KoL`. I saved [all the four-word examples](four.csv).

To check whether 17 is surprising, I split each four-word window A B C D at its middle pair. I shuffled D only among windows with the same B C, sheet half, hand, section and indicators for touching the first or last word of the line. This preserves the frequencies of A B C and B C D. **The average is 17.07 distinct matches** in 499 shuffles. For five-word windows I shuffled D E at fixed C, preserving A B C and C D E. The average is 0.54, making zero unsurprising. The windows are treated as a collection. They overlap, and these permutations do not generate complete consistent manuscripts.

The three-word comparison kept adjacent pairs fixed. The 438 forms compare with 415 on average, a modest excess that varies with transcription. In the same layout the supplied Naibbe outputs on Pliny and Caesar had larger excesses of reduced triples, 317 versus 272 and 300 versus 263. Plain Latin Pliny gave 150 versus 105. These particular texts demonstrate sensitivity to some higher-order structures. No language classification follows from one comparison.

## Can we erase where the drawing went?

Using the same [490 lines with a single interruption](../replication/FINDINGS.md), I refit the location model after different edits. For every candidate space, “right” here means the following word, regardless of where the true drawing sits. The main comparison omits an explicit prefix-recognition feature to keep the design identical after stripping.

| Model sees | Top choice correct | Bits gained over uniform |
|---|---:|---:|
| Word lengths alone | 18.0% | 0.019 |
| Removed mark categories alone | 32.9% | 0.382 |
| Original words | 49.4% | 0.803 |
| Prefix removed on left | 48.5% | 0.809 |
| Prefix removed on right | 42.2% | 0.555 |
| Both prefixes removed | 41.6% | 0.557 |
| Both words fully reduced | 41.6% | 0.573 |

The prefix before the **following** word carries much of the removable signal. Its removal costs 0.248 bits per line, with a sheet bootstrap range of 0.185 to 0.316. The remaining words still reveal the gap well above the uniform 14.5% accuracy. That led to the [closing-y and circle tests](ENDINGS.md).

### Could someone simply choose a convenient gap in existing text?

I hid whether each line contained a drawing at all. Among fully readable lines I compared one gap with no gap, holding page, exact word count and paragraph role fixed. Only 76 interrupted lines and 109 uninterrupted controls could be matched on 41 pages. The excess of ly/ry/sy endings across the **entire** line is just 0.035 per line, with a page bootstrap range of −0.142 to +0.168. The analogous test inside paragraphs is unstable.

A separate score averaging the learned evidence for an interruption over every space picked the interrupted member of a matched pair 58.8% of the time, with a range of 48.6% to 69.2%. The training sheets were disjoint from the test sheets. IT gave 66.1%, RF 57.6%, and ZL with uncertain spaces joined 54.3%. The evidence is much stronger for **where** the break is, given that one exists, than for **whether** the line has a break. Choice of break location in existing text, adapting spelling, and composing to fit the page all remain viable.

## Reproduce

Run the scripts with Python, SciPy and NumPy from the workspace root, for example `python -B neighbors/restore.py`. The scripts import the local transcription and analysis functions. All printed results are saved.

| Script | Output |
|---|---|
| [restore](restore.py) | [Restoration scores](restore.txt) · [Word records](spellings.csv) · [Families](families.csv) |
| [sides](sides.py) | [Which neighbor helps](sides.txt) |
| [markpairs](markpairs.py) | [Paired rates](twins.txt) · [Examples](matches.csv) · [Screen](table.csv) |
| [phrases](phrases.py) | [Phrase controls](phrases.txt) · [Four-word matches](four.csv) |
| [erase](erase.py) | [Model comparisons](erase.txt) · [Every prediction score](erased.csv) |
| [placement](placement.py) | [Whole lines](placement.txt) · [Line evidence](blind.csv) |
