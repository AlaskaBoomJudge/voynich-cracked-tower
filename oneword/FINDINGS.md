# One real word per line? (2026-12-27, Opus 5.6, attacked: the null holds, worded more narrowly)

> **CHECKED by a second agent with its own code. This box replaces the text below where they differ.** Details: [attack/REPORT.md](attack/REPORT.md)
> - **Holds:** no sign of one clearly odd word per line; no sign that a simple rule from the first word or the first line gives its place.
> - **Added:** a first-word rule that changes from page to page also fails, if the word is at least about 0.5 units odder than usual.
> - **Too strong below:** "140 of 140". That AI had never seen the code. An AI trained on coded text finds the words less odd, and test 1 then found one of two.
> - **Too strong below:** "odd words bunch up". True but small, about 2 points more lines with none; part of it is one word's oddness carrying over to the next. It is weak evidence against the idea.
> - **Traps found:** the word least like its line mates sticks out strongly, but only because words in a line resemble each other.
> - **Open:** a hidden word that looks ordinary, codes used so often that they look normal, words in only some lines, two or more per line, a complicated key. Nothing here tests whether words are numbers or Latin.

Rules: [PROTOCOL.md](PROTOCOL.md). Script: run.py. Full output: [run.txt](run.txt).

**Result: no sign of one odd word per line, and no sign that the first word or the first line points to one.** All three tests fail in ZL (3,282 lines, 22,615 candidate words). A hidden word that looks fully ordinary for its page **cannot be ruled out by this**.

| Test | ZL p, times three | IT2a p, times three | Does ZL's best variant hold in IT2a? | Planted word found |
|---|---|---|---|---|
| 1. One odd word per line | 1.00 | 1.00 | no, below chance in both (z -1.1, -1.4) | odd words 140 of 140; half odd, half ordinary 8 of 16; ordinary 0 of 28 |
| 2. First word points to it | .93 | 1.00 | no (z +2.0, then +0.2) | odd 60 of 60; ordinary 12 of 12; word of the same page 1 of 8 |
| 3. First line points to it | 1.00 | 1.00 | no (z +1.7, then -1.1) | odd 60 of 60; ordinary 11 of 12; word of the same page 1 of 8 |

- **Odd words bunch up; they are not dealt out one per line.** Counting the oddest eighth of the words: 43% of lines have none, 36% have one, 21% have two or more. Shuffled: 41%, 38%, 21%. This is the opposite of the idea (z about -5 in both transcriptions). Some lines are simply odder than others.
- **How odd must the hidden word be to be found 80% of the time?** Read between the planted steps, so rough. Test 1: about 0.9 standard units odder than usual, the oddest word in about half the lines. Tests 2 and 3: about 0.35 units, the oddest in about 28% of lines (chance is about 17%).
- **That bar is somewhat hopeful.** The tiny AI had not learned from the coded words, but in a real case it would have. With the AI trained again on the coded text (four texts only), oddness fell. Keyed words were still found 4 of 4, two of them ordinary words. Test 1 found one of the two odd-word texts.
- **What the null covers:** one word in nearly every line, with one fixed simple rule from the first word or the first line. Not covered: a rule that changes by page, a key kept elsewhere, only some lines carrying a word, or two or more words per line.
- **Test 4 (are the picked words number-like?) was not run,** as the rules say, because nothing passed. No Latin readings were tried. This says nothing on whether Voynich words in general are numbers.
- **False alarms** on 24 shuffled texts at the .05 level: 2, 0 and 1.

**Variants:** 72 for each text (8 + 16 + 48), corrected inside each test by shuffles, then times three. 228 known texts.

**Deviations and choices**
1. Text from cleancore/core.py, not zl.json, so ZL and IT2a are cut the same way. Two AI seeds (1 and 3). The AI trained on ZL also scored IT2a.
2. Added after seeing the first known-text table, before any Voynich result: two more planted kinds (half and half, same page) and the retrained AI.
3. "Oddest eighth" is taken page by page. Shuffles for test 1 keep the page and the place from the start; the place from the end is removed by the fit.
4. Test 1 must pass both the shuffles and a check with sheets as units; the larger p counts. In tests 2 and 3 sheets enter through the learn and test halves (two splits, both ways).
5. The key table is learned from the data; no separate list of fixed rules was tried.
6. The place of the word was found by planting in real Voynich lines, so any real signal there was also in the planted texts.
7. The planted texts were deleted after scoring; run.py makes them again (plant, plant2, score, retrain, known, show, voynich). Test results are in cache/known.jsonl.
