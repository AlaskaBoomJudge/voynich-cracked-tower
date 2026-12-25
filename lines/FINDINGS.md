# Reading the left edge of the Voynich manuscript

**The first glyph group of a line carries information about the order of its neighbors.** A short rule describes one part of that signal unusually well. Among the first main scribe's lines, when two consecutive openings both belong to the o/qo family, the prefix switches in 118 of 120 pairs. This is a constraint on a small set of openings. It does not predict when that family will occur, explain what the words mean, or establish a cipher.

[Interactive wheel and printable discs](wheel.html) · [All adjacent pairs](pairs.csv) · [Numerical output](results.txt)

## A rule with two exceptions

Read the first token of the line above. If it starts with `o` and the new line will begin with either `o…` or `qo…`, favor `qo…`. Reverse that preference after `qo…`. These labels use EVA transcription. The Latin letters are conventional names for written forms.

| Group | Switches / eligible pairs | Rate |
|---|---:|---:|
| Whole sample | 183 / 207 | 88.4% |
| Hand 1 | 118 / 120 | 98.3% |
| Hand 2 | 47 / 64 | 73.4% |
| Hand 3 | 15 / 19 | 78.9% |
| Hand 1, first set of sheets | 56 / 57 | 98.2% |
| Hand 1, second set | 62 / 63 | 98.4% |

Only **207 of 2,386** adjacent pairs qualify, including 120 of 974 in Hand 1. Hand 1's examples span 64 pages on 25 sheets. In that hand, 73 of 74 eligible pairs starting with o go on to qo, and 45 of 46 starting with qo go on to o. The main difference in Hand 2 is that qo can repeat much more often. Hand assignments and sections overlap, so a difference by hand may also reflect section.

The [2024 Voynich Day discussion by Tavie and MarcoP](https://voynich.ninja/printthread.php?tid=4343) already describes vertical avoidance by o and q, including the anomaly on f10r. The interesting question here is how precisely that observation can predict order, and where it stops working.

### Three checks against the scans

- **[f108v, lines 16–19](../data/raw/beinecke_half/f108v.jpg)** gives `okeey → qokeey → okeey → qokeeol`. This is Hand 3. The first three openings retain the exact same letters after the optional q.
- **[f5v, lines 3–4](../data/raw/beinecke_half/f5v.jpg)** gives `qotcho → qotor`. This is the sole qo repeat in the Hand 1 sample.
- **[f10r, lines 9–10](../data/raw/beinecke_half/f10r.jpg)** gives `oykchor → oqot[o:a]r`. The lower opening contains an unusual extra o before qo. Both exceptions could end in the sequence qotor, but one has an ambiguous reading. I counted both as exceptions. Two cases cannot support another rule.

### Where the switch stops

In 4,999 randomizations I kept the eligible positions on each paragraph fixed and reassigned only the existing o/qo choices among them. The mean was 128.6 switches overall and 81.0 in Hand 1. No draw reached 183 overall or 118 in Hand 1. This controls for paragraphs with unusually many of either type. The pairs overlap, so treating them as independent coin flips would be misleading.

| Where the same test was applied | Switches | Rate |
|---|---:|---:|
| First word, consecutive lines | 183 / 207 | 88.4% |
| First word, next eligible opening after one or more intervening lines | 119 / 299 | 39.8% |
| Second word, consecutive lines | 110 / 262 | 42.0% |
| Third word, consecutive lines | 163 / 356 | 45.8% |
| Fourth word, consecutive lines | 148 / 346 | 42.8% |
| Second and third lines of short three-line paragraphs excluded above | 12 / 15 | 80.0% |

The interrupted pairs averaged 123.2 switches under reassignment. The strong pooled tendency is local to the immediately preceding opening. The controls have different symbol frequencies, so 50% is not a universal baseline. The short-paragraph check is small.

Does the rest of the first word decide everything? I grouped the lower openings by exact spelling after removing a possible initial q, hand, section and Currier variety. Twenty groups contained examples after both o and qo. Within those groups, **43/43** openings after o took q, compared with **7/32** after qo. These are pooled counts from a selected subset, with no independent claim of meaning or grammatical equivalence. A prefix choice is one possible explanation. Another is selection of an entire word whose opening fits the context.

## Reconstructing the order of four lines

Take a run of four eligible lines. Keep the outside two fixed. Score the three transitions for each of the two orders of the middle pair. Select the order with the higher sum of log weights. A tie earns half a point. This gives a 50% baseline. It does not require interpreting the script or predicting the next word from scratch.

I used the existing metadata-balanced split into two groups of 25 physical sheets. Each numeric model learned its weights on one group and scored the other, then reversed roles. For each opening pair its weight is (observed count + 5) / (expected count + 5). Expected counts come from uniformly reordering the lines in each paragraph. A paragraph with n eligible lines contributes 1/n for each possible directed pair of distinct lines. I grouped ch/sh as B and k/t/p/f as T, kept o, q, y, d and s separately, and pooled rarer starts. The ring treats rare starts as neutral.

| Model | Correct order, ties split | Gain over guessing in bits per choice |
|---|---:|---:|
| Penalize repeats only | 61.0% | 0.078 |
| One preferred step on a ring | 66.2% | 0.107 |
| Two-window ring | 66.6% | 0.113 |
| Separate weight for every opening pair | **68.3%** | **0.181** |
| Similarity of interior words one edit apart | 52.0% | −0.001 |

The last column uses the log score of the two orders normalized to sum to one. It penalizes confident errors. The transition table won 882 times, tied 172 times and lost 364 times across 1,418 overlapping windows. Resampling whole test sheets gives an approximate range of 65.6–70.9% for the fixed predictions. This does not account for all model selection. The small accuracy difference between the ring and the table is insufficient to establish a winning mechanism.

- On 509 disjoint windows with readable first words, the table scored **68.3%**.
- On 447 clean windows where all four groups differed it scored **68.0%**. Here repeat avoidance cannot choose an order.
- On 555 clean windows containing no q it scored **62.3%**.
- On matched windows using a separate table of frequent symbols at each position, the opening scored 69.9%, the next glyph group 53.8%, the start of word two 50.8%, and the last group on the line 51.0%.
- The opening table also picked the forward direction of 484 paragraphs 63.1% of the time with half credit for ties. Even closing each path into a loop to remove endpoint preferences yielded 60.2%.

Some striking directed pairs in the full sample are `d → q` (115 vs 70.9 expected), `o → q` (113 vs 64.6), and `q → ch/sh` (106 vs 49.7). In reverse, `ch/sh → q` occurs 54 times against the same 49.7. The order matters.

## Would a wheel with cutouts work?

I searched 720 circular orders of seven groups, fixing o at the top, and 15 possible pairs of distinct nonzero offsets per order. Some layouts are mathematically equivalent. The training score rewards the difference between counts and within-paragraph expectations under a smoothed count model. The two windows share one weight, repeats another and other moves a third. This lets a soft wheel make mistakes. A strict device allowing just two choices cannot generate the sample. **All 49 transitions between these seven groups occur.**

| Test on other sheets | Window hits | Expected hits from reordering |
|---|---:|---:|
| First half | 407 / 1,062 | 302.8 |
| Second half | 463 / 1,166 | 342.4 |
| Together | **870 / 2,228 (39.0%)** | **645.1 (29.0% of the observed denominator)** |

The two fitted masks differed. The [working wheel](wheel.html) uses a final fit to all the data for illustration. Its order is **o, q, y, d, T, s, B** clockwise, with windows one and five sectors clockwise from the pointer. It covers 900 pairs in that same data. Use **Print cutouts** for two paper discs. The windows summarize a pooled preference. For example, the s position offers B even though this particular transition is rare. The device captures some patterns and visibly fails on others.

To check for a longer rhythm, I generated 4,999 collections of alternative paths that preserve each paragraph's first and last openings and every directed neighboring-pair count. I compared single and paired repeats at distances 2–10 and 12 short motifs. Only 147 paragraphs had alternative paths in the simulations. The strongest apparent departure was a pair recurring four lines later (55 vs 41.5), but 34% of simulated collections had a deviation at least as striking somewhere in the search. The sequence d → q → B occurred 25 times against 25.6 under this stricter control. **No clear extra cycle emerged beyond the immediate transitions.** This test has limited power for short paragraphs or a wheel with hidden positions.

## Interpretation and limits

The best working hypothesis is a local preference on the left edge. A scribe could choose among alternative openings by looking up one line. A system that tracked the last eligible o/qo choice through intervening lines would predict a stronger effect after gaps. The broad similarity between nearby lines found in the [earlier review](../review/REVIEW.md) matters much less for the precise order of neighbors than the initial glyph does. A search by word position also found no strong peak in one-edit resemblance at the same ordinal position (4.08% vs 4.03% shuffled). Word indices are imperfect substitutes for physical alignment.

This work is exploratory. Grouping choices were informed by the whole text. The tests share material and are not independent replications. The two windows and the simple switch are **different models**. Neither establishes a historic device or says whether the words carried a message. A useful independent check would be to freeze the exact switch test and apply it to another transcription with separately verified physical line starts.

## Reproducibility

All scripts run from the project root with Python 3.12 and NumPy. The source is the local ZL3b transcription, primary P0/P1 lines. Paragraphs are separated by page and paragraph-start tags. Use paragraphs of at least four lines and exclude their first lines unless otherwise stated. The prefix test keeps literal token positions and skips unreadable or rare first tokens. The main wheel comparison follows the prior project's clean-token rows, which can promote a later word. The strict check excludes affected windows and scores 68.8%.

- `python -B lines/switch.py` and `python -B lines/export.py` reproduce the switch counts, matched remainders and CSV. The CSV retains unclear and ineligible pairs so the denominator is visible.
- `python -B lines/wheel.py`, `python -B lines/checks.py` and `python -B lines/cycles.py` run the ring search, order checks and conditional simulations.
- `python -B lines/prefix.py`, `python -B lines/bodies.py` and `python -B lines/spatial.py` contain additional exploratory comparisons. Prefix.py allows any upper q for its broad survey. The exact qo figures above use switch.py and export.py.
- `python -B lines/build.py` rebuilds the offline wheel with the three local scans embedded.
