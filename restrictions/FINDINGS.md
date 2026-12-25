# What can follow what?

[Research index](../START_HERE.md) · [Methods and reproduction](METHODS.md) · [Same-line examples](same_line.csv) · [Generator comparison](short.csv)

**All five attributed hands avoid many of the same word boundaries.** The length of the word just written helps predict what comes next, even when we know its ending. I found much weaker evidence for a fixed sequence of operations such as “after editing the middle, change the beginning.”

Look at [f46r, transcription line 4](../data/raw/beinecke_half/f46r.jpg). All three readings agree on this passage from Hand 2.

```text
chol   kaldy     chckhy   qokaldy
```

The same `kaldy` appears twice, bare after `l` and with `qo` after `y`. Under our grouping, `ch-o-l` and `ch-ckh-y` are both three units long. This is an unusually clear example of a choice that also shows up in aggregate. These are EVA transcription labels. We do not know that the two forms have the same meaning.

## A shared preference with different strengths

I hid one hand at a time. In the other four I selected rare combinations of a word's last unit and the next word's first unit, relative to what was available on each page. I then counted those combinations in the hidden hand. Each test had its own list of 11–14 combinations.

| Hand held out | Ordinary spaces | Rare combinations observed | Mean after shuffling only within uninterrupted stretches |
|---|---:|---:|---:|
| 1 | 7,827 | 369 | 677.7 |
| 2 | 8,799 | 75 | 430.9 |
| 3 | 10,019 | 215 | 849.7 |
| 4 | 312 | 3 | 14.3 |
| 5 | 726 | 7 | 34.5 |

None of the 999 shuffles per hand went as low as the manuscript. The shuffle leaves each stretch's outer words in place. The finding also survived shuffling words of equal length within each page and position class, joining uncertain spaces, and changing transcriptions.

Nine combinations made every training list. One is `y → a`. The manuscript has 97 examples against 623.5 expected from page and position frequencies. Hand 4 has zero against 10.0. **Much of the evidence for Hand 4 depends on this one combination.** Removing it and one-unit words leaves 3 against 4.9 in the length-matched shuffle. Hands 4 and 5 each contribute only two physical sheets.

[All tests](held_out.csv) · [Selected combinations](rules.csv) · [Individual counts](by_hand.csv) · [Additional controls](controls.csv)

## The most revealing zero

At an ordinary space, none of the 221 standalone `s`, 156 standalone `l` or 112 standalone `r` tokens precedes a `q`-initial word in the primary reading. The reverse order occurs 66 times. A `q` follows 7 of 33 such tokens across a line wrap, all after `s`. Pooling these letters was an exploratory choice.

| Size of previous word ending in `s`, `l` or `r` | Next word starts with `q` | Share |
|---|---:|---:|
| 1 grouped unit | 0 / 489 | 0% |
| 2 | 28 / 1,303 | 2.1% |
| 3 | 139 / 2,623 | 5.3% |
| 4 or more | 458 / 5,321 | 8.6% |

Even when matching the **last two units**, page and next position class, the two-unit words had 27 such starts against 72.2 expected in the informative comparisons. On [f81r](../data/raw/beinecke_half/f81r.jpg), the third and fourth words read `ol ol` on line 4 and `oteol qol` on line 26. Both predecessors end in `ol`. All three readers agree.

Adding length to a predictor that already knows the final unit and the two position classes improved its probability scores in **each held-out hand**. The gain was modest, 110 bits across 9,736 spaces. Removing the singletons entirely still gave 71 bits across 9,247 spaces. Length could be standing in for a word family, a spacing convention or the amount of writing since a boundary.

**Is zero a ban?** Matching page, next position class and last unit gives 21.8 expected, with 203 of the 489 occurrences offering a real comparison. Joining uncertain spaces gives 0/202. IT gives 0/244. RF gives 3/438, all with uncertain spaces just before the single letter, and 0/343 when joined. Requiring the same pair in all three joined readings leaves 0/120, with only 3.0 expected. There is an actual `r qoikeey` in the RF circular text at f67r1.7. The claim is specific to running text and sensitive to word division.

Of the 489 cases, 91 are followed by a plain `o` start. Matching the exact next spelling apart from an optional `q` on the same page leaves just **one** informative singleton. The data cannot tell us whether the writer suppressed a prefix or chose a different word. When attaching an isolated letter to the following word, the combined spelling occurs in another hand more than expected. That advantage largely disappears when the next opening is held fixed. The evidence is strongest at the boundary.

[All isolated letters](isolated.csv) · [Reader agreement](agreement.csv) · [Exceptions](outside.csv) · [Length comparisons](lengths.csv) · [Prediction](length_validation.csv) · [Attachment test](attachments.csv)

## The choice of bare k varies within a hand

When a reduced word begins `k`, the written forms can begin `k`, `ok`, `yk` or `qok`. I excluded one-unit predecessors. In the last column I compared occurrences of the **same reduced word on the same page, in the same position class**, following words of the **same length**. Only groups with both endings and both spelling choices can distinguish the alternatives.

| Hand | Bare `k` after `l` | Bare `k` after `y` | Bare after `l` in informative groups, observed vs expected |
|---|---:|---:|---:|
| 1 | 38/198 | 196/511 | 1 vs 0.83 |
| 2 | 98/219 | 121/1,331 | 15 vs 7.53 |
| 3 | 131/311 | 110/1,224 | 25 vs 14.15 |
| 4 | 2/8 | 4/27 | Too little data |
| 5 | 9/24 | 23/104 | 1 vs 1.5 |

Hands 2 and 3 show a preference for bare `k` after `l`. In the separate same-line comparison, all nine nonoverlapping contrasts in those two hands went that way. Hand 1's raw rates and its single same-line example go the other way, but very few exact matches survive. A reversed rule for Hand 1 would be premature. Hands 4 and 5 offer too few matched cases to settle the question.

I also fitted separate spelling preferences using Hands 1 and 2, then compared their predictions on Hand 3. Both sides of [folio 58](../data/raw/beinecke_half/f58r.jpg), the only Hand 3 leaf marked Currier A in these data, favored the Hand 1 model. Of 22 Currier B pages in the same section, 20 favored Hand 2. The contrast survived alternative readings. In another section of Hand 3 only one page gave an informative comparison. Text variety, subject, location and hand remain hard to separate.

A counterexample on [f58v](../data/raw/beinecke_half/f58v.jpg) is especially clear. Line 31 has `okal qokeey` and line 38 has `qoky keey`. All three readings agree on both pairs.

[Matched comparisons](prefix.csv) · [Individual examples](k_examples.csv) · [Page scores](variety.csv)

## Does one edit dictate the next?

I paired triples from separate lines with the same written middle word, page and position class, then exchanged the final words. Every neighboring pair remains genuine. The challenge is to tell which two pairs originally went together. There were 16,956 such comparisons, many sharing words.

A model trained on the other hands using edit descriptions chose correctly on about 52% of the literal comparisons where it expressed a preference. Its probabilities scored worse than a coin flip. Shrinking its bets brought it close to even. Matching pieces of the two outer words did slightly better, with a small, uncertain gain. I found **no convincing shared prohibition on successive edits** in these tests.

One apparent prohibition made a useful test. Across 23,424 eligible triples, an interior substitution never led straight to adding a prefix to the complete middle word. Then I checked the text excluded from the hand comparison. On [f115r.20](../data/raw/beinecke_half/f115r.jpg), all three readings have `chockhy chedy qokchedy`. The first step keeps `ch` and `y`, replacing the inside. The second adds `qok`. That page's hand field is blank. The wider search found this one example in 24,793 readable paragraph triples.

[Paired comparisons](sequences.csv) · [Observed and exchanged counts](crossed.csv) · [Wider search](attachments.txt)

## What the generator learned

The original [line lab](../persistence/line-lab.html) distinguishes previous endings but usually treats a standalone `l` like a longer word ending in `l`. I tested a separate adjustment that sometimes drops `q` from `qo` after short `s/l/r` endings, using rates from the four other hands. It preserves every reduced word and allows exceptions. The lab itself is unchanged.

| Count per manuscript-sized run, Hands 1–3 | Manuscript | Original | Drop the same number at random | Use prior length |
|---|---:|---:|---:|---:|
| `q` after a singleton in this group | 0 | 26.7 | 23.6 | 1.6 |
| `q` after a two-unit word in this group | 28 | 76.9 | 67.8 | 28.3 |
| All selected rare boundaries | 659 | 858.6 | 847.5 | 841.2 |

These are averages over 32 generated samples. The generator still makes too few isolated `s/l/r` tokens, about 321 against 472. It also produces too many rare boundaries overall. Fixing the two targeted counts solves only part of the problem.

The simplest working hypothesis is that a writer could use the ending and approximate length of the previous token to narrow the next opening, with spelling preferences that vary between passages. This fits a learned writing convention. It leaves open copying, meaningful language, encoding and generation. The next useful distinction is whether measured pen distance predicts the choice any better than token length when readers disagree about spaces.

[Original generator runs](simulation.csv) · [Optional adjustment](short.py) · [Paired results](short.csv)
