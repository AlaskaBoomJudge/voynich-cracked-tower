# Other pages, another reading, and what Kestrel still gets wrong
2026-12-26, Claude Opus 5.6. Scores rate programs, not people. [Plan](PLAN.md), written before any score here.

## Short answer
- **The top holds everywhere.** Kestrel beats every newcomer version in all 8 set-ups on both boards. So does the skribe.
- **The line maker's exact place in the middle does not hold.** It is close to our drift and echo wheels, and passes them in two set-ups.
- **The grille is last everywhere.** Our refit does not help it.
- **Kestrel fails 6 of 263 tests.** They come down to three faults. The newcomers get part of one of them right.

## 1. Eight other set-ups
Five random deals of the battle's sheets, the IT2a reading, and scribe 2's bathing pages (s2) and plant pages (s2p): 28 matches. 12 texts per program and match for the 34 tests, 6 for the detective. Kestrel, skribe and wheels: stored scores.

| 34 tests | deals 1 to 5 | IT2a | s2 | s2p | mean of 8 |
|---|---|---:|---:|---:|---:|
| Real other half | 95 85 95 92 98 | 97.0 | 87.4 | 98.2 | 93.4 |
| Kestrel | 87 80 87 85 90 | 89.1 | 79.6 | 91.1 | **86.1** |
| Skribe | 82 80 85 82 87 | 84.3 | 76.2 | 83.1 | 82.4 |
| Drift wheel | 65 60 68 65 67 | 69.6 | 68.3 | 76.9 | 67.4 |
| Echo wheel | 66 60 68 64 69 | 66.0 | 71.0 | 75.5 | 67.3 |
| Line maker v2, battle settings | 61 63 65 61 64 | 63.1 | 50.8 | 77.4 | **63.0** |
| Line maker v2, published setting | 60 63 66 58 65 | 64.9 | 54.4 | 79.4 | 63.7 |
| Line maker v3, battle settings | 57 57 62 60 62 | 64.3 | 63.5 | 75.3 | 62.6 |
| Grille, published numbers | 36 34 38 35 38 | 36.6 | 34.3 | 56.1 | **38.4** |

| Detective right, % (lower is better) | mean of 8 | set-up means |
|---|---:|---|
| Real other half | 34.0 | 8 to 84 |
| Kestrel | 77.9 | 68 to 94 |
| Skribe | 84.8 | 75 to 97 |
| Drift wheel | 85.8 | 74 to 97 |
| Line maker v3 | 94.2 | 82 to 100 |
| Line maker v2 | 99.7 | 99 to 100 |
| Line maker v2, published setting | 99.2 | 98 to 100 |
| Grille | 100.0 | 100 |

- **Kestrel over line maker v2:** +23.1 points (17.8 to 27.7). Smallest lead in one set-up: 13.7.
- **Single matches:** line maker v2 beats Kestrel in 1 of 28 on the tests, by 0.2 (deal 2, B2). Version 3 beats it in 1 of 28 on the detective, by 1.2 (s2, B1). No set-up turns.
- **Drift wheel over line maker v2:** only +4.4 (-1.2 to +10.0), ahead in 93% of redraws. Not settled. The line maker is ahead in deal 2 and on s2p.
- **Which line maker is best?** 63.0, 63.7 and 62.6 is a tie on the tests. On the detective, version 3 is better in all 8 set-ups.
- These ranges redraw tests and texts, not judged sheets. They are a little too narrow. The set-ups also share sheets.

**Were the settings unfair?** Battle settings and published settings have seen pages judged here. That can only help the newcomers. On scribe 2's pages the battle settings come from another section, which may hurt. So I refitted on the right pages for deal 1, s2 and s2p, with 150 tries:

| 34 tests, mean of deal 1, s2, s2p | battle settings | published | refit here |
|---|---:|---:|---:|
| Line maker v2 | 63.1 | 64.5 | 63.6 |
| Line maker v3 | 65.4 | - | 65.7 |
| Grille | - | 42.1 | 39.1 |

Refitting changes nothing that matters. The short refit of version 3 did not settle (author's loss 11 to 26, against 1.4 to 4.2 in the battle), so it is a weak check.

## 2. What Kestrel gets wrong
Rule: 2 or more error widths off, same side, 3 of 4 matches, real half within 2. It hits **6 of 263 tests**. The skribe has 15, other old programs 24 to 60, newcomers 48 to 92.

| Test | Kestrel's miss, A1 A2 B1 B2 | Newcomers right |
|---|---|---|
| Words 2 to 5 apart are alike | -2.0 -2.6 -3.8 -4.0 | line maker v2, published setting |
| Words 6 to 20 apart are alike | -1.7 -2.1 -4.5 -5.6 | none |
| The next line is the most alike | -2.1 -2.7 -4.8 -5.2 | none in 3 of 4; v3 in style A only |
| Word one change from one of the last ten (adourish M10) | -3.8 -3.1 -2.3 -3.2 | **line maker, all versions** |
| Same first sign as the line above | +3.7 +3.5 +2.2 +0.8 | none (skribe and pen-and-paper do) |
| Spread of line length in signs | +2.6 +2.5 +2.4 +2.9 | v4, published grille (weak programs, may be luck) |

The first four are one fault: **likeness does not cluster.**

**Detective:** only 6 of 2,407 features point the same way in all four matches with a gap of 0.3 or more. Real half: 0. Line maker: 60 to 93. Grille: about 600.
- Too few page words with a near-copy on the same page.
- Too little tie between the lengths of neighboring words.
- The line right below is not alike enough.
- Spellings *oey* and *yy* at a word end. Three of the six features. They are rare: *oey* is about 0.1% of Kestrel's words, and the judged ZL pages have none.

## 3. The suspected faults, counted directly
Fresh code, not the tests' own ([counts.py](counts.py)). Mean of the two matches of a style. ZL, then IT2a.

| Count | Style | Real | Kestrel | Skribe | Line v2 | Line v3 | Grille, published |
|---|---|---:|---:|---:|---:|---:|---:|
| First sign same as line above, % | A | 5.0 / 4.9 | **15.0 / 14.8** | 4.2 / 3.9 | 13.1 / 13.4 | 13.5 / 14.5 | 17.3 / 17.2 |
| | B | 13.6 / 13.4 | 18.1 / 18.4 | 12.6 / 11.9 | 14.6 / 15.3 | 13.4 / 13.4 | 16.3 / 15.9 |
| Near-copies, words 2 to 5 apart, % | A | 5.0 / 4.7 | **4.0 / 3.9** | 4.8 / 4.5 | 4.7 / 4.5 | 6.0 / 5.6 | 1.9 / 1.9 |
| | B | 3.6 / 3.5 | **2.8 / 2.7** | 3.8 / 3.4 | 2.9 / 2.7 | 3.9 / 3.7 | 1.9 / 1.9 |
| The same, times chance on that page | A | 1.10 / 1.12 | 1.04 / 1.03 | 1.11 / 1.10 | 1.18 / 1.20 | 1.18 / 1.18 | 1.01 / 0.97 |
| | B | 1.23 / 1.25 | **1.04 / 1.01** | 1.17 / 1.15 | 1.29 / 1.30 | 1.20 / 1.21 | 1.04 / 1.04 |
| Neighbor word lengths go together | A | .09 / .08 | .03 / .03 | .11 / .10 | .06 / .07 | .04 / .04 | .01 / .02 |
| | B | .19 / .19 | **.10 / .10** | .19 / .16 | .10 / .10 | .10 / .09 | .04 / .04 |
| Next line alike, times far lines | A | 1.14 / 1.17 | 1.04 / 1.06 | 1.17 / 1.17 | 1.17 / 1.19 | 1.23 / 1.25 | 1.02 / 1.03 |
| | B | 1.12 / 1.12 | 1.01 / 1.02 | 1.11 / 1.13 | 1.08 / 1.07 | 1.19 / 1.21 | 1.02 / 1.02 |

- **Same first sign as the line above: confirmed, the clearest fault.** In style A the real pages avoid it, at 0.37 times chance. Kestrel is at 0.96. It is 5.3 errors off in both A matches (ZL), and 5.6 and 4.8 in IT2a. In style B the real avoidance is weak, 0.85, and Kestrel's miss is not clear (0.8 and 1.4 errors off in ZL). **No newcomer gets this right.** The skribe does.
- **"Near-copies too few in style A" needs new wording.** They are about 20% too few in both styles. Single matches: clear in A1 and B2, not in A2 and B1. In style B there is a second fault: near-copies are spread evenly over the page instead of sitting close together.
- **Neighbor word lengths: confirmed in style B.** The tie is about half of the real one (3 to 5 errors off, both readings). In style A it is also low, but clear only in A1, and only in ZL. The newcomers share this fault. The skribe does not.
- **The reading does not matter.** IT2a gives the same picture on every count.

## 4. The useful lesson
- **The line maker does one thing Kestrel does not: it makes some words by changing one sign of a word close by.** That gives clusters of near-copies. In version 3 the changed copy must be a real word.
- **It is not a free win.** Version 3 makes too many near-copies in style A (6.0 against 5.0%). Version 2 repeats the same word twice in a row too often in A2 (3.5 against 0.9%).
- **The better teacher is the skribe.** It is near the real pages on first signs, on near-copies and on neighbor lengths. But its line lengths swing far too much (4 to 6 errors off).
- To try in Kestrel: when words are rearranged, do not let a line start with the first sign of the line above (style A), and favor near-copies close by. This is an idea, not tested.

## 5. Safe wording
> On eight other set-ups, Kestrel and the skribe stay ahead of both newcomers on both boards. The line maker lands in the middle, a little behind our drift and echo wheels, but that gap is not settled. The grille is last. Kestrel's main faults left: lines start with the same sign as the line above three times too often in style A, near-copies are about a fifth too few and not clustered, and neighboring word lengths are tied too weakly in style B.

**Do not say** "the line maker is 7th" as a settled place.

## 6. Limits and slips
- All pages here had been seen by the builders. Six of the eight set-ups share the battle's 30 sheets.
- The detective's level jumps with the deal (real half 8 to 84%). Compare only inside one set-up.
- The six outside lists were not run on other pages. "All three boards" is shown for the battle's pages only.
- The plan had refits for all 28 matches. The PC was shared, so I did 8. Line maker v2 for deal 1 was partly from the first run. The published grille stands in for our refit in the other 20 matches.
- "Who gets it right" on 6 tests is thin. A program passing half of all tests passes some of them by luck.
- Control: 109 of 112 rescored Kestrel results (tests and detective) equal the stored ones. The other three differ in one test, `next_line`, by under 0.00001.
- Slips: my first writing run stopped on a bug and was started over. One table run wrote a stray file `tables.json` in the project's top folder; it was new, mine, and is deleted.

Files: [tables.txt](tables.txt), [tables_fit.txt](tables_fit.txt), [misses.txt](misses.txt), [counts_zl.txt](counts_zl.txt), [counts_it.txt](counts_it.txt), [check.txt](check.txt).
