# Letter tables and wheels: Kabbalah and Llull (2026-12-24, not attacked)

**Attacked afterwards and corrected: read [the corrected version](../FINDINGS.md) first.**
**Answer: strict tables and turning wheels do not show in the Voynich.** Neighbouring words are not rearrangements of each other, do not step through a fixed circle of signs, and combinations are used very unevenly. Free letter play without a system is not tested by this and stays open. No reading is proposed.

## 1. History
**From pages I read**
- Llull (about 1232 to 1315) used nine letters, B to K: pairs in a half square, threes on three circles turning on one centre ([Stanford](https://plato.stanford.edu/entries/llull/)). His Table of 1293-94 lists 1,680 combinations ([Quis est Lullus](https://quiesramonllull.narpan.net/en/node/51)) in 84 columns, written out in a fixed order: *bctb, bctc, bctd, bdtb...* ([Ars Magna, part 5](https://lullianarts.narpan.net/Ars-Magna/5.htm)). Each group was to be reasoned about, not read as a word.
- 231 gates: every letter is paired with every other, in alphabet order ([summary](https://www.emol.org/kabbalah/231gates/combinations.html)). The printed charts seen there go back to an 1889 edition ([Eleazar of Worms page](https://emol.org/kabbalah/seferyetzirah/commentaryeleazar.html)).
- Abulafia (1240 to after 1291) worked in Italy and Sicily and had pupils there ([Wikipedia](https://en.wikipedia.org/wiki/Abraham_Abulafia)). A parchment copy of his book of circles, Italy, 14th/15th century, 81 leaves, has 10 ringed inscriptions and 128 further circles ([Braginsky B251](https://www.e-codices.ch/en/list/one/bc/b-0251)). So such books existed in Italy at about the right time, in Hebrew.
- A modern blog gives his order for rearranging a word: each letter takes the lead in turn ([blog](https://blog.klipse.tech/aboulafia/2026/07/06/a-13th-century-enumeration-algorithm-ignored-for-700-years.html)). The full lists there are pictures I could not read.
- Lullism had centres in France, Mallorca and Italy in the 1300s; in the 1400s teachers trained in Barcelona worked in Bologna, Venice and Padua ([Wikipedia](https://en.wikipedia.org/wiki/Lullism)).

**Not confirmed from a page I read** (search extracts only, or nothing found)
- Abulafia's tables of a running letter with the letters of the Name and five vowels, said to be 50 entries each.
- Giovanni Fontana, Padua, about 1430: a memory device of five alphabet wheels that spells five-letter words. If true, this is the closest Latin parallel in time and place.
- Arnau de Vilanova's Latin tract of 1292 on the letters of the Name.
- Anyone writing in Latin or a vernacular who knew Abulafia's method before the translations made for Pico (1480s). I found no such case; that is not proof there was none.
- Long running texts of combined letters. I found tables, circles and instructions, never a long book of continuous "words" without explanation.

## 2. Practice
Eight table texts were built from this: plain gates, gates with vowels, name permutations, name with running letter and vowels, Llull's table, wheels turned like a counter, wheels turned together, and a freer meditative kind. **All eight were found** in all three page layouts, usually with very large scores.
- The step test also rises in ordinary languages (z up to 17.7), so the mark had to be high: 17.2, 15.3, 17.3. Two repeat runs of Spanish and Italian just passed it (17.7, 16.0), so the mark is slightly leaky. The Voynich stays far below it.
- **A fault was found after a first look at scribes 1 and 2** (some "best circles" were not real circles). All step runs were repeated; nothing changed in the verdict. Three amendments are in [PROTOCOL.md](PROTOCOL.md), the faulty output in with_bug/.

## 3. Main test
| | Scribe 1 | Scribe 2 | Scribe 3 | Tables |
|---|---:|---:|---:|---:|
| Rearranged neighbours (1 to 3 words apart), found / expected on a shuffled page | 9 / 5 | 2 / 4 | 8 / 4 | up to 33,700 |
| The same, expected from word frequency alone | 4 | 4 | 3 | |
| Best fixed circle, z on unseen pages (mark) | 4.4 (17.2) | 10.1 (15.3) | 8.5 (17.3) | 42 to 192, name permutations 3 to 5 |
| Evenness of combinations (1 = luck, below 1 = dealt out evenly) | 47 | 100 | 79 | 0 to 3; Llull 12 to 14 |
| Same word again within 10 words, against a shuffled page | 1.14 | 1.29 | 1.31 | strict tables about 0 to 1; meditative 5 to 13 |

The second transcription (IT) agrees: 12, 3, 7 rearranged pairs; z 4.9, 11.6, 8.5.

**Smallest effect we would have caught** (at least 9 of 10 planted texts):
- words that rearrange the word before: 0.2% of words, about 20 per scribe (the lowest tried);
- one part stepping on in a fixed order, rest of the word copied: 5% of words (3% for scribes 2 and 3);
- one part stepping on, rest of the word free: 15%. At 10% we would mostly miss it;
- unbroken runs of 20 table words: 5% for scribes 1 and 2, 10% for scribe 3;
- evenness: weak, it notices only when nearly the whole text is table (seen in 7 to 8 of 10 at 95%). The Voynich's uneven use speaks against pure tables only.

**A small leftover.** In scribe 2 the first signs of neighbouring words follow a one-way pattern slightly more than in letter chains that copy the join between words (10.1 against at most 7.9 in 30 chains; IT, beginnings: 11.6 against 8.8). It is below the mark and smaller than in Italian or Spanish. Looked at afterwards: it is mostly *s* before *a*, *d* before *S*, *S* before *q*, *q* before *o*, also away from line starts and ends. That is a general liking for some neighbours, not evidence for a wheel, but a weak wheel in under about 15% of words cannot be excluded.

## 4. Known facts: free, needs a rule, contradicts
Sixteen figures per text ([facts_1.txt](facts_1.txt), 2, 3); matched = inside the range of the three scribes, widened by a quarter. Unfitted tables match 3 to 6, letter chains 13 to 14, self-citation 11 to 13, Naibbe 11, languages 4 to 7.

- **Free:** few signs (we set the number), look-alike kinds of word, average length, no tie over line ends (there is no tie at all, except in Llull's table and some others). Low next-sign uncertainty in most wheel and vowel tables, at the upper edge.
- **Needs an added rule:** strict order of signs (wheels nearly give it, 79% against 85 to 90%; permutations and gates do not, 50 to 68%), spread of word lengths, many common and many rare words (Zipf), the join inside lines, line-start habits.
- **Not reached even with our rules:** line-end habits; spelling that drifts between nearby pages (separate wheels for each page did not do it); the full spread of lengths. The A/B styles were not modelled: each scribe simply got his own wheels.
- **Contradicts:** rearranged words are the heart of the name practice and are at chance here. All combinations before any repeat: here words come back sooner than chance. Doubled words (7 to 9 per 1,000): strict tables never make them.

**Fitted wheels** use the scribe's own beginnings, middles and endings with their frequencies, and his own join and line-start figures, so matches count for little. They reach 8 to 10 of 16 bare and 9 to 12 with rules, less than a simple letter chain. The number of parts and wheels a page was set on scribe 1 only. **The best setting had no stepping at all.** Letting one word in ten step on in order made the fit worse (9 of 16) and the step test caught it at once (z 17 to 22).

## 5. Limits
- Only regular systems can be seen: a fixed order, neighbours up to 3 words apart, the ten commonest signs or parts in seven places. A key order that changes every page, tables read down columns or at random, and free improvising would be missed.
- One-notch-per-line wheels were left to ../../ventence.
- My table texts follow short modern descriptions, not the manuscripts.
- Looks: 24 step looks x 3 scribes x 2 transcriptions, 3 anagram distances, 2 evenness figures, 16 facts, 1 follow-up.
- Suggested odds: strict tables or wheels, clearly down. "Meaningless letter play by feel" does not move.
