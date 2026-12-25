# Does Markelov's copying program also match what its author did not fit? Rules, written before any program text was scored
2026-12-24, Claude Opus 5.6. Program: Andrey Markelov, "Copying is all you need" (10.5281/zenodo.25258611, code github.com/amarcus/voynich, MIT), used unedited.

**What I knew when writing this.** I had read his code and our findings. The tests were tried on his 12 FITTING sheets, to see that each measure works; no program text, control or test-sheet score had been seen. (The join table of the test sheets served once as a reference in that trial.) From the code I could already see that the program has no rule or memory for four tests: signs avoiding the line above, o/qo taking turns, order of first signs, p/f through the top line, and none for a page turn. These five are marked "no rule" and always counted apart, so that they do not pass for surprises.

## The 21 outside tests (outside.py; all on his reading of the ZL text, same code for real and made text)
| | Test | Measure | From |
|---|---|---|---|
| 1 | words 2 to 5 apart alike | mean shared sign pairs, running order on a page, against all word pairs of that page, % | joinfree 4 |
| 2 | words 6 to 20 apart alike | the same | joinfree 4 |
| 3 | words two apart in a line | against all pairs of that line, % | joinfree 4 |
| 4 | next line v far lines | likeness one line apart against five or more, same page, % | joinfree 4, 6 |
| 5 | page turn (no rule) | likeness of 4 lines with the next 4: inside a page minus over a turn within a sheet | FOR_AGENTS A3 |
| 6 | rare words keep to one page | words used 2 to 5 times: same-page pairs against luck, log2 | A8 |
| 7 | new words keep coming | share of words in one half of the sheets not found in the other half | vocabulary, recut |
| 8 | words that make half the text | their number, log2 | vocabulary, recut |
| 9 | valid once-only words | share one sign away from a word used 5+ times | oddwords, benford |
| 10 | start changes, rest stays | neighbours in a line against all pairs of the line, log2 | persistence |
| 11 | tie between word middles | shared information between neighbours above shuffled lines, hundredths of a bit | middles, recut |
| 12 | same joins | correlation of the end-to-start table with that of the fitting sheets | recut 3 |
| 13 | drop first sign, inside words | unknown words that become known, % | undo |
| 14 | the same, line-first words | extra over inside words with the same first sign | undo, A9 |
| 15 | second sign of line-first words | distance from inside words, luck taken off | undo |
| 16 | plain ch, sh at line start | share minus share inside, points | undo |
| 17 | p, f in the paragraph's top line, first word left out (no rule) | share minus share in other lines, points | undo |
| 18 | first sign of the line above avoided (no rule) | same first sign against reordered lines of the paragraph, log2 | lines |
| 19 | o and qo take turns (no rule) | share of switches | lines |
| 20 | order of first signs (no rule) | steps o>q, d>q, q>ch/sh against their reverse | lines |
| 21 | t rare after l, against k | log2 odds | A6 |

Left out, and why: A1 (ink), A2 (needs widths; the program is handed the line lengths), A4 and A11 (need many pages of several kinds), A5 and A10 (need far more text than 12 sheets), A7 (needs learned word cuts and much text).

## Pass mark, the same for every test and every column
The author's own rule: z = (mean of the texts - real) / sqrt(jackknife error of the real text squared + spread of the texts squared). **Match** below 2, **near** 2 to 3, **miss** 3 or more. 100 texts per column. With 21 tests a true copy would be out of "match" about once by luck. Overall: sum of z squared, ranked among 100 further program texts treated as if they were the manuscript.
- **Can the test see anything?** The same scoring for (a) a letter chain (two signs of memory, runs over spaces, restarts at each line, learned on the fitting sheets), (b) the real words of the test sheets in random places, (c) the book's own fitting sheets, compared as real with real. A test that neither (a) nor (b) misses (3 or more) says little when passed.
- Home: his 12 test sheets, sheets as units.

## Other groups
bath = scribe 2, style B, bathing; s2plants = scribe 2, style B, plants; stars = scribe 3 star list; jars = scribe 1 pharmacy. Scribe 3's other pages are one sheet of 534 words (plants, B) and one of 752 (stars, A): no sheet to spare as a model page, so not scored.
- Sheets are few (3 to 6), so the jackknife goes over leaves. Leaves of one sheet are alike, so the error is multiplied by the ratio sheet error : leaf error found at home (median over the tests, at least 1). The program still works sheet by sheet.
- His split: sheets 1, 3, 5 for fitting, the first of them being the model page (whole sheet), sheets 2, 4 for judging.
- (a) his settings, model page from the group, judged on all other sheets; also on the judging half only, to compare with (b).
- (b) refitted: his loss and his evolutionary search, but 24 sets, 6 kept, 4 texts per set, 40 generations (3,840 texts; his code: 32, 8, 20, 70 = 44,800), two searches; the six last sets of each are rescored with 20 texts on the fitting half and the best is taken. The mix of line-start signs and the longest word are recounted on the group's fitting half, as he did by hand for his. First this must reach about 19 of 19 (17 or more) at home.
## Line starts
Program with his add rule, against one changed only there: at the same rate, and with the same mix of y, d, s, t, the first word is replaced by an existing word (model page or already written) that begins with that sign. Judged on all 23 home sheets except the model page. Five numbers: tests 14, 15, 16, share of line-first d, s, y, t words unknown as written, and the second page measure of pagetest (base word raised on its page more than other one-sign neighbours). A score made of all five is first tried on fresh fakes; if it tells the two apart less than 90% of the time, the answer is "cannot tell".
## Repairs
Only for home misses. One small change each, its one strength set on the fitting half, judged once on the test half by all 19 + 21 tests.

## Departures from the rules (written afterwards)
- Test 5 first counted the step from one leaf to the other leaf of a sheet as a page turn. Corrected to front-to-back of one leaf only, after the home scores had been seen. Home went from -2.4 to -2.2 (still "near"). The other groups were already scored by leaf and did not change.
- Leaf errors needed no enlarging (ratio 0.99 at home).
- Jars could not be refitted: one fitting sheet of two leaves is left, and his measures need more.
- The repair for the joins failed on the fitting half, so more variants were tried there (space, space+keep, pick, pickjoin, pickjoin+keep). Only the one closest there (pick) went to the test half.
- Added after seeing the line-start result, so exploratory: linemix.py.
- In home "refit" the author's settings also served as a comparison on the fitting half; they were not a starting point of the search.
