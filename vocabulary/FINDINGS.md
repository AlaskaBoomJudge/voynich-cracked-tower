# How small is the vocabulary under the prefixes?

**The common core gets much smaller. Most rare forms survive.** In 34,163 readable paragraph words, 137 original spellings suffice to cover half the text. Grouping three kinds of initial variation reduces that number to 75. Distinct forms overall fall from 6,888 to 5,893, a 14.4% decrease. A stricter experiment that removes only prefixes correctly guessed from local context gives 6,730 forms and requires 127 to cover half the text.

[Only correctly predicted edits](predictable.txt) · [All candidate edits](underneath.txt) · [Ranked families](families.csv) · [Word-by-word concordance](tokens.csv)

## Two readings of “predictable”

I used the same ZL3b EVA paragraph transcription and 25 + 25 physical-sheet split as the [previous work](../junctions/FINDINGS.md). This time I included all 3,957 P0/P1 lines on 204 pages, including the beginnings and ends of paragraphs and lines. There are 34,367 positions, of which 204 have readings excluded from the counts. Both text files preserve these positions. Uncertain spaces are split by default. The files reproduce the parsed words, with markup omitted. Joining each listed prefix to its remainder reconstructs the source word. A dot indicates an unchanged position.

The previous experiments found a tendency to choose certain spellings depending on the preceding word or the page layout. The same spelling can occur in several settings. To avoid relying on a single interpretation I made two versions.

**Predict each occurrence.** Hide the possible prefix, then ask a model trained on the other sheets to restore it. The model sees only the three classes below, the word's position, the preceding ending and the attributed hand. Counts shrink toward broader groups when examples are scarce. The model sees neither the rest of the spelling beyond its class nor the following word. It attempts all eligible positions, including unprefixed forms.

| Choice | Cases | Most frequent choice per class correct | Context model correct |
|---|---:|---:|---:|
| a or da | 3,813 | 2,070 | 3,219 |
| o or qo outside the tall-glyph group | 3,615 | 2,811 | 2,767 |
| k/t/p/f with no prefix, o, y or qo | 12,251 | 4,051 | 6,365 |
| Total | 19,679 | 8,932 | 12,351 |

The simple model does worse than the majority for the middle row. Many strong q cases from the earlier tests now belong to the four-way choice in the last row. The first file removes only nonempty prefixes the model actually got right, 7,017 of 12,365. A correct guess can be lucky. Requiring an estimated probability of at least 80% removes only 1,192. The model is a check on recoverability, not a way to decide the writer's intent. Since exceptions retain the original spelling, this version can split one spelling into several forms. The [forecast log](recovery.csv) records successes and failures.

**Group entire families.** This answers how far the vocabulary could shrink if the candidate spellings were alternative ways to write one form. Apply the same edit to every occurrence of a spelling, even where we cannot predict the choice. The stages are cumulative. Only the specified initial sequence is removed.

| Grouping | Distinct | Seen once | Forms covering 50% | Forms covering 75% | Top 100 share |
|---|---:|---:|---:|---:|---:|
| As transcribed | 6,888 | 4,678 | 137 | 789 | 45.0% |
| Remove d immediately before a | 6,809 | 4,620 | 131 | 763 | 46.0% |
| Also remove q immediately before o | 6,425 | 4,377 | 101 | 631 | 49.9% |
| Also remove o or y before k, t, p or f | **5,893** | **4,039** | **75** | **473** | **54.5%** |
| Sensitivity check adding d, y or s before ch/sh | 5,659 | 3,867 | 69 | 418 | 55.9% |

I kept the penultimate row for the dictionary and analyses below. The last row extends a line-opening observation to all positions. It is more speculative. EVA symbols are transcription conventions. A family is a spelling group. There is no translation or proof of equivalent meaning.

At [f116r, locus 48](../data/raw/beinecke_half/f116r.jpg) the broad rule gives

```text
source    sykar ain olkeey dainchey qokar chey dain y otan otain oly
prefixes  .     .   .      d        qo    .    d    . o    o     .
remaining sykar ain olkeey ainchey  kar   chey ain  y tan  tain  oly
```

The two occurrences of `ain` now agree. A form like `ainchey` illustrates the uncertainty about where the rule should stop.

## Did the edits really bring forms together?

- There are 635 groups containing multiple original spellings, covering 17,027 occurrences. Another 849 spellings simply receive a new name without merging with anything. In 937 groups the stripped form never occurs bare. Treat these as labels.
- Restricting merges to families where **at least two spellings occur in each sheet half** gives 6,358 forms. It still takes just 75 groups to cover half the text. Requiring a bare example in both halves gives 6,370 and 75. These support checks use both halves to choose permissible groups.
- For a separate predictive check, I learned the 75 most frequent forms on one half and counted their occurrences on the other, then reversed the halves. Coverage rose from **39.75% to 49.39%**. This test uses fixed groupings. It does not select families using the test vocabulary.
- To control for shorter strings I removed the same number of consecutive glyph units from the same word types, making the same edit to every repetition. Over 200 random placements the median result was 6,373 forms, 109 to cover half and 43.47% held-out coverage for the top 75. Removing from the end gave 6,198, 92 and 46.71%. Initial removal concentrates the common words more than either control.
- Of 5,966 occurrences whose exact spelling was missing on the other sheets, 798 now match a family there. Thus unseen vocabulary falls from 17.46% to 15.13%. The remaining 5,168 cases are a significant limit on compression.
- Fusing uncertain spaces raises the counts to 7,842 original and 6,832 grouped forms, with 183 and 103 covering half. Including all parsed loci, including labels, gives 8,052 and 6,913, with 155 and 84 covering half. These are different sample definitions.

## What is underneath?

The most frequent group is `aiin` with 1,243 occurrences, comprising 803 `daiin` and 440 `aiin`. It occurs on all 50 sheets. The four spellings of `kaiin` comprise 262 `qokaiin`, 204 `okaiin`, 75 `kaiin` and 41 `ykaiin`. The remaining common vocabulary has a striking structure.

I selected two frequent pairs of starts, k/t and ch/sh, and ranked what follows them separately on each half. The same twelve endings appear at the top in both halves. Every combination occurs at least three times on each half. Together these 48 forms account for **9,965 occurrences, 29.17%**. With uncertain spaces joined all 48 recur in both halves, covering 8,986 of 31,744 occurrences. The choice to highlight this grid is exploratory.

| Ending | k | t | ch | sh |
|---|---:|---:|---:|---:|
| edy | 444 | 286 | 486 | 416 |
| eey | 559 | 178 | 175 | 141 |
| aiin | 582 | 291 | 48 | 20 |
| ol | 208 | 162 | 374 | 176 |
| ey | 182 | 87 | 334 | 269 |
| eedy | 497 | 203 | 57 | 80 |
| y | 278 | 225 | 145 | 94 |
| ar | 364 | 248 | 75 | 30 |
| ain | 467 | 172 | 19 | 9 |
| al | 355 | 221 | 47 | 15 |
| or | 91 | 92 | 208 | 93 |
| eol | 139 | 59 | 160 | 104 |

**Why keep those four starts?** The ending `aiin` heavily favors k/t. The ending `ol` favors ch/sh. Even after accounting for the ending, hand, section and Currier variety, neighboring spellings and line position improve prediction of k/t versus ch/sh from 72.5% to 79.0% on opposite sheets. There is also a smaller improvement within each pair. This is diagnostic, with both neighbors visible. Grouping all four starts indiscriminately gives 5,093 forms and only 36 to cover half, but discards information that relates to adjacent words. Nothing here establishes that a wheel or a physical table was used.

## Why are there still thousands of rare forms?

Of the 4,678 original spellings seen only once, just 639 moved into a family occurring more than once. Only **42** joined families of at least ten occurrences. None joined a family of 100 or more.

I tried splitting each of the 4,039 one-off remainders into two pieces of at least two glyph units each. Both had to occur independently at least three times on the opposite sheets, without further stripping. This works for 1,414, including `kol + shol`. But Voynich spelling patterns make accidental matches easy. Reshuffling the continuations of these words while preserving length, sheet half and every position-specific adjacent glyph-pair count gives a median of 1,322.5 matches in 100 runs. Restricting simulated cases to those absent as a whole on opposite sheets gives a median of 29.8% against 35.0% observed. Requiring each piece ten times gives 716 observed versus a median of 728. This is not a reliable general rule for splitting the vocabulary. I left all these words intact.

## Reproduction

Run each script from the project root with `python -B vocabulary/<script>.py` and NumPy. The analyses use the existing parser and grouped glyph units. The two sheet groups share no physical sheet but come from the same manuscript. The rules were informed by earlier exploration. They have not been independently validated against a new transcription.

| Script | Results |
|---|---|
| [lexicon.py](lexicon.py) | [Counts by stage, spacing and hand](lexicon.txt), [families](families.csv), [tokens](tokens.csv), [broad text](underneath.txt) |
| [recovery.py](recovery.py) | [Prediction results](recovery.txt), [forecast log](recovery.csv), [selectively stripped text](predictable.txt) |
| [controls_vocab.py](controls_vocab.py) | [Deletion controls and sheet comparisons](controls_vocab.txt) |
| [grid.py](grid.py) | [Full grid](grid.csv), [tests of the four starts](grid.txt) |
| [pieces.py](pieces.py) | [Candidate divisions](singletons.csv), [reshuffling comparison](pieces.txt) |
