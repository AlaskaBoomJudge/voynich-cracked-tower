# Are Voynich words letter numerals? (2026-12-24, Claude Opus 5.6, not attacked)

**Attacked afterwards and corrected: read [the corrected version](../FINDINGS.md) first.**
Rules: [PROTOCOL.md](PROTOCOL.md). Sister study: [../../numerals/](../../numerals/) (Roman numbers and book codes; its blind slot program is used in part 3).

**Short answer: not as described.** Numbers with one sign (or sign group) each for units, tens, hundreds and thousands do not fit the words, and fit no better than random words from a letter chain. Letter sums give far too few different words. Numbers with several spellings per digit are not excluded, but they no longer explain anything a letter chain does not.

## 1. Shape
Share of unseen running words (in brackets: distinct words) that obey the best slots found:

| Text | Hebrew letters, with thousands | 3 slots, any 9 sign groups each | 4 slots, any 9 groups each |
|---|---:|---:|---:|
| Hebrew 1-999 / 1-9999 | 98 / 98 | 97 / 8 | 100 / 98 |
| Greek 1-999 / 1-9999 | 96 / 46 | 100 / 7 | 100 / 100 |
| Roman 1-999 | 96 | 100 | 100 |
| **Voynich 1, 2, 3** | **57, 57, 56** (20 to 22) | **53, 59, 47** (12 to 15) | **72, 81, 72** (33 to 37) |
| Letter chains of 1, 2, 3 | 58, 49, 62 (18 to 21) | 55, 56, 48 (11 to 14) | 75, 77, 72 (31 to 35) |
| Self-citation | 55 (16) | 47 (13) | 69 (35) |
| Naibbe cipher | 48 (19) | 43 (11) | 77 (49) |
| Hebrew, Latin, German texts | 27, 19, 22 | 25, 9, 16 | 41, 21, 33 |
| Voynich, signs shuffled in the word | 17 to 24 | 12 to 19 | 25 to 36 |

- Practice passed. The mark for numbers was 90%. In the most generous version the Voynich lands in the "close, needs an added rule" band (72 to 81%), but so do the chains; no scribe leads his chain by 5 points.
- **Signs needed.** A real system needs 9 forms per slot. With 4 slots the Voynich needs roughly 18 to 27 per slot to reach 90% of running words, and 40 or more for 90% of distinct words ([need.txt](need.txt)). The chain needs the same. In the strict version, one letter per value, Hebrew needs 22 signs and Greek 27; 18 to 20 signs already make up 99% of the Voynich, and the same signs (o, d, C, l, y) are wanted in several slots.
- **Word length** fits numbers in the thousands (Voynich mean 4.1 to 4.7 signs; random numbers up to 9,999: Hebrew 2.6, Roman 5.2). Letter sums in Hebrew style are too short (2.0 to 2.7).

## 2. Letter sums (gematria)
Facts met out of 16 (two others failed practice and are not counted):

| Text | Hebrew number | Roman number | Voynich-style digits |
|---|---:|---:|---:|
| Hebrew gospel sums | 4 to 5 | 6 to 7 | 7 to 10 |
| Latin herbal sums, a=1 to z=23 | 5 to 6 | 7 to 8 | 6 to 8 |
| Latin herbal sums, 1-9, 10-90, 100+ | 5 to 6 | 6 | 7 to 8 |
| Random numbers up to 9,999 | 9 to 10 | 7 | 10 to 11 |

Yardsticks: letter chain 10, self-citation 10 to 12, plain Hebrew 7 to 9, plain Latin 5 to 7. Random numbers do as well as letter sums or better, except in Roman style. The Voynich-style digits borrow their signs, sign groups and commonness from the Voynich, so their matches on sign order, sign count and length are worth little.

| Fact | Letter-number words |
|---|---|
| Strict order in words, look-alike words | **Free.** But sums in Hebrew style are too strict (0.997 or more against 0.85 to 0.90), and nearly every number has a twin (98 to 100% against 86 to 88%) |
| Few signs | Free in Hebrew style (22). Roman has too few (5 to 7) |
| Zipf curve, share of common words | Mostly free for sums (inherited from the text), but with a=1 to z=23 the 100 commonest cover 92%, too many; for random numbers it comes from the choice that small numbers are common |
| Word-end to word-start tie, stopping at line ends; line starts and ends | **Added rules.** Tie 0.00 to 0.03 bits against 0.14 to 0.26; line habits 0 |
| Doubled words | Sums mostly too few (0.4% against 0.7 to 1.0%); only the plain Latin sums reach it |
| Spelling differing from page to page | **Added rule**, a drifting notation: 1.2 to 2.2 times chance against 3.0 to 4.8 |
| A/B styles | **Added rule.** Two different books differ by 0 to 3, scribe 1 from 2 and 3 by 22 and 21 ([ab.txt](ab.txt)) |
| Number of different words | **Contradicts** sums: about 180 or 750 to 820 against 2,400 to 3,300. Several spellings per number would be needed |
| Weak word order | **Contradicts** sums of running text: 0.25 to 0.41 bits against 0.09 to 0.13 |

**Reading back.** 3,874 Hebrew words fall on 810 numbers, 3,254 Latin words on 821 (or on only 180 with a=1 to z=23). Always taking the commonest word would restore 53%, 64% and 42% of the running words, for someone who already owns the word list. Without it, a letter sum cannot be undone. Context would help; not tested.

## 3. Number system or strict spelling?
Tested on 24 number lists and 15 other texts. Four of seven signs sorted unseen texts well enough (88 to 90%): digits evenly used, every combination used, slots predicting better than a letter chain, digits even in running words. Independence of slots just missed (79.6%), and "empty is as common as any other digit" (79%) and "no missing pairs" (63%) failed.

**All four say "not a number system" for all three scribes.** Evenness 0.31 to 0.34 (cut 0.78; most number lists 0.8 to 1.0), 0.21 to 0.22 in running words (cut 0.66; Benford-like natural numbers 0.4 to 0.7). Of every 100,000 combinations their slots allow, about one or fewer is used in the sample; most number lists use a tenth or more. On all of this the Voynich sits with its own letter chain and self-citation.

Caution: 3 of 24 true number lists were also misjudged on most measures. One, book places in Greek style, looked just like the Voynich, because the blind search missed its slots. The direct search of part 1 does find Greek numbers (100%), so the two parts are needed together. Korean syllables, the only real strict spelling here, were called numbers by some measures: even digits alone do not prove numbers.

## What stays open
- Numbers with two or three spellings per digit, or a notation that changes by page. The shape test cannot tell these from a letter chain.
- Mixed radix, more than 5 slots, multiplicative signs (thousand marks), or words that are only partly numbers.
- One text layout per source, ZL reading only, 2 random splits, no error bars on the shares.

## Looks at the Voynich
Shape: 3 scribes x 10 slot plans x 2 splits, plus 60 fits for the digits-needed table. Facts: 18 per scribe, and again on half samples in practice. Number or spelling: 7 measures x 3 scribes. A/B: 3. No theory odds changed here. No readings.
Changes made on the way (all in the protocol): a bug with one-sign words mended; the mark for the tie over line ends raised from 0.02 to 0.03, because scribe 3 himself scored 0.025.
Files: `texts.py`, `shape.py`, `need.py`, `gem.py`, `ab.py`, `tell.py` and their `.txt` outputs.
