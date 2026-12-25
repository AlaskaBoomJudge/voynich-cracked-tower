# What a scribe could decide at the pen

**The physical layout is the best clue.** The transcription records places where a drawing interrupts a line. On lines after the first in a paragraph, all 199 eligible words immediately after such an interruption begin with a prefix before the tall glyph. A practiced writer could choose that spelling on sight. A copyist could do it too.

[Drawing audit](restarts.csv) · [Transition table](transitions.csv) · [Within-paragraph comparisons](expanded.csv) · [Generated samples](synthetic.txt) · [Earlier opening-pair tests](../pair/FINDINGS.md)

## The drawing test

I recovered the original `<->` drawing markers from [ZL3b](../data/raw/zl/ZL3b-n.txt). The project's ordinary parser treats them as spaces. I tested one specific choice. The word must begin with EVA `k`, `t`, `p` or `f`, either bare or immediately preceded by `o`, `y` or `qo`. Call that set of four tall glyphs G. This definition excludes other spellings. Most words in the manuscript are outside this particular comparison.

| Location on the 82 pages with eligible resumptions | Bare G | oG | yG | qoG |
|---|---:|---:|---:|---:|
| After a drawing, later lines of paragraph | **0** | 99 | 79 | 21 |
| Start of an ordinary continuation line | 99 | 75 | 61 | 130 |
| Within an uninterrupted segment, later lines | 415 | 587 | 135 | 603 |
| After a drawing, paragraph-opening line | 2 | 32 | 9 | 1 |
| First word of paragraph | 134 | 4 | 0 | 6 |

The restart can look quite different from a new line. On [f1v](../data/raw/beinecke_half/f1v.jpg), locus 7, the reading is `cthey <-> ykol` across the plant. Both bare exceptions are at the starts of paragraphs, on [f28v.7](../data/raw/beinecke_half/f28v.jpg) and [f40r.8](../data/raw/beinecke_half/f40r.jpg). The first is transcribed `sho<->t{co}<->chy` and the second `ai[g:m]<->kcheo`. The paragraph split was noticed **after** examining the exceptions. With uncertain spaces fused, the later-line count is 200/200. This includes final words and does not require a readable word on the left. It spans all five attributed hands, with only three cases from Hand 4.

A narrower check requires a readable previous word and excludes final targets. It compares the same lines internally, including paragraph openings. The following percentages use eligible words at each offset. A word can belong to only one bucket, with priority given to the nearest interruption.

| Choice | One before the drawing | First after it | One word farther on |
|---|---:|---:|---:|
| G has one of the three prefixes | 97/128 (76%) | **211/213 (99%)** | 71/103 (69%) |
| Among o/qo forms, q is present | 60/140 (43%) | **22/178 (12%)** | 37/94 (39%) |

Matching within the same line gives 83.1% at ordinary spaces versus 99.1% after drawings for the first comparison. For the second it gives 43.4% versus 13.7%. Matching instead on hand, previous ending and exact remainder gives 79.6% versus 100% and 54.3% versus 21.0%. These comparisons use different subsets. The two tests overlap in oG and qoG. They are not independent replications.

**What this says about copying.** If a scribe reproduced a fixed string and the new drawings interrupted it at unrelated places, there would be little reason for this exact position to behave differently. A shared page layout, choosing where to break a line, or adapting the spelling during copying could each produce the result. The evidence leaves open which side of the decision changed. It cannot determine whether the illustration or text came first.

## Ink, speed and dice

The [earlier ink analysis](../WRITEUP.md) reported smooth changes in word darkness on ten pages. I also examined 1,385 adjacent pairs with alignment fit at most 0.25 on the 15 folios represented in [aligned.json](../results/ink/aligned.json). Among eligible q choices, the median absolute density change was 0.025 when the simple r/s versus y rule held and 0.034 when it failed. Only six d exceptions qualified. These exploratory comparisons do not control glyph shape or pen replenishment. **There is no calibration from ink density to seconds between words.** An uninterrupted writing pass is compatible with pauses, advance preparation, dictation and copying. Lisa Fagin Davis identified five hands in her [paleographic work summarized by Yale](https://library.yale.edu/news/alumna-joins-long-search-unlock-enigmatic-15th-century-manuscript).

Michael Greshko's [Naibbe paper](https://www.tandfonline.com/doi/full/10.1080/01611194.2025.2566408) offers dice as a reproducible option for grouping input letters. Choices could be made in advance. I tested the actual ciphertext examples already in this workspace. I asked how often d is present among a/da spellings, given the preceding ending. A standalone y is excluded.

| Sample | After r or s | After longer words ending y |
|---|---:|---:|
| Voynich main lines | 68/659 (10%) | 423/470 (90%) |
| All Voynich paragraph lines | 112/1,040 (11%) | 621/704 (88%) |
| Greshko's Naibbe Pliny | 355/719 (49%) | 728/1,418 (51%) |
| Naibbe Caesar | 597/1,151 (52%) | 1,093/2,350 (47%) |
| Self-citation sample 1 | 439/1,741 (25%) | 332/1,181 (28%) |
| Self-citation sample 2 | 285/2,154 (13%) | 239/1,631 (15%) |

The supplied examples miss this dependency. That result concerns these outputs only. The Pliny file is taken as a continuous stream. The other controls keep their supplied lines. The controls differ in layout, vocabulary and source language. A system with an extra stage for contextual spelling could behave differently.

## A simple rule for d

On [f116r.48](../data/raw/beinecke_half/f116r.jpg) the same line includes `sykar ain` and `chey dain`. At [f39r.3](../data/raw/beinecke_half/f39r.jpg) the sequence `eeedy dar ar` shows the rule twice in a row. Given an a-initial remainder, prefer d after a longer word ending in y. Leave it bare after r or s. Abstain otherwise. This predicts **1,014/1,129** eligible choices (89.8%) versus 638/1,129 always guessing the majority. It gets 105/115 at word two, 696/788 when nearby uncertain spaces and single-unit words are excluded, and 164/188 in shorter paragraphs. In Hand 1 of the smaller sample it loses to the majority choice.

Within a single paragraph, pair every occurrence following r or s with every occurrence of the same remainder following a longer y ending. A forward switch means bare after r/s and prefixed after y. Here “forward” describes the comparison, regardless of reading order.

| Scope | Forward | Reverse | Same spelling |
|---|---:|---:|---:|
| Same line, main sample | 24 | 0 | 17 |
| Same paragraph, main sample | 189 | 0 | 69 |
| Same paragraph, main sample, use ending two words back | 35 | 30 | 98 |
| All 3,957 paragraph lines including final words | 289 | 0 | 149 |
| Same expanded test for q before o | 326 | 33 | 352 |

The 289 comparisons involve 375 target tokens in 101 paragraphs, with 169 comparisons from `aiin/daiin`. Reuse of tokens matters. Individual predictions have many exceptions. In 5,000 simulations shuffling d within hand and remainder, the expanded set averages 88 switches each way. Preserving the preceding ending as well yields 306 forward and 2.8 reverse on average. **Zero reversals occurs in 6.16% of those runs**, or 35.76% in the main sample. The local tendency alone can plausibly account for the apparent perfection. Other restrictions on shuffling give 3.88% to 9% in the expanded sample.

## How much can a short rule explain?

[Quimqu's Voynich Ninja discussion](https://www.voynich.ninja/thread-6265-post-94425.html) describes optional initials, the effect of drawings and the hypothesis that rare internal glyph contacts favor an intervening glyph. I tested that proposal on the project's sheet split. All models in the following table see the remainder, hand, section, Currier variety and word position. They predict just one optional prefix at a time on the other 25 sheets.

| Choice | Cases | Context | Add proposed clash | Add internal contact rarity | Add previous ending | Add ending from two words back |
|---|---:|---:|---:|---:|---:|---:|
| d before a | 1,772 | 70.0% | 79.8% | 85.4% | **85.7%** | 70.3% |
| q before o | 6,292 | 67.7% | 71.8% | 71.8% | **72.1%** | 68.1% |
| y before G | 1,448 | 68.0% | **76.2%** | 72.7% | 74.9% | 68.2% |
| o before G | 3,143 | 69.2% | 72.2% | 71.7% | **72.7%** | 69.0% |

For d and q a clash is previous o or y. For G it is previous n, r, d, s or m. Rarity is the smoothed negative log frequency of the remainder's first unit given the previous terminal unit **inside training words**. These alternatives were fitted separately. The previous-ending model gains 0.336 bits per d choice, versus 0.002 bits from two words back. This supports a quick local decision. It does not establish that every written prefix was physically added to a pre-existing word.

## Can the rules generate the text?

The [transition table](transitions.csv) covers every observed ending and start unit combination on 16,912 nonfinal boundaries. Shuffling right words within paragraph and word position gives 87.6 expected n → k contacts against 11 observed, 235.1 expected y → a against 48, and 244.6 expected r → a against 444. These directions hold in both sheet groups. The largest expectation among combinations with no occurrences was only 3.42. I found no convincing absolute prohibition in this table.

For generation I grouped starts into 16 classes. The model uses the opposite sheets' word inventory, hand and position counts, and the test layout's lengths. It draws complete words from the chosen class. The prefix-only version redistributes probability among a/da, o/qo and G/yG/oG/qoG while preserving each family's total. The local version also lets the previous ending change the family. The vertical version adds the earlier line-opening rule. The final version adds a specific adjustment after sh. Random sampling here measures what each model predicts across many possible texts. It makes no assumption that a scribe rolled dice.

| Statistic, percent | Observed | Hand and position only | Prefix only | Local + vertical | Also use sh |
|---|---:|---:|---:|---:|---:|
| d rule holds | 89.89 | 48.85 | 86.58 | 90.07 | 89.98 |
| Line-opening o/qo flips | 84.67 | 44.48 | 43.24 | 80.85 | 81.09 |
| a follows r | 17.70 | 5.20 | 8.26 | 17.28 | 17.00 |
| Word three starts q after sh at word two | 37.57 | 16.25 | 18.35 | 20.20 | 31.26 |
| Adjacent words identical | 1.18 | 0.72 | 0.73 | 0.69 | 0.72 |
| Adjacent words differ by exactly one EVA character edit | 4.09 | 2.70 | 2.72 | 2.68 | 2.70 |

These are medians of 40 runs per model on 2,229 fully readable lines. For the simulation q rule only, the earlier comparison uses l/n/r versus longer y endings. Prefix choices explain 0.098 of the 0.199 bits of improvement per start from knowing the previous ending. Changes in which family comes next explain the remainder. The models use many learned frequencies and a borrowed vocabulary. They do not produce the manuscript from a few instructions alone.

A check against other lines in the same paragraph, holding previous ending, previous sh status and next start class fixed, reduces the one-edit excess to 4.37% versus 3.82%. Also matching word position gives 4.63% versus 4.46% on a smaller subset. Local vocabulary differences may explain much of the generator's shortfall. This is weak evidence for literal copying between adjacent words.

## Reproduction

Run `python -B junctions/<script>.py` from the project root with NumPy and the project's local data. Each script prints the results in the adjacent text file. All figures are exploratory. The sample and sheet groups follow [the earlier paired-word study](../pair/FINDINGS.md). The alternative spacing analysis uses the same transcription. Hand labels and drawings are annotations. I inspected f1v as a layout example and did not re-transcribe the images.

| Code and summaries | Data |
|---|---|
| [restart](restart.py) · [results](restart.txt) | [Eligible words by physical segment](restarts.csv) |
| [layout](layout.py) · [results](layout.txt) · [copytest](copytest.py) · [results](copytest.txt) | [Drawing markers and ordinary spaces](drawings.csv) |
| [boundaries](boundaries.py) · [results](boundaries.txt) | [All eligible transitions](edges.csv) |
| [prefix](prefix.py) · [results](prefix.txt) | [Predictions](restorations.csv) |
| [switches](switches.py) · [results](switches.txt) · [randomize](randomize.py) · [results](randomize.txt) | [Main comparisons](switches.csv) · [Expanded comparisons](expanded.csv) |
| [simulate](simulate.py) · [results](simulate.txt) · [echoes](echoes.py) · [results](echoes.txt) | [Simulation metrics](simulations.csv) · [Artificial text](synthetic.txt) |
