# Were the two newcomers treated fairly?
2026-12-26, Claude Opus 5.6. Attack on round three. New scores use 10 texts per match, so differences of 1 to 2 points mean nothing.

## Short answer
- **The low scores are real.** No fair choice I tried changes the top three on any board, or lifts the grille off last place.
- **One mistake is ours.** The grille's refit did not use the author's distance as the rules say. Fixing it gives 35.5, not 32.7. Still last.
- **The line maker was fed correctly.** Its author's published numbers come out the same to four digits.
- **Two unranked versions beat the ranked ones.** The findings must say so: the line maker's published setting (all three boards) and version 3 (two boards), and the grille's published numbers (34 tests).

## (a) The grille

**The author's claim holds.** Unedited program, 38,982 words, his parser, his 14 tests, his tolerances, the ZL file:
- Seed 42: 14 of 14, distance 0.47, as he reports.
- 200 other seeds: 13.63 on average (he says 13.68). 66% are perfect (he says 70.5%).

**Our text replacement works, with one small change we did not mention.** With 8-word lines, his numbers and two sections, it gives the same words in 10 of 10 runs. But for one section we also build the small shared word list from that one style. He builds it from the average of both. The unedited program, cut from its whole-book run and poured into our pages, scores 36.4. Our published row scores 36.0. So it does no harm.

**Why 14 of 14 there and 33 to 36 here?**

| Reason | What I counted |
|---|---|
| His limits are wide | On our pages they are 2 to 9 times our error width for the 12 two-sided tests. The other two only ask for "at least 3" |
| At book length, the real halves agree far better than that | h2: the grille is off by 0.22, the two halves of the book differ by 0.009. He allows 0.25 |
| His tests are easy to pass | The book's own words, shuffled inside each page: 11 of 14 |
| Size | Cut to 2,000 words the grille gets 9.4, and real stretches of that length get 9.1. At that size his tests cannot tell them apart |
| Letters or signs | With ch, sh, ee, ii and so on as one sign (his own function) it drops from 13.6 to 11.9. Our 34 tests in plain letters give 32.4 and 34.2, so our signs are not the cause |
| One style or two | No effect: 36.4 against 36.0 |

So the main reason is what is asked. His tests hardly look at which signs stand next to each other, or at whether the words exist. Ours do.
On our pages, with his own tests and limits: real half 13.0, skribe 13.2, Kestrel 12.6, published grille 10.9, shuffled words 10.2, our refit 10.2.
It gets 0 for paragraph tops because it has no paragraph rule. Full marks there would add 14 points. It would still be near the bottom.

**Our refit is flawed.**
1. **The distance was changed.** His rule for the two line-edge tests is "at least 3". We made it "within 1 of the real value". The real values in style B are 22 and 41. At the chosen settings those two tests make up 99% of the distance in B1 and B2. The search chased them and gave up the joins between words: 0.02 in B1, real pages 0.27, published numbers 0.15.
2. **One text per setting.** The winner is partly luck. In B1 the reported distance is 1.99. Five new seeds give 76.
3. **The part tables cover only 59 to 64% of real words**, and are fitted as if length did not steer the choice of parts. That matters little: a better match (made words use the parts as often as real ones) gives 34.9.

| Grille version | 34 tests | His 14 |
|---|---:|---:|
| Our refit, as ranked | 32.7 | 10.1 |
| Our tables, his published rates | 34.3 | 11.0 |
| Our tables matched on made words, his limits | 34.9 | 11.1 |
| **Our tables, his limits (what the rules promised)** | **35.5** | 11.2 |
| Published numbers | 36.0 | 10.9 |
| Unedited program | 36.4 | 9.7 |
| Published tables, rates searched with his limits | 38.0 | 11.3 |
| *Shuffled words* | *42.7* | *10.2* |

The detective is right 100% of the time on every one of them.

## (b) The line maker

**It behaves as reported.** I ran version 2 with the author's reader, halves (9,416 words learned) and setting. The fit target matches. All ten measures and the word length match his file to four digits. I did not rerun his slot order, period finder and other extra measures, so "6 of 7" is only checked where measures.py reaches: tie, words seen once and split words hit, near copies miss.

**What it learns from us is right.**
- Same number of lines and the same paragraph starts on all pages.
- 63 of 2,264 lines differ by a word or a sign. 34 to 72 words per match hold a joined sign that we count as one sign and he counts as several.
- The program does not use drawing gaps. Only his fit target does. We lose that in style A (232 and 265 gaps). It moves the target by 0.2 and 1.1 loss units. Changing the seed alone moves it by 4 to 5.
- Uncertain spaces count as spaces in both.

**His search is shaky on so little text.** It keeps the best of 450 single tries. The reported losses are 3.9 to 6.1. The same settings with 20 new seeds give 5.2 to 12.8. In B1 the published setting fits our learning pages better than the refit does (6.6 against 8.7). A careful pick (best 20 tried again with 10 seeds) changes little: 64.2.

| 34 tests / detective right | Refitted | Published setting | Published setting, big learning set |
|---|---|---|---|
| Version 1 | 63.0 / 99.8 | 59.3 / 100 | 60.5 / 100 |
| **Version 2** | **63.9 / 99.7** (ranked) | 65.0 / 99.0 | 63.9 / 98.4 |
| Version 3 | 61.5 / 97.2 | 64.2 / 97.7 | 66.7 / 97.9 |
| Version 4 | 62.2 / 99.6 | 63.3 / 99.5 | 61.0 / 99.4 |

Big = all paragraph pages of that style outside the judged sheets: 17,000 to 18,000 words in B, not 5,000. Version 2 refitted on it: 66.5 / 99.2 (author's search), 65.4 / 99.4 (careful).

**So the small learning set costs at most a few points.** In B, version 2 goes from 57 and 58 to 68 and 64. In A it does not gain. The rivals did not get more pages either.

**Which version is fairest to rank?** Version 2 refitted. It was named beforehand for a stated reason, and the refit has seen no judged page. The published settings were fitted on f106, f108, f111 and f112, which we judge.

| Line maker ranked as (their full texts) | 34 tests | Other people's tests | Detective |
|---|---|---|---|
| Version 2, refitted | 63.1, 7th | 13.6, 14th | 99.8, 14th |
| Version 2, published setting | 64.9, 7th | 12.3, 13th | 98.7, 11th |
| Version 3, refitted | 61.0, 10th | 9.9, 10th | 97.5, 9th |

The first three places stay the same on every board. Version 3 has a yellow card for copying in A2 but is not out. The best score I found anywhere (66.7) would be about 5th on the 34 tests, level with our echo and drift wheels.

## (c) What gives them away
Ranges over the four matches. "His own run" means no adapter of ours.

**Line maker, version 2**

| Habit | Real | Ranked | His own run (real there) |
|---|---|---|---|
| Top-line words, not the first, that start with p or f | 2 to 3% | 11 to 16% | 14% (2.8%) |
| Line starts with y, d or s before q, y, d or s (as in yqokchy) | 0.2 to 2.4% | 5 to 15% | 13% (0.4%) |
| Words with a sign pair never seen in the known text | 1 to 2% | 4.5 to 6% | 5% (1.1%) |

All three come from the program. It sets p or f in front of the word, where the book mostly has it inside. It adds a line-start sign without looking at the word. It swaps in random signs when it makes near copies. Without those copies, 4.9% falls to 3.3%. Version 3 repairs the second and third, not the first.

**Grille**

| Habit | Real | Our refit | Published | Unedited, whole book (real there) |
|---|---|---|---|---|
| Words ending in aiin | 11 to 13% | 1 to 2% | 0.2 to 1% | 0.5% (10%) |
| Words with strings like oo, aa, ao, ay, oy, oe | 2.5 to 3.4% | 22 to 29% | 20 to 25% | 23% (3%) |
| Words ending in n without i before it (chon, oen) | 0.2 to 0.9% | 0.4 to 2.4% | 10 to 12% | 11.5% (0.3%) |

All three come from the program. It joins word parts without asking whether they fit. Only 41% of its running words exist anywhere in the book. In our pages 21 to 36% of its words hold a sign pair the learning sheets never show. Our refit even mends the third habit.

## What should change in the text of round three
1. Say that the refit used a changed distance. Better: rank or show the corrected refit (35.5). It stays 16th.
2. Do not write "the refit is a gift". It made the grille worse. Quote 33 to 38 as its range.
3. Say that the line maker's published setting beats the ranked one on all three boards, and version 3 on two.
4. Do not say the 14 of 14 is wrong. It is right, for a different and easier question.

## Safe wording
"Both newcomers do what their authors report, on their authors' tests. On ours the line maker scores 59 to 67 whatever version, setting or learning set we use, mid-table on our 34 tests and lower on the other two boards. The grille scores 33 to 38 and is last. Our own refit of the grille was poor, but mending it does not move it."

## Not done
- His slot order, period finder and extra measures were not rerun.
- Versions 1, 3 and 4 were not refitted on the big learning set.
- New versions were not run on other people's tests, and places for them were not redrawn.
- In plain letters a few of the 34 tests lose their meaning, because they ask about ch and sh as signs.

Files: grille_own, grille_ring, grille_size, grille_refit, line_own, line_fit, line_var, swap, gaps, giveaways (.py and .txt); fair.py is the shared scoring.
