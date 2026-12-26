# Are the round three boards right?
2026-12-26, Claude Opus 5.6. Attack on the judges, not on the programs.

## Short answer
- **The scores are right.** My own reader gives the same scores and places as board.json for all 16 programs.
- **Kestrel first: settled on two boards.** Outside lists: first in 99% or more. Detective: 100%.
- **Kestrel first on the 34 tests: on the line.** The battle's own method gives 95.1% on average, not 96%. Other ways of counting give 90 to 97%. Say "likely, not firmly settled".
- **"First on six outside lists" needs care.** It has the best score on all six. On adourish's list it leads the drift wheel by 0.3 points, 86.4 to 86.2. That is a tie.
- **Line maker v2 and the refitted grille do poorly. That holds.** But line maker v3 does much better than v2 on the outside lists: place 9.9, not 13.6. That must be said.
- **No leak found** in the newcomers' texts.
- **Places 4 to 11 are mostly ties** on the 34 tests and the outside lists.

## (a) The two new lists
**The values are right.** 48 texts of four programs (3 per match) were measured again. All stored values came out the same. The authors' code is used unedited.

**Settings.** We use 30 shuffles, adourish uses 100. We use other seeds than lingengyuan's 42. The average change is 0.1 error widths or less, except 0.27 for one test (intra_word_FL_given_M). M4 can jump: up to 2.4 error widths in one text.

**Paragraph breaks.** adourish leaves them out of M4 for the real book, but not for made texts. We use the made-text way for all. Fair, but M4 is then not his published number: it moves by 0.8 error widths on average, 9.4 at most.

**The same number twice** (match A1, all texts):
- M1 = h2_cond.
- adj_quasi_rep_pct = ed1_lag1_pct, twice inside lingengyuan's own list.
- M8 = share of words used once, already in three old lists.
- word_len_mean and adj_exact_rep_pct are in older lists too.
- Near-twins: signs per word, h1, h3.
- In all, 214 tests are 202 or 203 different numbers, and 194 to 196 if near-twins (correlation over 0.99) count once.

**Tests that say little here.** The judged halves have 3,850 to 5,496 words, not 1,700. The trouble is still real:
- **Line-end ratio, match A1: meaningless.** It only looks at signs that end 50 lines. On the judged half, final *m* ends 33 lines, so it is not seen. Target 1.7; the other real half has 5.6. Full marks run from -0.9 to 4.3. Shuffled words, with no line habits at all, get full marks. In A2 it is weak too. In B it works, but coarsely.
- **M9:** error eight times its value in A. Nearly everybody passes. No value in B.
- **M4, M7 in A, and word-length echoes at 5 and 10 words:** the error is about as large as the value, or larger. Nearly everybody passes.
- **excess_page_mi** cuts the text into 50 equal slices of 77 to 109 words, not real pages.
- These mostly add free points. They do not make the order.

**The board, other ways** (average place):

| Lists used | Kestrel | Next four | Line v2 | Grille |
|---|---:|---|---:|---:|
| All six | 1.0 | drift 3.3, big 3.9, echo 5.4, skribe 5.5 | 13.6 | 16.0 |
| Old four | 1.0 | big 3.2, drift 3.7, stream 4.8, echo 6.2 | 13.6 | 16.0 |
| Without adourish | 1.0 | drift 3.6, big 4.0, stream 5.1, echo 5.4 | 13.6 | 16.0 |
| Without lingengyuan | 1.0 | big 3.2, drift 3.4, stream 5.8, skribe 5.8 | 13.6 | 16.0 |
| Two new only | 1.0 | drift 2.6, echo 3.7, skribe 4.2, big 5.3 | 13.9 | 16.0 |
| Each number once | 1.5 | drift 3.5, skribe 4.7, echo 4.8, big 5.3 | 13.6 | 16.0 |
| Near-twins once | 1.7 | drift 3.7, skribe 4.9, echo 5.0, big 5.3 | 13.2 | 15.8 |

- With each number counted once, Kestrel is still first in 99% of redraws. It is then no longer first on every list.
- Other line makers in the place of v2: **v3 9.9**, v4 12.1, v2 published 12.3, v1 14.1. The published grille stays last.
- Kestrel is first on a single list in: Quadrada 100%, Markelov 92 to 96%, Beyer 87 to 92%, SachekDenis 66 to 74%, lingengyuan 57 to 65%, adourish 40 to 42%. Only the average is settled.

## (b) Kestrel against the skribe
**Why 96% and 94%?** Two reasons, both in the method.
1. **Random numbers.** The report used one seed and 2,000 redraws (95.9%). With 12 seeds of 5,000 each, the same method gives **95.1%** (seeds 94.7 to 95.8).
2. **Sheet draws.** The report has 6 draws of the judged sheets for A. The earlier attack had 20. With those I get **94.2%** (93.8 to 94.8).

**Two flaws pull in opposite ways.**
- 8 of 12 sheets drawn without putting back swing too little. The textbook fix is times 1.41. That alone gives 91.6%, or 89.8% with the earlier draws.
- Each draw uses only 3 texts. Their luck is counted as sheet luck. That makes the swings too large.

I measured the swings again: 29 different draws for A with 10 texts, all 3 for B with 40 texts. Both flaws fixed: lead 4.6 points, range -0.3 to +9.7, **ahead in 96.6%** (seeds 96.4 to 97.1). A bell-curve version gives 96.2%.

**Settled at 95%?** By the written rule, just barely (95.1%). It hangs on the seed and the sheet draws, and B has only three sheets a side. I would not call it settled. The lead comes from sign chains (+13) and stock of words (+15), which count the same for all sheets. The choice of tests is the largest source of doubt.

| Board | Lead of Kestrel | Ahead in | Settled? |
|---|---|---:|---|
| 34 tests | 4.6 points | 95.1% as in the battle, 90 to 97% other ways | On the line |
| Outside lists | 4.7 places (2.4 to 6.9) | 100% | Yes |
| Detective | 15 points (9.5 to 20.0) | 100% | Yes |

## (c) Same texts? Leaks? Real rows?
- **Ten of the eleven old programs: same texts.** Their numbers agree to rounding.
- **The drift wheel's texts are NOT the same.** All 160 were made anew and came out different. Cause: drift_wheel.py walks through a Python set of strings, and that order changes with every start of Python. The seed does not fix it. So 67.3 now, 67.4 before.
- **The detective row for the drift wheel still belongs to round two's texts.** I ran it on the new ones: 84.0 against 84.3. No place changes. The rules' words "with the same texts" are wrong for this one.
- **No leak through the layout.** All words in the layout are "x". I put other words there and ran all 7 newcomer versions in all 4 matches with the same seeds. All 28 files came out byte for byte the same. The same 28 also came out with the true layout.
- **No sign of judged words.** Words that stand only on judged pages make up 3.8% (A1) and 4.5% (B1) of line maker v2, against 4.6 and 5.1% for the skribe.
- Not covered by this: v2 with its published setting was fitted on pages we judge, as the rules say.
- **Real rows: right, with two notes.** (1) Five of the 34 tests are one-sided. Their zero point IS the other real half, so it gets full marks there for free. Without them it has 94.8, not 95.9 (Kestrel 87.7). (2) On the detective A1 = A2 and B1 = B2 for real pages. The four numbers are two.
- Real pages get 39.7%, under 50, because every second sheet was dealt to each side. Random deals gave 52 and 46% in round two. So "40%" is this deal, not "cannot tell".

## (d) A second detective
My own design. Pieces of about 100 words. It looks at whole words, word shapes and 20 plain numbers. Another learner (linear discriminant). 20 texts per match. Real sheets dealt at random give 49 and 50%, as they should.

| | Right | 95% range | Battle's detective |
|---|---:|---:|---:|
| Real other half | 35 | 29 to 41 | 40 |
| **Kestrel** | **49** | 43 to 56 | 72 |
| Skribe | 75 | 68 to 83 | 87 |
| Drift wheel | 80 | 75 to 88 | 84 |
| Line maker v3 | 89 | 85 to 94 | 97.5 |
| Line maker v2 | 92 | 88 to 96 | 99.8 |
| Grille, refitted | 100 | 100 | 100 |

- Same order. Kestrel is harder to catch than each of the others in 100% of redraws.
- **A detective with one extra fact turns this round.** It knows the learned pages and asks: can one of them pay for most of these words? It catches Kestrel **96.5%** of the time (94 to 99), the skribe 50%. This is the known page deal. The battle's detective does not look there.

## (e) Places 4 to 11
The whole order from 4 to 11 holds in 0.7% of redraws on the 34 tests, 1.9% on the outside lists, 23% on the detective. So do not read it as an order.

**34 tests**
- Places 1, 2, 3: Kestrel, skribe, pen-and-paper rules. Skribe over pen is settled as in the battle. So is place 3 over place 4.
- **Places 4 to 11 are one group of ties:** drift, echo, Jackdaw, line maker v2, big wheel, stream, E3, Markelov. Only the ends differ: drift beats big wheel, stream and E3.
- Line maker v2, place 7, could be anywhere from 4 to 12.
- Places 11 to 14 are ties too. 15 and 16 are settled.

**Outside lists**
- Place 1 is settled. Drift and big wheel (2, 3) are a tie. Drift does not firmly beat echo, skribe or stream either.
- **Places 4 to 7 are ties:** echo, skribe, stream, pen. Big wheel is not firmly ahead of them.
- 8 and 9 (E3, letter chain) are a tie. So are 10, 11, 12 (Jackdaw, syllables, shuffled).
- 13 and 14 (Markelov, line maker v2) are a tie. 16 is settled.

**Detective**
- 1 is settled. 2 and 3 (drift, skribe) are a tie.
- 4 (echo) is not firmly ahead of stream, big wheel or Jackdaw.
- **5 to 8 are ties:** pen, stream, big wheel, Jackdaw. So are 9 and 10 (E3, shuffled).
- 12 to 15 are near ties, all over 99%.

## Wording I would change
1. "Kestrel is first on all three boards. Its lead is settled on the outside lists and the detective. On the 34 tests, 88.7 to 84.1, it is likely (about 95%), not firmly settled."
2. "Best score on all six outside lists, but level with the drift wheel on adourish's."
3. "Line maker v2 does poorly. Version 3, not ranked, does better on the outside lists (place 9.9 against 13.6)."
4. "Places 4 to 11 are mostly ties."
5. "The drift wheel's texts were made anew."
6. "Kestrel is easy to catch for anyone who compares its pages with the learned pages (96.5%)."

## Not done
- No new sheet draws for the outside lists. They still use 6 and 3 draws of 3 texts.
- The twelve sheets a side are all there is. B has three. No method fixes that.
- The rule that picked the 34 tests was not checked again.
- The refit of the newcomers was not searched again. The hard detective and the battle's own second detective were not rerun.
- I read no further text from the two projects online.

## Files
[lists_a.txt](lists_a.txt), [authors_a.txt](authors_a.txt), [redraw_b.txt](redraw_b.txt) (also ties), [lead_b3.txt](lead_b3.txt), [same.txt](same.txt), [same2.txt](same2.txt), [leak_c.txt](leak_c.txt), [detective_d.txt](detective_d.txt), [small.txt](small.txt). Each has its script beside it.
