# Attack on the human scribe program
2026-12-26, Claude Opus 5.6. Own scoring code ([al.py](al.py)), fresh seeds. "Seed error" is the error of a mean from random seeds only.

| Claim | Verdict |
|---|---|
| 1 Scores 71.9 / 71.7 / 72.9 / 69.8 | **Holds.** Stored texts rescored: 71.9 / 71.6 / 72.9 / 69.9. Fresh seeds: 71.7 / 71.2 / 73.0 / 69.7 (seed error about 0.25) |
| 2 No judged words leak | **Holds**, with one small footnote |
| 3 Looking back is worth only 2 to 3 points | **Fails as a general statement.** The ruts hide its value |
| 3b Eyes and memory cannot be told apart by score | **Holds, with limits** |
| 4 Worth of single habits | **Partly fails.** Exact copying -34 is really about -4 |
| 5 Detective right 97 to 100% | **Holds.** My own simpler detective: 90 to 98% |

## Bugs in scribe.py
1. **Two habits share one drawer.** "First sign after a word ending in y" and "second sign after a first sign y" both use the key `("^","y")` in `ctx()`. In B1 that drawer holds 1,792 counts of the first kind and 185 of the second.
   - Result: words like yq... and yo.... Of words starting with y, 14 to 41% go on with q or o; in the real pages 1 to 2%.
   - Repaired, same settings: both 71.7 -> **75.6**, memory 74.0, eyes 74.1, none 72.6. Repaired without ruts: **78.8**.
2. **Ruts drown the special places.** A rut is mixed in after the place habits. Ruts kept away from special places: 75.6 instead of 71.7.
3. **Ruts get stronger down the page.** `learn()` adds growing weights and `word()` compares their raw sum with a fixed 6. Mild in "both", stronger in "memory". Seen in the code, not measured.

## Claim 3: looking back
- Tuned versions minus "none", fresh seeds: both +1.9, memory +1.5, eyes +3.3. Seed error 0.35, so not seed luck. Error between the four matches: 0.8, 1.0 and **3.2**.
- Same sheets dealt at random into eight other matches: +2.9, +2.5, +3.7.
- **Without ruts, looking is worth much more:** "both, no ruts" beats "none" by +5.1 (practice +5.7, eight dealt matches +5.4). It beats itself without looking by +7.8.
- Eyes minus none by match: -0.8, -3.5 (plants), **+8.5, +8.9** (stars). The average hides two opposite results.
- Practice gaps on fresh seeds: +8.5, +8.0, +7.5. So the 7 to 9 is real there.
- Eyes against memory with all else equal: +2.4 with short memory, +0.2 with longer memory (tau 20), +1.4 in "both, no ruts". A longer memory does what eyes do.

## Claim 4: habits, off as published and after a small retune on practice pages
| Off | Published | Retuned, contest | Retuned, practice |
|---|---|---|---|
| paragraph starts | -8.6 | -9.0 | -6.0 |
| words flowing into the next | -8.9 | **-2.4** | -11.6 |
| sign memory of one sign back only | -7.6 | -5.0 | -13.7 |
| exact copying, looking less often | -34 | **-3.7** | -7 |
| ruts | +3.1 | +2.1 | -0.7 |

- Retuned rows compare with the full program retuned just as long (contest 72.2, practice 79.3). Exact copying was not fully retuned: I tried eight settings and practice picked "look 0.15". It is compared with the frozen program.
- The -34 comes from copying 59% of the words exactly. A person who copies exactly would simply look less.
- **Flow** is needed, but its size is not steady: -2.4 to -12.6 (the last with the drawer repaired).
- **Four rows test almost nothing.** Habit 19 was already off in the frozen settings (`carry` 0), so that row is the same program run twice. Twins (1.3 against a pull of 10.6), tiring (at most +8%) and room (+8%) were nearly off. Say "not tested", not "worth 0".
- Ruts off gains +3.2 on fresh seeds, and +2.5 on the dealt matches, all eight up. On practice pages it loses 2.7 unretuned. So 75.0 is a finding after the fact, not a fair contest score.
- Tuning: one more small round for "both": practice 78.0 -> 79.3, contest 71.8 -> 72.2. "None": no gain (69.8 -> 69.3). Close to done, and "none" was not shortchanged. Eyes and memory were not retuned (stopped for time).
## Is it human? The table
| Sign habits dropped | Table (A1) | both | eyes | none |
|---|---|---|---|---|
| none | 10,667 | 71.7 | 73.0 | 69.7 |
| seen once | 5,547 | 66.3 | 65.2 | 63.2 |
| seen 1 to 4 times | 2,865 | 58.5 | 55.8 | 50.7 |
| seen 1 to 9 times | 1,779 | 54.4 | 53.0 | 44.8 |

About half of the table was seen once. That half is worth 5 to 8 points. The smaller the table, the more looking helps (both minus none: 2 -> 10).

## Leaks and detective
- Checked: learning files equal the learning halves, layouts hold only "x", no page is in both halves. Line lengths and paragraph starts of the judged pages are given, as the rules allow.
- Footnote: habit 11 was dropped after measuring plant and star pages, which include the judged ones.
- My detective gets 31 to 48% on real against real, so it does not cheat. On the program 90 to 98%; repaired and without ruts 84 to 92%.

Files: check.txt, run1 to run4.txt, retune.txt, words.txt, mydet.txt.
