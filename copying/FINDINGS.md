# What Markelov's copying program can and cannot explain
2026-12-24/25, Claude Opus 5.6. Attacked: holds with limits. One transliteration (ZL). Rules, and where I departed from them: [PROTOCOL.md](PROTOCOL.md). Picture: [scorecard.png](scorecard.png).

**All credit for the program goes to Andrey Markelov** ("Copying is all you need", paper 10.5281/zenodo.25258711, code 10.5281/zenodo.25258611 and github.com/amarcus/voynich, MIT). He published code that runs and gives his numbers, and he states its limits openly. That is what made this check possible.

![scorecard](scorecard.png)

> **CHECKED by a second agent: holds with limits. This box replaces the text below where they differ.** Details: [attack/REPORT.md](attack/REPORT.md)
>
> Andrey Markelov wrote a program that imitates a scribe who copies words from one real Voynich sheet and changes them a little. It matches all 19 features he chose on his 12 test sheets, and we could repeat that. We tried 21 other features. It does well on the stock of words: how many different words there are, how fast new ones appear, and how rare words resemble common ones. A simple letter-by-letter fake that sees the same single sheet does clearly worse. The program misses other things. In the book, words and lines close together are somewhat alike, but in the program they are not. The signs that meet across a space are mostly the wrong ones. The line layout is off too: p and f do not run along the top line of a paragraph, lines do not avoid the first sign of the line above, and far too many lines start with y, d, s or t (75%, against 36% in the book's test sheets). So this kind of copying can explain a good part of the word stock, but this version does not explain how words and lines are arranged. A better copying program might. This says nothing about whether the book has meaning.
>
> - **His own result stands: 19 of 19 on his test sheets**: holds. Rerun with 40 fresh texts: 19 of 19. On a second reading of the same pages (IT): 18 match, 1 near. The changed scribe gives exactly his text when no option is switched on.
> - **On 21 outside features it matches 13, is near on 3 and misses 5**: holds, but the exact count is loose. The count moves with the random numbers: 13/2/6 in my 40 texts, 14/3/4 on IT. The pass mark is lenient towards the program. Scored against 200 of its own texts, the book falls outside the program's normal range in 9 of 21 tests, not 5. The book's total distance is 133; the largest of the 200 program texts is 24. Give the kinds of failure, not the score.
> - **Which signs meet across a space is wrong in the program**: holds, the firmest miss. Own code: book 0.83, program 0.24, z -5.5. Halves swapped -5.3, uncertain spaces joined up -4.4, IT -5.2. One real sheet can only show part of the pattern (the model page itself reaches 0.55), so the fair gap is 0.22 against about 0.55, not only against 0.83.
> - **Nearby words and lines are alike in the book but not in the program**: holds, but modest on his pages. With edit distance instead of shared sign pairs: words 2 to 5 apart z -3.0 (halves swapped -3.7, IT -3.3), next line -2.8 in both halves. Without paragraph top lines these fall to -2.0 and -2.9 for words, -2.0 and -2.4 for lines, so part of the gap is the p/f top line counted twice. The study's other page groups show the gap more strongly.
> - **The program has no p/f along the top line and does not avoid the first sign of the line above**: holds. Own code: top line z -5.3 and -9.4, line above +3.3 and +4.9 in the two halves. The study says openly that the program has no rule for these.
> - **o and qo take turns: 31% in the program against 96% in the book**: fails as worded. The test counts steps between an o line and a qo line. The book has 57. A program text has 1.8 on average, and 34 of 100 texts have none, where the formula gives 50% by itself. It cannot judge taking turns. The real miss is that the program hardly ever starts lines with o or q (6% against 40%).
> - **Line starts are among the passes**: misleading: a larger miss was overlooked. The hand-made rule leaves y, d, s or t at the start of 75% of ordinary lines. The book has 36% on the test sheets (z +7.0) and 51% on the sheets he fitted (z +3.9). His measure sees only how strongly line edges differ, not which signs stand there. I found this after seeing the o/qo result, so it was not a planned test.
> - **A simple letter chain does as well (14 of 21), so the program does not beat an older kind of fake**: fails as a fair comparison. The chain learned from 12 real sheets, the program was given one. A chain that learns from the same single sheet matches only 12 of his 19 and 8 of the 21. On equal material the program is clearly better.
> - **The program explains how words are built and how many there are**: holds as 'matches', not 'explains'. The word-stock passes mean something: a one-sheet chain fails new words (-6.6), words that make half the text (-4.6) and once-only words (-3.0), and unchanged model words fail too. But the program starts from 361 real words. Passes on two-apart, start changes, order of first signs, t after l and first words minus first sign show little, because almost any fake passes them.
> - **Line starts: undecided, the book lies between adding signs and choosing existing words; half and half fits**: undecided holds; drop the half-and-half lead. The test used a program that marks 74% of lines against the book's 44%. At the book's rate, always adding fits the share of unknown first words (z +1.3) and the page measure, but fails on the second sign (-4.6) and plain ch/sh (+3.1). Always choosing existing words fails at every rate tried.
> - **Refitting repairs his features for scribe 2 but not for the star list**: holds. No leak found: the refits read only the fitting half. My longer search for the star list (15,360 texts) improved the loss from 89 to 73 and levelled off, still 13 of 19 and 12 of 21. Bathing with a longer search: 19 of 19 and 13 of 21. Scribe 2 rests on two judging sheets per group, so that part is weak.
> - **The tests were fixed before the scores were seen**: no sign against it, not fully checkable. File times fit: the protocol was created in the same second as the first scoring output. But it was overwritten later and no early copy was kept. One measure was changed after scores were seen, which is stated and leaves the verdict the same. The tests come from features this project already knew to be strong, so 21 of 21 for the book's own half is no surprise.
> - **Wording is fair and says nothing about meaning; the picture is right**: holds, small fixes needed. Credit is clear and nothing is claimed about meaning. The picture agrees with the text, but the letter chain column should say it learned from 12 sheets, and the o/qo row needs a new name. The DOI in FINDINGS and PROTOCOL (25258611) differs from the one in his README (25258711) and should be checked.
> - *Later check:* both DOIs are right. 25258711 is the paper, 25258611 the code.
> - *Picture:* since the check, the letter chain column shows the one-sheet chain (8 of 20) and the o/qo row is gone.

## Short answer
- His result stands: 19 of his 19 features match on his 12 test sheets.
- On 21 features he did not fit, the program matches 13, comes near on 3 and misses 5. The book's own other half matches 21 of 21, so the misses are not caused by strict tests.
- A simple letter chain matches 14 of the same 21 (but only 14 of his 19). So the program does not beat an older kind of fake on the outside tests.
- None of 100 further program texts lies as far from the program's average as the book does (book 133, the program's own texts mostly under 20). On his 19 the book is not unusual (12 in 100 lie as far).

**It explains well how words are built and how many there are. It does not explain why words near each other are alike, which signs meet across a space, or how lines are arranged on the page.** This says nothing about whether the text has meaning.

## On his own 12 test sheets
z = distance in error widths. Match under 2, near 2 to 3, miss 3 or more.

| Outside test | Book | Program | z | Letter chain, z |
|---|---:|---:|---:|---:|
| **Matches** | | | | |
| Words 6 to 20 apart alike, % | 2.0 | 0.5 | -1.7 | -2.0 |
| Words two apart in a line alike, % | 6.8 | 2.7 | -1.4 | -1.9 |
| Rare words keep to one page | 0.76 | 1.26 | +0.9 | -1.2 |
| New words keep coming, % | 33 | 36 | +0.9 | -0.6 |
| Words that make half the text, log2 | 6.6 | 7.0 | +1.2 | -0.3 |
| Once-only words one sign from a common word, % | 42 | 40 | -0.5 | -2.0 |
| Word start changes, rest stays | 0.28 | 0.03 | -1.3 | -1.6 |
| Unknown inside words known without their first sign, % | 37 | 41 | +1.1 | -1.7 |
| Extra gain for line-first words | 13 | 6 | -1.0 | -0.3 |
| Second sign of line-first words | 9.8 | 11.9 | +0.6 | +0.5 |
| Plain ch, sh scarce at line starts, points | -19 | -17 | +0.4 | -0.6 |
| Order of first signs down the page (no rule) | 0.20 | 0.02 | -0.5 | -1.5 |
| t rare after l | -0.1 | -0.6 | -0.3 | -0.4 |
| **Near** | | | | |
| Next line more alike than far lines, % | 8.3 | 0.9 | -2.99 | -3.3 |
| Tie between word middles | 5.2 | 0.1 | -2.8 | -2.9 |
| Jump at the page turn (no rule) | 7.6 | -4.8 | -2.2 | -1.6 |
| **Misses** | | | | |
| Words 2 to 5 apart alike, % | 5.1 | -0.5 | -3.1 | -2.8 |
| Same signs meet across spaces (1 = same as the book's other sheets) | 0.83 | 0.22 | -5.8 | +2.7 |
| p, f all along a paragraph's top line, points (no rule) | 16 | 0 | -5.4 | -5.3 |
| Line avoids the first sign of the line above (no rule) | -1.4 | 0.0 | +3.7 | +3.6 |
| o and qo take turns, % (no rule) | 96 | 31 | -3.7 | -6.1 |

"No rule" = I could see from the code beforehand that nothing in the program could produce it. Without those five: 12 match, 2 near, 2 miss.

**How much a match is worth.** The marks are loose. At home only 7 tests catch the letter chain or shuffled text clearly: next line, same signs, second sign, plain ch/sh, top line, line above, o/qo. The program matches 2 of these 7 (second sign, plain ch/sh), and both follow from the hand-made line rule. Tests that tell the program from the letter chain: rare words by page, new words, same signs, first sign dropped. The order and l tests have too little text here to say anything.

## Two things worth knowing
1. **The copying hardly shows where copying should show.** In the book, close words and close lines are alike. In the program they are not, on any group of pages. Two words in three come from the model sheet, the rest from anywhere on the current sheet, and the program tries to change every word, so nothing ties a word to its neighbourhood.
2. **The tie between words has the right size but the wrong signs.** His measure asks how strong the tie is (0.13 against 0.12 bits, a match). Asked which signs meet, the program scores 0.22 and the book 0.83. Much of its tie comes from the random change of habits at each new sheet: without that change the tie falls from 0.127 to 0.073 bits and the likeness to the book rises only from 0.23 to 0.39. The model page itself scores 0.55. (Seen on the fitting half, [joins_look.txt](joins_look.txt).) So a match on strength alone is not evidence for how the joins arose.

## Other scribes and pages
| Pages | His settings: his 19 / outside 21 | Same, judging half only | Refitted, judging half |
|---|---|---|---|
| Scribe 2, B, bathing | 15 / 11 | 17 / 11 | 18 / 12 |
| Scribe 2, B, plants | 17 / 14 | 18 / 16 | 19 / 15 |
| Scribe 3, star list | 8 / 7 | 10 / 7 | 13 / 12 |
| Scribe 1, jars | 19 / 14 | too little text for his 19 / 11 of 20 | could not be refitted |

- The smaller search (3,840 texts, twice; his code says 44,800) reached 19 of 19 on his own material (sum 17.1, his settings 14.7), so it is good enough there.
- **His settings carry over to his own features quite well for scribe 1's jars and scribe 2, and not for scribe 3.** Refitting repairs scribe 2. The star list still misses word length, its spread and the strength of the join. The join is too weak even on the sheets used for fitting (15 of 19 there). A longer search might do better; I cannot rule that out.
- Refitting does not repair the outside misses: near words, near lines, joins and the top line mostly stay missed.
- The letter chain, learned on the same fitting halves, gets 12, 17 and 10 outside matches, against the program's 12, 15 and 12.
- Scribe 2's plants (973 words judged) and the jars (828) are small. Matches there prove little.
- The book's own halves match 21 of 21 at home, 19 in scribe 2's plants and the star list, but only 15 in the bathing pages, whose sheets differ a lot from each other.

## Line starts: added signs, or words that already have them?
Same program, one rule changed: the first word is an existing word starting with y, d, s or t, instead of getting such a sign added. All 23 home sheets except the model page.

| | Book | Signs added | Existing words |
|---|---:|---:|---:|
| First words in d, s, y, t not seen inside lines on other sheets, % | 43 | 67 (+4.6) | 29 (-1.8) |
| The same, minus inside words (program words are newer everywhere) | 19 | 36 (+2.5) | -1 (-2.5) |
| Second sign differs | 7.7 | 11.2 (+1.1) | 5.3 (-1.7) |
| Base word raised on its page | +0.07 | +0.27 (+0.8) | -0.21 (-1.2) |
| Extra gain when the first sign is dropped | 12.5 | 6.1 (-0.9) | 8.1 (-0.6) |
| Plain ch, sh fewer | -20 | -16 (+1.1) | -16 (+1.1) |

- **The test can tell these two programs apart** (100% of fresh fakes). The last two rows alone cannot (51 to 59%).
- **The book lies between them.** The combined score is somewhat nearer to "existing words" (-10 on a scale from -28 to +28, error 7), but that lean goes once the program's newer words are allowed for. A half-and-half mixture then fits every row within 1.1 (tried afterwards, so only a lead).
- So always adding and always choosing both look too simple. "Added" is not shown, and neither is "chosen". This agrees with [undo](../undo/FINDINGS.md) and [pagetest](../pagetest/FINDINGS.md).

## Small repairs (strength set on his fitting half, judged once on the test half)
| Repair | Fixes | Breaks | His 19 / outside 21 |
|---|---|---|---|
| None | | | 19 / 13 |
| Copy own words only from the last 20 | Next line: -3.0 to +0.4. Words 2 to 5 apart: -3.1 to -2.2, still near | Words 6 to 20 apart, rare words by page and "same word above" become too strong (2.6 to 2.8) | 18 / 12 |
| Rethink a line, 3 times in 4, if it starts like the one above | Line above: +3.7 to 0.0 | Nothing. o/qo stays a miss (31% to 45%, book 96%) | 19 / 14 |
| In top lines, turn k, t into p, f in half the words that have them | Top line: -5.4 to +0.9 | Nothing | 19 / 14 |
| Take the model word that suits the word before (best of 3) | Not the joins (0.27) | Once-only words and length spread | 17 / 11 |
| First three together | Misses fall from 5 to 2 (joins, o/qo) | h2 and "same word above" become near | 17 / 15 |

- The line and top-line repairs are more hand-made rules. They describe the book and explain nothing.
- **The joins resisted every small repair I tried**, even remembering spaces apart from the inside of words, or a memory filled from 12 sheets (at best 0.58, with half the strength). This is the most useful place for the next version of the program.

## Limits
- The 21 tests come from this project, which found them on the whole book, the test sheets included. That favours the book's halves over any program.
- Several tests overlap (near words and near lines; line above and o/qo). Count the kinds of failure, not the marks.
- The letter chain learned from 12 real sheets, the program's word memory from one. The chain also copies the book's joins directly.
- Error widths from 4 to 12 sheets or leaves are rough. In small groups they can come out too small as well as too large.
- Other settings or a differently built copying program might do better. This tests one program, not copying as such.
- Not scored: scribe 3's other pages (one sheet per kind) and the IT reading.

## Files
outside.py (tests), score.py, groups.py, fitsmall.py, variants.py, repair.py, joins_look.py, linestart.py, linemix.py, picture.py; output in the .txt files, all numbers in home.txt, global.txt, groups_his.txt, refit_*.txt, repair_*.txt, linestart.txt, linemix.txt.
