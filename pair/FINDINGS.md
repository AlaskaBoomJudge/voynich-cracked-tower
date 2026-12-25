# How far does the opening pair reach?

**The most useful rule changes at the line break.** When a word could be written with `o` or `qo`, the opening of the previous line helps predict word one. The ending of word one helps predict word two. Word two in turn helps predict word three. I found little evidence that the opening pair jointly selects the spellings across the remaining line.

[Every disagreement](conflicts.csv) · [Held-out forecasts](forecasts.csv) · [Continuation swaps](swaps.csv) · [Previous prefix experiments](../layers/FINDINGS.md)

## A rule you can try on a page

These are EVA transcription symbols. For this test, take a word beginning with `o` or `qo` and hide the optional `q`. The rule guesses whether to restore it. It cannot tell you the whole word or identify in advance every place this choice will occur.

1. **At word one**, when the line above also begins with `o` or `qo`, predict the opposite. Across all 159 opportunities this works 135 times (84.9%). The more frequent answer would get 101.
2. **At word two**, after a word ending in `l`, `n` or `r`, guess plain `o`. After a word ending in `y` with something before it, guess `qo`. Abstain on other endings, including a freestanding `y`. This gets **498 of 648** (76.9%). Always guessing plain `o` gets 340 (52.5%).
3. **Continue along the line.** Applying the same ending rule to word two predicts 543 of 798 eligible third words (68.0%). Farther inside the line it gets 2,937 of 4,380 (67.1%). A preceding `sh` start can raise the odds of `qo` even after `l`, `n` or `r`.

On [f80v](../data/raw/beinecke_half/f80v.jpg), locus 18 begins `ychedy qol okaiin` and locus 40 begins `qokain ol cheeor`. The first ending changes from `y` to `n` and word two changes from `qol` to `ol`. Across the sample, among second words reducible to `ol`, the form `qol` occurs **15/29** after the longer `y` endings and **2/44** after `l/n/r`. One exception is `saiin qol shedy` at [f76r](../data/raw/beinecke_half/f76r.jpg), locus 53. Locus numbers refer to the transcription.

The pattern extends beyond this example. Matching the scribal hand and the entire following word after removing optional `q` leaves 323 cases in 52 comparable groups. The weighted rate of `qo` rises from **28.3% to 68.4%** between the two endings, a difference of 40.1 percentage points (sheet bootstrap interval 25.5 to 49.5). Merging uncertain spaces gives 519/680 correct for the simple second-word rule. On 102 eligible cases from shorter paragraphs the rule gets 70, only four above the majority answer. That sample is mostly Hand 3.

## What happens when the rules disagree?

Apply both rules at both positions. “Above” uses the same word number in the previous line of the paragraph, irrespective of physical alignment. “Previous” uses the preceding word in reading order, including the last word of the line above when predicting word one. Both rules must be applicable.

| Target | Both applicable | Above correct | Previous correct | Winner when they disagree | Each sheet half |
|---|---:|---:|---:|---|---|
| Word 1 | 108 | 90 | 50 | Above 53/66 | 25/31 and 28/35 |
| Word 2 | 252 | 92 | 198 | Previous 127/148 | 68/80 and 59/68 |
| Word 3 | 356 | 164 | 234 | Previous 137/204 | 72/109 and 65/95 |

With uncertain spaces joined, the first two results are 49/61 and 138/163. The disagreement cases are selected. In particular, always flipping the form above is a poor competitor at word two. Even copying the form above gets only 160/252 correct there. On shorter paragraphs the first two disagreement counts are only 3/5 and 15/23.

I also let separate statistical models learn the direction of each relationship. They saw the masked word, hand, section, Currier variety and paragraph position. Percentages are accuracy on the opposite 25 physical sheets.

| Target | Cases | Masked spelling and context | Add word above | Add previous word | Add both |
|---|---:|---:|---:|---:|---:|
| Word 1 | 696 | 73.6% | **80.0%** | 73.0% | 78.9% |
| Word 2 | 725 | 66.2% | 66.8% | **77.2%** | 76.7% |
| Word 3 | 859 | 64.6% | 63.3% | **70.1%** | 69.2% |

## Predicting the start without seeing any of word two

| Word one | Lines | Word two starts ch/sh | Word two starts q |
|---|---:|---:|---:|
| Ends in l, n or r | 1,236 | 51.1% | 5.2% |
| Ends in y, longer than y alone | 726 | 22.0% | 34.3% |
| Just y | 44 | 72.7% | 0.0% |
| Other | 277 | 25.6% | 8.7% |

The hand matters. After a longer word ending in `y`, the next word starts with `q` 14% of the time in Hand 1, 46% in Hand 2 and 37% in Hand 3. A model predicting `ch/sh` versus all other starts from word one and metadata scored 64.3% across all lines. Always guessing the majority class scored 60.8%. This is a much harder prediction than restoring a hidden `q`.

**The unusual position of word two survives.** Match the hand and exact preceding word, comparing word two to later nonfinal words from position four onward. The matched rate of `sh` rises from 8.4% inside lines to 17.9% at word two. For `ch` the rise is from 19.4% to 24.6%. The strongest `sh` increase follows `l/n/r` endings, from 11.0% to 24.1%.

## What word two tells us about word three

After a second word starting `sh`, word three starts with `q` in 143/386 cases (37.0%). After `ch` it does so in 83/508 (16.3%). Matching hand and the entire second word after `ch/sh` leaves a 14.2 point difference across 625 observations. For example, `shedy` is followed by `q` 34/52 times, `chedy` 17/39 times.

The same two features of **one word**, its start and ending, predict the next choice surprisingly similarly later on. The table restricts the following word to `o/qo` and reports the fraction with `q`.

| Previous word | Word three | Word four onward, excluding line ends |
|---|---:|---:|
| ch…l/n/r | 13/45 (29%) | 71/263 (27%) |
| sh…l/n/r | 30/48 (63%) | 61/99 (62%) |
| ch…y | 63/107 (59%) | 321/546 (59%) |
| sh…y | 106/137 (77%) | 303/415 (73%) |

A stricter comparison holds both adjacent remainders and hand fixed. Only 53 cases at word three survive, and the estimated `sh` advantage of 7 points has an interval from −19 to +45. The evidence cannot isolate an independent instruction to add `q` from differences in which words occur.

One possible longer link deserves caution. Matching hand and second-word remainder, the `sh`–`ch` difference in `q` rates at words three, four and five is +14.2, +0.1 and +8.0 points. Matching by paragraph instead gives +21.0, −5.1 and +3.2. The last interval spans −4.5 to +9.8. I would treat word five as an exploratory lead.

## Does the pair identify the rest of the line?

I took two lines in the same paragraph and asked which of two assignments of the continuations was right. The model learns relationships between written features on the opposite sheet half. Each test uses only the indicated target. For example, the test of word four hides word three. Chance is 50%.

| Target | Word one alone | Word two alone | Pair with interactions | Pair interval |
|---|---:|---:|---:|---:|
| Word 3 | 52.3% | **62.4%** | 61.6% | 59.2–63.6% |
| Word 4 | 47.1% | 50.8% | 49.4% | 47.4–51.6% |
| Word 5 | 48.9% | 49.5% | 49.0% | 46.6–51.4% |
| Mean spelling features from word 4 through penultimate | 49.2% | 51.8% | 51.5% | 49.6–53.3% |
| Last word | 51.5% | 49.0% | 50.3% | 47.9–52.6% |
| Word count | 54.2% | 55.5% | 57.0% | 55.2–58.8% |

Adding word one to word two changes third-word accuracy by −0.85 points (interval −2.3 to +0.5). Ordinary neighbors perform similarly. Word three alone identifies word four 61.0% of the time, and word four identifies word five 62.4%. With ambiguous spaces joined, the pair scores 60.1% on word three and 49.5% on the mean features of the later text. Separate models for restoring `q` and forecasting `q` or `ch/sh` also show no improvement in log loss at words three through five from adding the opening pair to the immediate predecessor.

**The word count result has a simple alternative explanation.** Guessing that the shorter opening pair in EVA characters belongs to the line with more words gets 59.6%. The same rule using words two and three gets 59.5%. Among 837 comparisons with equal opening character counts, pair accuracy is 53.2%. EVA character count is only a proxy for physical space.

Of 2,168 distinct openings, 2,079 occur once. Exactly repeated pairs produce 152 comparisons, with two identical third words and zero identical fourth words. At [f103v](../data/raw/beinecke_half/f103v.jpg), loci 2, 7 and 41, `daiin shey` continues with `qokal`, `chol` and `l`. A fixed lookup from the two words to a unique next spelling fails here. A key acting on variable underlying content could still yield different text.

## Scope and reproduction

The main sample contains 2,283 noninitial lines from 478 paragraphs of at least four lines in ZL3b P0/P1. Each has at least six tokens and five readable opening words. The default splits uncertain spaces. All figures refer to transcription readings. I reused the [existing sheet split](../review/sheets.py) in both directions, with 25 physical sheets per half and no shared sheet. The rules were chosen during exploration of this manuscript. Holding out sheets for model fitting cannot undo that selection.

Matched rates weight each group by n₀n₁/(n₀+n₁). The swap experiment uses all 7,372 unordered within-paragraph comparisons on 2,269 lines, weighting each by 1/(number of eligible lines in the paragraph − 1). Ties receive half credit. Its score uses the within-paragraph covariance of opening and target features on training sheets. These include starts, endings, length, exact and stripped forms, and glyph groups. The joint model uses all products of the two opening feature sets. Unreadable final words have an empty feature vector. The later-text mean discards word order. Intervals are descriptive 95% sheet bootstrap ranges, holding fitted swap scores fixed, without correction for multiple comparisons. The tests cannot rule out an arbitrary cipher, a device, or a relationship invisible to these features.

From the project root run `python -B pair/<script>.py` with NumPy, in the order below. Scripts print summaries. The linked text files capture the runs.

| Script | Results |
|---|---|
| [rules.py](rules.py) | [Rates, hand breakdowns, matched comparisons and sensitivity to spacing](rules_results.txt) |
| [conflict.py](conflict.py) | [Rule comparisons](conflict_results.txt) and [per-case predictions](conflicts.csv) |
| [forecast.py](forecast.py) | [Regularized logistic forecasts](forecast_results.txt) and [22,304 predictions](forecasts.csv). The mask task sees the remainder. The q and ch/sh tasks see no target letters. |
| [match.py](match.py) | [Swap results](match_results.txt) and [all swap scores](swaps.csv) |
| [checks.py](checks.py) | [Checks of saved rows, sheet separation, repeated openings and length](checks_results.txt) |

[common.py](common.py) loads the shared corpus and defines the sample. All files here are separate from the earlier analyses.
