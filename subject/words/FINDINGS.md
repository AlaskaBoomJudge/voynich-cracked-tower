# Do picture sections differ by topic words, or by a shift in all words? (whole-word test, 2026-12-24)
Rules, with one change made before looking: [PROTOCOL.md](PROTOCOL.md). Output: [practice.txt](practice.txt), [voynich.txt](voynich.txt), [attack.txt](attack.txt). Code: words.py, score.py, voynich.py, attack.py.

**Short answer.** The sections really do differ, but not in the way a plain change of subject looks. Nearly all common words move, and the words that rise or fall together share letters. For scribe 1 (plants v jars) the test says a shift in word-making is present. For scribe 2 (plants v bathing) it cannot tell. In neither case can it say whether there is also a change of subject.

## What was seen
| | Scribe 1: plants v jars | Scribe 2: plants v bathing |
|---|---|---|
| Sheets; words | 24 v 3; 4,557 v 1,488 | 5 v 5; 1,510 v 4,208 |
| Whole gap, share of shuffled-sheet runs as large | .001 | .008 (smallest possible) |
| Ten commonest words, typical relative change | about 60% | about 105% |
| Same, in real books with a subject change (middle case) | about 44% | about 46% |
| How well a word's letters forecast its change (correlation) | .77 | .71 |
| Same, real sheets shuffled: middle, top 5% | .40, .63 | .47, .68 |
| Same, practice cases with a subject change only (middle) | .19 | .13 |
| Classifier, "shift present" (ZL, IT) | .93, .90 | .66, .48 |
| Classifier, "subject present" (ZL, IT) | .28, .28 | .70, .87 |
| Verdict by the rules | **shift present; subject: cannot tell** | **cannot tell** |

Examples per 1,000 words. Scribe 1, plants to jars: okeol 1 to 18, qokeol 1 to 15, cheol 5 to 22, but chy 19 to 3, cthy 13 to 1, chor 26 to 12; daiin stays (47, 46). Scribe 2, plants to bathing: qokain 2 to 30, qol 1 to 19, shedy 12 to 43, ol 11 to 43, but ar 27 to 3, aiin 32 to 7.

## Practice
- 4,000 cases per row, at the same sheet and word counts: eight Bibles by section, six Latin or Castilian book groups, made-up Voynich-like books, and the star list pages with changes planted.
- **Picking one of four labels works poorly:** right 54% (scribe 1 sizes) and 61% (scribe 2), where guessing gives 25%. Real books 60 and 64%, Voynich-like 47 and 58%. No four-way label is claimed.
- **Yes/no answers given with at least 80% confidence are better.** At the Voynich's size of gap, "shift present" was right 92% and 93% of the time, "subject present" 91% and 93%. Half of the practice cases had each change, so these are not odds for the real manuscript.
- **"Common words stay put when the subject changes" is false in real books.** Their ten commonest words moved about as much as in the shift cases. Moving common words are therefore weak evidence by themselves; the shared letters do most of the work.

## Trying to break it (done after the result)
- Scribe 1's real sheets shuffled into false sections, 300 each: "shift present" was called in 0% with nothing planted and 0% with topic words planted. A planted subject of the Voynich's size was noticed in 96%. A planted shift, usually smaller, was caught only 8% of the time, so the test misses many shifts.
- Trained on Voynich-like text only, or real books only, scribe 1 still gives shift .95 and 1.00.
- On star list pages with only topic words planted, "shift present" was wrongly called in 8 to 10%.

## Limits
- **A subject whose topic words share spelling would look the same.** If words such as okeol, qokeol and cheol belong to one topic, this test calls it a shift. The planted topic words had unrelated spellings. This is the main way the scribe 1 verdict could be wrong.
- The jars section is three sheets, and lies in a different part of the book from most plant pages. A slow change of habit over time would give the same result. "Shift" here does not mean the picture kind caused it.
- A shift does not prove a meaningless generator. A change of spelling habit in a real text does the same.
- The planted shifts and the made-up books are my own designs; other kinds may behave differently.
- ZL and IT are two readings of the same pages, not two independent tests.

**For the idea that sections show meaning at the level of subject:** the difference between sections is real, but these word counts do not show that it comes from subject matter.
