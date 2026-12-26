# Attack on sheetend: does the sheet pick -ain or -aiin? (2026-12-26)
Own code (data.py, b_perm.py, c_model.py ...); run.py and lib.py not imported. Style B: 62 pages, 32 leaves, 16 sheets, 3126 choices.

**Short answer:** pages really differ. The other leaf of the sheet is probably alike too, but the evidence is thin and smooth change through the quire explains it almost as well. "Leaf adds nothing" is wrong. Sheet share: **about .5, honest range .1 to .75; from 0 if f76r is put back.**

## Re-count
All key numbers come out the same: page +.204, leaf +.130, sheet +.108, share .53; IT2a .217/.139/.109, share .50. No counting bug found.

## 1. Pages differ: holds
- Lines redealt within sheets: spread 173 v 49 expected (z 12; IT2a z 15). Bathing z 7.9, stars z 11.6. Plants B alone: nothing (p .25; only 329 choices).
- Not just drift down the text: lines 5-9 apart on one page +.19, across the recto-verso edge +.04.

## 2. Other leaf of the sheet: holds with limits
| pairing test | ZL any pairing | ZL low with high | IT2a any | IT2a low with high |
|---|---|---|---|---|
| by words (as in protocol) | .045 | .012 | .065 | .020 |
| pages equal (exact) | .018 | .014 | .054 | .043 |
| log odds (exact) | .029 | .024 | .067 | .051 |

- Groups alone, by words, ZL: plants .29, bathing .13, stars .079 (exact).
- One sheet left out, by words: p .006 to .093. Without T3 it is .093.
- Likelihood model (sheet/leaf/page/line): gain from sheet 6.2 (IT2a 5.4). Plants without sheet effect reach that 8 (10) times in 500: p about .02.
- **f76r** (28/82 = .34) was left out by its picture tag, but it is the front of f76v (35/43 = .81), same scribe. With it: p .050 (IT2a .072), gain from sheet 3.6 (2.4).
- **False alarms:** right (.045-.057) with no effect, page or leaf effects. Random drift: .024-.046, fine; but "low with high" rises to .075-.079, so its better p-values are flattering. A hump centered on the quire middle: **.56**. So the test cannot tell a sheet effect from a rate that depends on depth in the quire. Bathing and stars are each one nested quire, so the two are almost the same thing there.
- Model fits (log likelihood, higher is better): sheet+leaf+page -1832.6; drift+page -1833.9; depth in quire+leaf+page -1833.2. No real difference. Sheet added to drift: gain 3.3 (IT2a 2.3), one-sided p about .035 (.07).

## 3. "Leaf adds nothing clear beyond sheet": fails
- The redealing test is weak: it finds a true leaf effect only 31-40% of the time.
- The model finds one: gain 10.5 (IT2a 13.2); 0 of 500 plants without leaf effect reach it. Still 6.0 to 13.8 with any one sheet left out. With f76r: 5.4 (7.4).
- Redealing on log odds: p .037 (IT2a .025); by words .20 (.16).
- "Leaf" may equally be drift between neighboring leaves: with drift in the model, leaf adds 0.

## 4. Style A: holds with limits
- No page effect: spread 93 v 91 expected, p .43 (IT2a .49).
- Power is enough for a B-size effect: planted page SD .67 found 92-96%, 1.0 found 100%. But .5 is found 69%, .3 only 26%.
- Total SD (log odds): A .30, range 0 to .55; B .95, range .75 to 1.45. So A is truly much flatter than B. It is not shown to be zero.

## Sheet share
| | best | 95% likelihood | 95% flat prior |
|---|---|---|---|
| ZL | .55 | .15-.80 | .10-.75 |
| IT2a | .50 | .10-.75 | .10-.75 |
| ZL + f76r | .50 | 0-.75 | .05-.75 |
| IT2a + f76r | .45 | 0-.75 | .05-.70 |

The range covers the truth 93-97% of the time in plants. A pure sheet effect (.8 or more) is unlikely (1%). If drift is real, part or all of the "share" is drift. Bathing alone 0-.90, stars alone .05-.90.

## Variants tried
About 90 pairing p-values (3 weights, 2 pairings, 2 readings, groups, one sheet out, f76r), 30 leaf p-values, 16 four-level model fits plus 16 with one sheet out, 62 drift/depth fits, 15 planted worlds for the pairing test, 7 for the model, 7 for style A. None chosen as "the" result; the protocol test is .045 / .065. No correction for many tests.

## Not checked
Transcriber errors shared by both readings; stem of the word; copying between nearby words; the original order of the bathing sheets; the other four choices in run.txt; Q2 and other small style B groups.
