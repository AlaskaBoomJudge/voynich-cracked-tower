# Attack on the test of Markelov's copying program
2026-12-25, Claude Opus 5.6. Program: Andrey Markelov, "Copying is all you need" (code github.com/amarcus/voynich, MIT), not changed. The study's files were not touched.

**Verdict: holds with limits.** The main misses are real. They stay with my own measures, with his two halves swapped, with uncertain spaces joined up, and in a second reading. Four statements need changing. Two were unfair to the program, one was too kind to it, and one test does not show what its name says.

## What must change
1. **"A simple letter chain does as well" is an uneven comparison.** The chain learned from 12 real sheets, the program got one. A chain that learns from the same single sheet matches 12 of his 19 and 8 of the 21 (program: 19 and 13). On equal material the program is clearly better. The study names the difference under Limits, but its short answer says the program "does not beat an older kind of fake". (ablate.txt)
2. **The line starts are not a success.** The hand-made rule leaves y, d, s or t at the start of 75% of ordinary lines. The book has 36 ±4% on the test sheets (z +7.0) and 51 ±5% on the sheets he fitted (z +3.9). Lines starting with o or q: book 40%, program 6% (z -8.6). His own measure sees only how strongly line edges differ, not which signs stand there. The study missed this. Its two line-start passes (second sign, plain ch/sh) are true as measured but do not show that line starts are right. I looked at this after seeing o/qo, so it is a found miss, not a planned test. (firsts.txt, marks.txt)
3. **The o/qo test says nothing about taking turns.** It counts steps between an o line and a qo line. The book has 57, a program text has 1.8 on average, and 34 of 100 texts have none (the formula then gives 50%). The "31%" is mostly that formula. The real miss is point 2. Do not write "31% against 96%". (starts.txt)
4. **"Added signs or existing words" was tried at the wrong rate.** The program marks 74% of lines, the book has 44% on those sheets. At a rate that gives the book's share, always adding fits the share of unknown first words (z +1.3; +0.2 after subtracting inside words) and the page measure. It then fails on the second sign (-4.6) and plain ch/sh (+3.1). Always choosing existing words fails at every rate tried (second sign -1.9 to -7.0). So "undecided" stands, but the half-and-half mixture should not be offered as a lead: it was fitted to a program with far too many marks. (starts2.txt)

Smaller points
- "It explains how words are built" is too strong. The program is given 361 real words and copies from them. "It matches" is right.
- The DOI in FINDINGS and PROTOCOL (25258611) differs from the one in his README (25258711). Check it before publishing.
- Counts move with the random numbers: 13/3/5 there, 13/2/6 in my 40 texts, 14/3/4 in the other reading. Give kinds of failure, not the exact score.

## Main numbers again, with my own code
Likeness here is edit distance, not shared sign pairs. z = distance in error widths.

| | Test half | Halves swapped | Uncertain spaces joined | Other reading (IT) |
|---|---:|---:|---:|---:|
| Words 2 to 5 apart alike | -3.0 | -3.7 | -2.7 | -3.3 |
| the same without paragraph top lines | -2.0 | -2.9 | -2.1 | -2.3 |
| Next line more alike | -2.8 | -2.8 | -2.8 | -2.9 |
| the same without top lines | -2.0 | -2.4 | -2.0 | -2.2 |
| Which signs meet across a space | -5.5 | -5.3 | -4.4 | -5.2 |
| p, f along the top line | -5.3 | -9.4 | -5.4 | -4.9 |
| Avoids first sign of line above | +3.3 | +4.9 | +3.3 | +3.2 |

- **Near words:** part of this gap is the p/f top line counted a second time. The rest is modest on each half, but both halves show it, and the study's other page groups show it more strongly. Holds, though weaker than the mark "miss" suggests.
- **Signs across spaces:** the firmest result. One real sheet can only show part of the pattern: the model page itself reaches 0.55 (a letter chain fed on it 0.56). So the fair gap is 0.22 against about 0.55, not only against 0.83.
- The study's 40 tests on the IT reading: his 19 give 18/1/0, the outside tests 14/3/4. IT reads the same pages, so this checks the reading only.

## Error bars and pass mark
The mark adds the book's error to the program's spread, so it is lenient: 95% of the program's own texts stay within about 1 to 1.8, not 2. Scored against 200 of its own texts, the book falls outside the program's normal range in 9 of 21 tests, not 5 (words 6 to 20 apart becomes a ninth, p 0.02). Eight of them are as far as the book in at most 1 text of 200. The total for the book is 133, the largest of 200 program texts 24. So 13 matches is generous to the program, and the finding that the book is unlike it as a whole is safe against "many tests". (calib.txt)

## Do the passes mean anything?
Against fakes given the same single sheet, yes for the stock of words. New words, words that make half the text and once-only words fail for the one-sheet chain (-6.6, -4.6, -3.0), for unchanged model words (-9.6, -2.8, +14.1), and the first two fail without copying from its own sheet (+2.6, +4.9; settings not refitted). This is real credit for copying with changes. Little is shown by: two apart, start changes, order of first signs, t after l, first words minus first sign. Almost every cut-down version passes them.

## Carry-over fits
- **Leaks:** none in the refits. They read only the fitting half; the judging half enters after the settings are saved. In the "all other sheets" columns the join reference includes sheets being judged, which raises the book's value (bathing 0.96 against 0.85 clean). The clean half gives the same verdicts. The repair step on the fitting half has the same flaw (0.99 against 0.87).
- **Too weak a search?** I ran a longer one, starting partly from the study's best sets. Bathing: 6,400 texts, loss 60 (study 60), 19 of 19 and 13 of 21 on the judging half (study 18 and 12). Star list: 15,360 texts, loss 73 (study 89), 13 and 12 (study 13 and 12); it levelled off early. The star list failure is not just a short search. It may still come from the hand-set list of changes, which was made for his pages, or from too few texts per set (8, his code 20).
- "Repaired for scribe 2" is fair for his features. Two judging sheets make it a weak claim.

## Were the tests chosen after seeing results?
No sign of it. The protocol was created in the same second as the first scoring output, the measures a minute before. But the protocol was overwritten at the end and no early copy was kept, so its first wording cannot be checked. The page-turn measure was changed after scores were seen (stated; same verdict). The deeper bias is stated too: the list comes from features this project already knew to be strong in the whole book. That makes "21 of 21" for the book's own half unsurprising. It does not create the misses.

## Fairness and picture
Credit is clear, and no statement about meaning goes beyond the evidence. The headline should put the word-stock success beside the misses. The picture is readable and agrees with the text, but: the letter chain column needs "learned from 12 sheets"; the o/qo row should become "lines starting with o or qo"; the footer should say a match is a lenient mark.

## Not tested
Other model pages; the page-turn, word-middle and rare-word measures with separate code; repairs; the six-search choice; scribe 2 plants and jars beyond reading the output; other copying programs. The y/d/s/t share was not checked in the other page groups.

Files: own.py, home2.py (own_*.txt), it40.py, ablate.py, calib.py, starts.py, starts2.py, firsts.py, marks.py, longfit.py (long_*.json), evalfit.py (eval_*.txt).
