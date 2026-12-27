# Attack on oneword/ (2026-12-27, second agent, own code)

## Answer
The null holds, but it should be worded more narrowly than claimed. I found no sign of one odd word per line, and no sign that the first word or the first line gives its place.

**The plain question: does a line have one word more out of place than chance gives?**
- Measured by surprise (tiny AI or my own count model): no. The oddest word stands out from the rest of its line slightly less than in shuffled lines. If the shuffles keep whole lines as odd as they really are, it stands out exactly as much as expected (ZL 1.533 against 1.533).
- Measured by likeness to the other words in the line: at first sight yes, and strongly (z about +7 in both transcriptions). That is a trap. Voynich words in a line resemble each other, so any word that does not will stick out more. When I shuffled words but kept lines as alike as they really are, the extra vanished (ZL z -1.1 for the gap between oddest and second oddest, IT2a +0.4). This control cannot see planted words, so it explains the signal away but does not rule out a hidden word.

**Out, for this text and these measures**
1. A clearly odd word (about 1 standard unit odder than usual) in nearly every line, wherever it sits.
2. A word at least about 0.35 units odder than usual, in nearly every line, whose place follows one simple rule from the line's first word or the page's first line.
3. New: the same with a first-word rule that changes from page to page, if the word is at least about 0.5 units odder. The original work listed this as open.

**Open**
1. A hidden word that looks ordinary for its page, with or without a key.
2. Code words used so often that they look normal. The tiny AI learns them, so test 1 is weak there.
3. An odd word with no key in only a quarter of the lines. In half the lines it is borderline.
4. A first-line rule that changes by page, unless the word is quite odd (about 0.8 units, in every line).
5. A complicated key, or one kept elsewhere; two or more hidden words per line; a hidden word that is the first or last of its line.
6. Whether Voynich words or letters are numbers, or stand for Latin. Nothing here tested that.

## Numbers
Own code; only the AI's per-word scores were reused. Five versions: ZL (3,281 lines, 22,614 candidate words), IT2a (3,276 lines, 22,672), ZL without words next to a doubtful space, ZL with doubtful spaces joined, ZL without lines beside drawings. 400 shuffles each. p values are corrected inside each family of tests, not across families.

**One odd word per line, corrected p, ZL / IT2a**
- Plain shuffles: .998 / .69.
- Shuffles that keep line-wide oddness: .998 / .54.
- The other three versions: .74 to 1.00.

**Odd one out by likeness to line mates (ZL, IT2a)**
- Plain shuffles: oddest minus rest z +7.2, +7.3; p .0025, the lowest possible.
- Shuffles that keep lines alike (60 samples): gap between oddest and second z -1.1, +0.4; oddest minus line mean z -0.5, +0.4.

**A mark on exactly one word per line** (a sign, ending, length or common word; 76 to 79 tried): p .95 to 1.00. No mark sits on exactly one word in more than about 36% of lines, which is chance level. Most marks clump (middle z about -4).

**Keys** (684 combinations; 456 in the joined version): p .90 in ZL, .998 in IT2a, .61 to .83 in the others. Sources: own first word, page's and paragraph's first line, paragraph's first word, first and last word of the line above, line number. Each was tried as one rule and as a rule that changes by page.

**Size of the bunching:** neighboring words share oddness only weakly (+.044 in ZL). With the previous word's surprise removed this is -.010 next door, but about +.02 remains at distances 2 to 5. Steadiness z drops from -4.9 to -3.0 in ZL and from -3.9 to -2.6 in IT2a.

About 860 variants per version.

## Power
Found means corrected p <= .05. I raised the oddness score of one word per line instead of writing new words. The AI was not retrained on these.

**No key, one odd word per line, planted in real lines (plain shuffles / shuffles that keep line-wide oddness)**
- +0.5 units: 0 / 0 of 20
- +0.75: 0 / 7 of 20
- +1.0: 17 / 20 of 20
- +1.4: 20 / 20 of 20
- +1.4 in half the lines: 3 / 17 of 20
- +1.4 in a quarter of the lines: 0 / 1 of 20

**Key in the line's first word**
- One rule: +0.2 found 17 of 25; +0.35 found 25 of 25.
- Rule by page: +0.5 found 25 of 25, the smallest tried; +1.4 in half the lines, 25 of 25.

**Key in the page's first line**
- One rule: +0.2 found 5 of 25; +0.35 found 25 of 25.
- Rule by page: +0.5 found 0 of 25; +0.8 found 22 of 25; +1.4 in half the lines, 8 of 25.

**Why test 1's "140 of 140" is too hopeful:** in the original retrained runs, the coded and rare words fell to +0.72 and +0.79 units, below that report's own 80% point of 0.9, and test 1 found one of two. Ordinary words fell to about +0.30; the keyed tests found both such texts, but that is only two texts.

**Limits**
- Key power used two key sources, not all of them, so it is slightly hopeful for the full 684.
- Planted keys used only the last sign of the key word.
- Mark test, planted in shuffled text, exactly one per line in 40% of lines: 30 of 30 for "ends in n", 30 of 30 for length 5, but 5 of 30 for "has k". A null for common marks is "cannot tell".
- False alarms: 2 of 25 for keys, 2 of 20 for the odd-word test on shuffled text.

## Problems
**Nothing I found overturns the null. These points need fixing or softening.**
1. Test 1's power is overstated. 140 of 140 comes from an AI that never saw the code. In a real case it would have learned from it.
2. "Neither the first word nor the first line points to one" is too broad. It covers simple place rules and words that are at least somewhat odd.
3. "Odd words bunch up" is true but small: about 2 points more lines with none than in shuffles. Part of it is the AI's surprise carrying over to the next word. It is weak evidence against the idea, because real bunching can sit on top of a hidden word.
4. IT2a is a second reading of the same pages, not an independent repeat.
5. "A rule that changes by page" need not be listed as fully open. For the line's first word it is now tested and fails.

**Checked and harmless:** line length, place from both ends, page, paragraph top lines, doubtful spaces, lines beside drawings, and the AI's carry-over from the previous word.

**False leads I hit**
- The first word's last sign seems to predict where the oddest word is (z +3.8 in both transcriptions) only if the word right after it is counted. That is the known neighbor effect. The original was right to leave that word out.
- Lines seemed to have exactly one word sharing the first word's gallows letter (z about +6.5). It drops to z +1.5 (ZL) and +1.8 (IT2a) once paragraph top lines are shuffled only among themselves.
- The odd-one-out signal described in the answer comes from line likeness.

**My own limits**
- The first trial run scored likeness wrongly (not recomputed after shuffling). I fixed that before the full runs.
- The line-likeness control, the gallows recheck and the smaller key set for the power runs were chosen after seeing early results.
- I did not retrain the AI, did not rerun the original script, and did not test number-like order or Latin.
- The line-likeness control barely reacts even with a random word put in every line, so its null is "cannot tell".

**Files:** oneword/attack/ holds a.py, b.py, go.sh, go2.sh, real_*.txt, line_likeness_*.txt and power_*.json. The checker's answer was saved here unchanged by Opus 5.6.

## Safe sentences
1. We found no sign that each Voynich line holds one clearly odd word: the oddest word in a line stands out no more than chance gives, once we allow for some lines being odder overall and for words in a line resembling each other.
2. We found no sign that the first word of a line, or the first line of a page, gives the place of an odd word by a simple rule; for the first word this also holds if the rule changes from page to page.
3. A hidden word that looks ordinary for its page, a code the tiny AI would learn as normal, or a complicated key cannot be ruled out by these tests.
4. These tests say nothing on whether Voynich words or letters are numbers or stand for Latin.

Do not say "there is no key word in the lines" or "the key idea is disproved."
