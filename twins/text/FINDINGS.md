# One letter in two shapes? The test by counting (2026-12-25, Claude Opus 5.6)
> **CHECKED ([attack/REPORT.md](../attack/REPORT.md)): the numbers hold, the meaning is limited.** Different letters give the same numbers when words are built sign by sign or slot by slot, so "one letter" is not shown. Mix-ups by transcribers cannot be the cause for ch/sh, k/t and l/r. The lead "p = t with a following e written ch" is not shown either. Safe to say: these pairs do not act like two letters of plainly written Latin or Castilian.

**Attacked: holds with limits.** Owner's idea. Rules, one amendment and one late addition: [PROTOCOL.md](PROTOCOL.md). Picture: [twins.png](twins.png) (corrected after the attack); all rows, before the attack: [twins_long.png](twins_long.png).

**Answer: cannot tell, though the idea passed every check that could have sunk it.** ch/sh, k/t, p/f, cth/ckh and l/r do not behave like two letters of plainly written Latin, Castilian or German. They behave as one letter in two shapes would. But no pair of Voynich signs behaves like two ordinary letters, not even o/a or d/k, so the test cannot separate "one letter" from "two signs used alike".

## The measure
Blank the sign (chedy, shedy -> _edy). First guess the shape from place, neighbor signs, line, paragraph top, page and scribe. Then ask how much of the remaining doubt the rest of the word removes, on sheets not used for learning. 0 = nothing (one letter), 100 = all of it (two letters).

## Does it work on known texts? Yes
- **Planted twins** (free, by page, scribe, place, neighbors): nearly all 0 to 7. With strong word habits up to about 24. **Real letter pairs**, at the counts of ch/sh, k/t and l/r: 56 to 97, even e/i, u/o, m/n, b/p.
- Right calls at each pair's own number of uses, three books together (two Latin, one Castilian):

| Numbers of | Twins called one letter | Two letters called two | No verdict on two letters |
|---|---:|---:|---:|
| ch/sh, k/t, l/r | 95 to 97% | 81 to 84% | 13 to 18% |
| cth/ckh | 96% | 76% | 22% |
| p/f | 97% | 69% | 29% |
| m/g | 95% | 43% | 56% |
| cph/cfh | none | none | too few uses |

- The rest of the twins were called "one letter with word habits". Planted habits were noticed only about half the time.
- **The first cut-off failed** in the check books (only 52 to 69% of Bacon's letter pairs were called two). It was loosened before any Voynich score was seen. These percentages use the same books as the new cut-offs, so they flatter a little.
- **Independent check: three manuscripts whose scribes really drew one letter two ways.** Of 435 pairs of different letters, 380 were called two, 55 fell in between, none was called one. Of 11 real twin pairs, 4 were called one letter, one of them with word habits (round and straight r in two books, u/v, i/y), one fell in between (i/y in a German book, 43), and 6 got no verdict because place alone nearly fixes the shape, as with long and round s.

## The Voynich pairs (whole book, ZL; IT2a in brackets)
R = word frames found with both signs, against the number expected from one letter (1.00). Real letters: about .01 to .1. Other Voynich pairs: middle .76.

| Pair | Score | R | By the cut-offs | Verdict |
|---|---:|---:|---|---|
| ch/sh | 0.2 (0.2) | .98 (.97) | one letter; same in scribes 1, 2, 3 | cannot tell: one letter, or two used alike |
| k/t | 0.4 (0.4) | 1.01 (.99) | one letter; same in scribes 1, 2, 3 | same |
| l/r | 0.5 (0.5) | .95 (.94) | one letter; same in scribes 1, 2, 3 | same, with slight word habits |
| p/f | -0.1 (0.0) | .97 (.95) | one letter; scribe 3 too, scribes 1 and 2 too few | same |
| cth/ckh | 0.0 (0.0) | 1.07 (1.09) | one letter; scribe 1 too, scribes 2 and 3 too few | same |
| m/g | -0.7 (-0.5) | 1.00 (.70) | ZL one, IT2a no verdict | cannot tell; the two readings disagree on many g |
| cph/cfh | -5 (-4) | .92 (1.00) | no verdict | cannot tell, too rare |

- **Why the verdict is lowered:** the plan required 75% of the other Voynich pairs to score like two letters. None did: 54 usable pairs score about 0 to 25, half of them under 4. They can hardly all be one letter.
- **What does set the pairs apart (measure added after looking):** after all clues, 77 to 89% of the choice stays a coin toss for ch/sh, k/t, p/f, cth/ckh, l/r. The freest other pair keeps 57% (ch/cth, ckh/e), real letters mostly under 12%.
- **But fakes do that too.** Same figure for ch/sh and k/t: a nonsense text made by copying 89 and 100%, the Naibbe cipher, which carries real Latin, 84 and 81%. So free trading is no proof of one letter. In Naibbe the word still helps (score 8 for both), clearly more than in the Voynich.

## Merging whole words
| Pair | Different words that fall together, of 7,205 | If one letter | Other pairs of like counts, middle and highest |
|---|---:|---:|---:|
| ch/sh | 596 | 607 (582 to 631) | 58, 308 |
| k/t | 577 | 571 (544 to 585) | 47, 308 |
| l/r | 556 | 580 (557 to 598) | 58, 390 |
| cth/ckh | 97 | 90 (80 to 97) | 9, 38 |
| p/f | 95 | 98 (88 to 109) | 3, 17 |
| m/g | 26 | 26 (21 to 30) | 2, 7 |
| cph/cfh | 19 | 21 (17 to 24) | 2, 2 (only two pairs) |

So merging does what one letter would do, and far more than other merges. Latin e/i: 173 of 6,302. Pairs with the same place in the word collapse more anyway; the "if one letter" column allows for that, the last column does not.

## A third answer: two shapes with a small difference
- **Small word habits exist** for ch/sh, k/t and l/r: scores of .2 to .5 where luck gives 0. Examples: qo_ takes r 20 times, 49 expected; qo_eey takes t 41 times, 76 expected. These are weaker than our mild planted habits (2 to 3), and mostly vanish within one scribe.
- **Capital:** fits p and f, which depend on place. It does not fit ch/sh or k/t, whose choice stays mostly open after place is known.
- **Abbreviation mark (sh = ch + something left out):** if the plume always stood for missing letters, words with and without it should differ, as two letters do. That is not seen. An optional mark would look just like a second shape.
- **A mark that has nothing to do with the word** (accent, count, hidden signal) cannot be excluded.
- The known neighbor rules, such as fewer t after l, are allowed for here. They suit a second shape, but also two letters.

## Is p on top lines a dressed-up t or k? Not as a plain swap
Words with p on top lines against words with each other sign on ordinary lines. Paragraph-first words left out.
- **t is nearest (20, IT2a 23), then k (33, 33), then a wide gap to l (59, 57).** The other 13 score 66 to 96. So p belongs with the tall signs.
- **It still fails the test.** 95% of planted costumes score below 1, or below 8 if two letters share the costume. t on top lines against t elsewhere: 0.4.
- **Main reason:** e follows t 28% and k 39% of the time, but p only 1%. After p stands ch, 53%.
- **Lead, found on the fourth try, so weak:** treat e, ee, ch, sh and che after the sign as one thing, and p against t falls to 2.5 (IT2a 3.7), against k to 6 (7), while all others stay above 48. So "p = t or k, with the following e written as ch" is possible. "A separate tall letter with the same job" fits equally.
- **First word of a paragraph:** no costume of t or k (49 and 60). That suits the older finding that p looks added there.

## What this cannot tell
- Whether two signs *mean* the same. In numbers, codes or nonsense, different signs can also trade places freely.
- The Latin yardstick supposes plain writing. If the Voynich is not that, a low score loses its force.
- The two readings are the same pages, not two confirmations. A transcriber's mix-ups of look-alike signs would also push scores toward one letter.
- The copying fake may itself swap look-alike signs; its rules were not checked here.

**For the odds:** the test could have sunk the idea and did not. That is mild support, no more. It also says something about the whole text: in the Voynich the rest of a word tells little about ANY sign, once place and neighbors are known.

Files: lib.py (method), practice.py, cuts2.py, scribes.py, voynich.py, look.py, final.py, extra.py, costume.py, pe.py, pic.py; results in the .txt and .json files of the same names. judge.py/.txt and cuts.json belong to the first cut-offs.
