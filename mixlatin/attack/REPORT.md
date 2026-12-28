# Attack on "Shorthand Latin mixed with filler?"
2026-12-28, Claude Opus 5.6. Own measures (lib.py). The loaders, the no-message writers and, where named, the builder's own tests come from run.py.

**Answer: test 1's number repeats, but its meaning falls. It does not show two kinds of stretch. It shows how a word fits the very next word, which was already known. "We would nearly always notice runs or whole lines at 25% or more" holds only for simple codes. One thing got sharper: real words scattered at 50%, with one fixed code per word, are now out.**

## What fails first
1. **"Bunch over short stretches" falls.** Leave the next word out of the builder's own test, so that only the words 2 and 3 places on count. The score drops from 11.8 to **-0.7** (ZL) and from 11.4 to **0.6** (IT2a). Of 128 writers, 115 and 73 score as high or higher. With the next word alone it rises to 20.6 and 18.4.
2. **"Runs or whole lines at 25% or more" is too broad.** It fails when each Latin word has several codes and one Voynich word may serve several Latin words. All 80 such texts (25 and 50%) score below the Voynich, and only 2 reach a passing score on test 1.
3. **The p of .002 is too good.** It leans on a bell curve, and the writers' scores have a long upper tail. On a log scale I get .01 and .02 before correction, about .1 to .2 after it (times 12). Counting gives .09. Fair wording: above all 128 writers, not firmly under .05.
4. **Test 2 finds no hidden subset, in ZL either** (part 3).
5. **"18 of 24" for 100% Latin is 12 passages, each counted in two spellings.**

## 1. What is test 1?
Median of 8 seeds. Writers = 64 Jackdaw and 64 Kestrel. First four rows: my measure. Last three: the builder's.

| Common words | ZL | IT2a | Highest writer | Writers at or above (ZL, IT2a) |
|---|---:|---:|---:|---:|
| Next 3 words | 16.4 | 14.4 | 13.9 | 0, 0 |
| Same, no repeats, no pairs up to 2 signs apart | 13.8 | 12.8 | 8.2 | 0, 0 |
| Next 3 words, no top lines, first two or last words | 7.6 | 8.3 | 6.8 | 0, 0 |
| 4 to 6 words on | 0.6 | 1.5 | 4.4 | 48, 15 |
| Builder's test 1 | 11.8 | 11.4 | 10.1 | 0, 0 |
| Builder's, next word only | 20.6 | 18.4 | 18.2 | 0, 0 |
| Builder's, 2 and 3 on | -0.7 | 0.6 | 4.4 | 115, 73 |

- **Not copying, not look-alikes, not line edges.** It survives those cuts. The Voynich has no more nearby repeats than the writers (13 and 11% extra, against 15 and 16%).
- **It is spelling at the seam.** Take out what the first and last signs of a word explain, and the next-word score falls from 31 to 1.3 (ZL) and from 29 to 2.5 (IT2a). Taking out as many dealt-at-random directions leaves 20 and 21. This is the known rule that word ends go with next starts (cleancore, result 2).
- **New:** only that the Voynich fits its next word more tightly than our writers do. That says as much about our writers as about the book.

## 2. Can runs and lines be ruled out?
Fresh texts: three other Latin books (Trotula, Torrella, Aegidius), my own shortening, real words disguised as ordinary Voynich words. Filler is the ZL text itself, with its own bunching, or our writers. Score: the builder's test 1. The Voynich median is 12.1 in ZL and 10.9 in IT2a.

| Codes for a Latin word | Mix | Texts | Lowest score | At or below 12.1 |
|---|---|---:|---:|---:|
| One, not shared | 25 and 50%, runs and lines | 16 | 22.6 | 0 |
| Several, not shared | 25% lines | 18 | 16.0 | 0 |
| Several, not shared | 50% lines | 6 | 40.1 | 0 |
| Several, not shared | **25% runs** | 18 | **6.3** | **8** |
| Several, not shared | 50% runs | 6 | 10.2 | 1 |
| One, may be shared with other Latin words | all four | 20 | 3.5 | 8 |
| **Several, may be shared** | all four | 80 | -2.0 | **80** |
| Shared, writer picks the code most like the word before | all four | 20 | 15.1 | 0 |

- The first five rows went through the builder's whole pipeline, and 63 of 64 were found by at least one test. So real words that repeat less are still *found*. But found is not ruled out, because the Voynich passes test 1 too. Only "weaker than every planted text" can rule a form out, and that breaks for 25% runs with several codes.
- The shared rows got test 1 only, not tests 2 and 3. Shared codes lose information: a reader would have to guess from context.
- The Voynich scoring above such texts is no proof against them. Mixing thins out the filler's next-word fit, and we do not know how strong the filler's own fit was.
- For simple codes the case against runs and lines is **stronger** than the builder says. Without the next word, all 64 of his texts I rescored (25 and 50%, runs and lines) still reach 6.9 or more. The Voynich has -0.7 and 0.6.

## 3. Why does test 2 differ between ZL and IT2a?
**Luck of the search.** The picked "real" words hardly repeat: likeness .17 between seeds in ZL, .10 in IT2a, .09 between ZL and IT2a. With no hidden subset at all (all 300 common words count as real) the score is much higher: **21.4 against 12.1 in ZL, 18.0 against 7.6 in IT2a**. So picking a subset makes it worse. What is left is again the next-word fit, and that shows in both readings, as a real effect should (writers: mean 12.2, highest 18.4).

## 4. Scattered words: there is a sharper way
New measure: do the same word pairs, in the same order, come back 2 to 10 words apart on two separate halves of the sheets? It needs no guess about which words are real. I picked it and its bar (3.9) on build texts, before scoring any kept text or the Voynich with it (pick.txt). I had already seen a weaker cousin on the Voynich (-0.9 in both readings).

| Scattered one by one | Found | Verdict |
|---|---:|---|
| 50%, one code (builder's kept texts) | **48 of 48**, lowest 7.6 | **out** |
| 50%, one code (my fresh texts) | 8 of 8, lowest 8.4 | out |
| 25%, one code (builder's) | 32 of 48 | cannot tell |
| 25%, one code (fresh) | 6 of 12 | cannot tell |
| 10%, one code (builder's) | 4 of 48 | cannot tell |
| 25 or 50%, several codes (fresh) | 2 of 40 | cannot tell |
| Writers, no message (false finds) | 5 of 48, highest 7.0 | |
| **Voynich, 5 seeds** | ZL 0.4 (highest 0.7), IT2a 2.7 (highest 3.1) | nothing found |

- **25% with one code is not out of reach in principle.** If we knew which words were real, the signal would be large (22 to 74 in three texts). Finding them blind is the hard part. My measure gets two thirds of the builder's texts, and the bar is 80%.
- **With 4 or 8 codes per word, 25% scattered looks close to out of reach at this length.** Even knowing the real words leaves only 0 to 13 (six texts).
- 100% shortened Latin with one code scores 33.7 or more (12 of 12 passages). So "plain unmixed text passes test 1 too" does not keep that simple form alive.

## 5. What is out, what is open
**Out**, for running Latin prose in its own word order, with one fixed, unshared code per shortened word:
- half the words real, scattered one by one;
- a quarter or half in runs of 3 to 8 words or in whole lines;
- all of it real, no filler.

**Unlikely:** whole lines at 25 or 50% with several codes per word, none shared (24 texts, lowest 16.0).

**Open, cannot tell:**
- 10 or 25% scattered, any code;
- 50% scattered with several codes per word;
- runs with several codes per word;
- runs or lines where codes are shared between Latin words;
- 10% in runs (one of the builder's 8 texts I rescored has only 2.9);
- not tested: lists, names or labels instead of running text, changed word order, a new code per page, other languages.

**Safe sentences**
- "The Voynich's common words fit the word right after them more tightly than in our 128 no-message texts. Beyond the next word we see no extra bunching of common words. This is the known rule about word ends and next starts, not a sign of two kinds of text."
- "Test 2 shows no hidden set of real words in either reading."
- "Simple mixes of running Latin and filler, with one fixed code per word, are out at 50% scattered and at 25% or more in runs or lines. Smaller scattered shares, and codes that vary or are shared, stay open: we cannot tell."

**Do not say:** "bunch over short stretches", "p .002", "we would nearly always notice runs or lines at 25%" without "simple code", or "real words mixed with filler is ruled out".

## Limits
- One shortening recipe of mine, three books, 2 to 6 texts per small cell. Aegidius is verse.
- The cuts in part 1 were chosen after seeing results and are uncorrected, so I give counts, not p values.
- "Out" always means "made this way". ZL and IT2a are one book.
- The sharper measure gives 10% false finds in the writers. The "out" lines do not lean on its bar: all of the builder's 50% scattered, run, line and 100% texts I scored lie above every Voynich run. In my fresh 25% runs with one code it found only 3 of 6. There the case rests on test 1 (lowest 22.6).
- Slip: for a few minutes some of my jobs overlapped, so more than 4 processes ran. Results are not affected.

**Counted:** 16 Voynich runs and 138 no-message texts (q1); 162 and 64 (q2, q2d); 120 of the builder's texts rescored (q2c); 80 runs for test 2 (q3); 72 build and 282 kept (q4dev, q4kept); 124 (q5). No words were read, translated or listed.
Files: lib.py; q1 to q5 (.py, .jsonl, .txt); pick.txt; rep*.py. Scratch, can be deleted: t0, t1, t4, chk (.py), go*.sh, *.log, thr.json.
