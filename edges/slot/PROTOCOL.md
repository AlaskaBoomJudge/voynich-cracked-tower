# The bookkeeping slot: plan (written 2026-12-24, before any practice run and before any Voynich score)

Already done in the project: only the proposal (github/DIRECTIONS.md no. 4) and gaps[17]. lists/ compared recipes with the Voynich on other features. Nobody here counted words per star entry. Seen before writing: the text of f103r-v while learning the file layout, the number of entries (about 285) and their lengths. No word was counted per entry.

**Entries.** Star pages f103-f116 (six folded sheets, leaves 103+116, 104+115 and so on). A paragraph in the file is an entry; drawn stars are not used. Each word that is first or last in its line, or first in the paragraph, is left out. Entries with fewer than 6 or more than 90 words left are dropped (a few very long ones are probably several entries run together).

**Families, fixed.** ch, sh, benched tall signs count as one sign each. Whole word; first 1, 2, 3 signs; last 1, 2, 3 signs; first sign with last sign; contains a given sign; contains a given pair of signs; number of i in a row; number of e in a row; tall sign with last sign. Families holding p or f (paragraph top-line signs) may not win. Fixed candidates: daiin; aiin; all words ending aiin; all ending ain or aiin. A family must average 0.4 to 1.6 per entry in the half where it is searched.

**Chance.** Words are shuffled among three neighbouring entries of the same page, each entry keeping its number of words; top-line words only change place with top-line words. 1,000 shuffles.

**MAIN SCORE.** For one family: number of entries holding exactly one such word, as a z against the shuffles. Choose the family with the highest z on three sheets, read its z on the other three. All 20 ways to split six sheets three against three; the main score is the mean held-back z. Its p is the share of shuffled books, put through the whole search, that score as high.

**Side checks, not scores.** Steady place (spread of the place in the entry against shuffles) of the families chosen most often. Shuffling whole lines rather than words, which keeps habits inside a line: a true entry slot must survive it. Leave one sheet out for uncertainty.

**Practice** (six sheets, up to 285 entries, lines of 11 words, same words left out, headings removed)
1. No slot: look-alike texts (join-only, self-copying, cipher), a word-to-word chain trained on scribe 2 and 3 pages outside the star section, running prose cut into false entries, all in the Voynich's own layout. At most 2 in 20 may reach p < 0.05, and not more than 10 in 100 if more are run.
2. Planted slot: look-alike text plus one word from an 8-word family in 80 of 100 entries, the family also turning up 0.2 times per entry by accident. At least 8 in 10 found.
3. Real recipe or entry books, plain; disguise A (each word gets one of three forms that differ only at the front); disguise B (each word gets one of three unrelated forms). At least 8 in 10 books found at p < 0.05 in disguise A for the test to count against recipes whose word forms look alike; also in B for it to count against recipes in general.

**What outcomes would mean**
- Practice 1 or 2 fails: blind, stop (after at most one written amendment).
- Practice 3 fails: a Voynich "no" says nothing about recipes; it only excludes a slot as strong as the planted one.
- Yes: main score p < 0.01 in ZL and IT, the line shuffle also p < 0.05, and the winner is not a paragraph or line habit. It would be a sign of entry structure, not proof of amounts or meaning.
- No: p > 0.05 in either reading. Between: unclear.
- Fixed candidates: judged on all six sheets, four tests, so p < 0.0125.

Added after reading the sizes of the books, before any score: the ten books for pass mark 3 are CoReMA b4, gr1, ka1, w1, w4, wo4, Apicius, Frati's cookbook, Libro dei colori, Ricettario galante. Others (Egerton herbal, Trotula, Linnaeus, smaller cookery manuscripts pooled) are extras. Entries of 14 to 115 words are used, at their own length.

## Practice results and the one amendment (still before any Voynich score)
Practice 1 passed (1 of 41 slotless texts below 0.05). Practice 2 passed (10 of 10; still 9 of 10 with the word in only half the entries). Practice 3 FAILED: plain 6 of 10 books, disguise A 7 of 10, disguise B 0 of 10. In the plain books the winners are set phrases ("wiltu machen", "gib es hin", "liquamen"), not amounts.

**Amendment, tried on practice texts only:** families of unrelated words, learned from the text. Among the 60 commonest whole words, start from each word and add up to three more, each time the word that most raises "exactly one per entry" on the three search sheets; judge the winner on the other three. Same shuffles, splits and pass marks (at most 2 in 20 false alarms; 8 in 10 books in disguise B). If it passes it is run on the Voynich as a second search and the p mark is halved. If it fails it is dropped, and the Voynich is run once with the original score, because marks 1 and 2 passed; then a "no" excludes only a slot as strong as the planted one and says nothing against recipes in general, as fixed above.

**Outcome of the amendment:** false alarms 0 of 20 (pass), disguise B 3 of 10 books (FAIL). Dropped. The task rule set for this work is stricter than my own text above: if practice still fails after one amendment, stop. That rule is followed, so the limited Voynich run promised in the amendment was NOT made. Added afterwards, on real books only: amounts.py.
