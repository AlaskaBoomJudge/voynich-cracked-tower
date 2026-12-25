# Attack on the battle of the fakes, round one
2026-12-25, Claude Opus 5.6. **Verdict: holds with limits.** Nothing in battle/ was changed. No outside code was fetched or run.

## Short answer
- The numbers repeat, and no program saw the judged words. Fresh texts give drift 67, echo 66, big wheel 62, Markelov 59.
- **"Drift beats Markelov, not a tie" does not hold by the battle's own rule.** The mark was 95% of redraws. The battle had 95.5%; fresh texts give 91.6%.
- Still, the drift wheel scored above Markelov in every match I ran: 4 repeats, 4 on another reading, 5 other ways to deal the sheets, 2 on pages outside the battle.
- **The lead depends on the choice of tests.** Without the five sign-table tests Markelov is level or slightly ahead on the battle's pages (69 to 67). On scribe 2's pages he stays behind (69 to 75).
- **The copying check can be fooled.** A smudged reprint of real pages passes it with 89.5 points.

## 1. Leaks: none that help us
- Every program got the same layout filled with dummy words, same seed: the output was identical, word for word (A1 and B2, all eight). Learning and judged halves share no sheet and no page. [leak.txt](leak.txt)
- One tiny leak favors Markelov: in A2 his line-start weights and word-length limit are his published ones, set on the sheets judged in A2.

## 2. Other seeds, reading and pages
All tests / without the five table tests. [tables.txt](tables.txt), [redraw.txt](redraw.txt)

| | Drift | Echo | Big wheel | Markelov | Drift ahead of Markelov in redraws |
|---|---:|---:|---:|---:|---:|
| Battle as published | 67 / 67 | 67 / 66 | 62 / 61 | 58 / 67 | 95.5% |
| Fresh seeds, 20 texts | 67 / 67 | 66 / 66 | 62 / 61 | 59 / 69 | 91.6% |
| Reading IT2a, 15 texts | 67 / 67 | 67 / 66 | 62 / 61 | 58 / 67 | 95.3% |
| Sheets dealt at random, 5 deals, 12 texts | 64 / 63 | 64 / 63 | 59 / 57 | 53 / 62 | 97.0% |
| Scribe 2's bathing and plant pages, 16 texts | 73 / 75 | 73 / 75 | 72 / 72 | 60 / 69 | 99.9% |

- Echo fell behind Markelov once (61 to 64, one random deal of the plant pages).
- The two random deals of the star list are unfair to him: his settings were fitted with another word sheet, and he drops to 37 and 41. The three plant deals are a gift to him (settings tuned partly on judged sheets): 63 against drift's 69.
- Scribe 2's pages were used to pick the tests, the plant group is small (973 judged words), and only one direction was run. The wheels' strengths for the plant group came from the bathing pages, because it is too short to set them.
- On IT2a his settings are those fitted on ZL.

## 3. Weights and dropped tests
[weights.txt](weights.txt), from the battle's saved scores.
- Random weights for the seven kinds: drift above Markelov in 85%, echo in 82%. First place: echo 39%, drift 36%, repaired Markelov 11%, Markelov 7%, big wheel 7%.
- Redrawing kinds as well as tests: drift ahead in 82%, echo in 76%.
- Dropping any single test: drift stays 5 to 13 points ahead. Six other ways to give marks: drift stays first.
- **What does flip it:** no table tests (67 to 67), or his own 12 measures only (84 to 72 for him).
- If his measures and ours each count half: drift 68, echo 65, Markelov 64, big wheel 63.

## 4. Bias toward our own
- **Real, and it decides the margin.** 22 of 34 tests are ours; he gets 43 on those and 84 on his own. Five tests compare tables that our wheels are built from.
- Not only an artifact: given all learning sheets as word memory, his program still fails the tables of sign pairs, joins and line ends by 6 to 23 error widths. That is a true weakness.
- **Amount of real text:** our wheels learn from all sheets, his words come from one. One-sheet wheel: 42. But his settings were tuned on more sheets, so that match is not equal either.
- His word sheet matters: 51 to 64 in A1 over twelve sheets, 42 to 53 in B1 over three. The battle's sheet is his best or nearly his best. None reaches the drift wheel's battle score. [model_sheet.txt](model_sheet.txt)
- We entered four wheels to his one. Our plain big wheel leads him by only 4 points, ahead in 74% of redraws: not settled.
- Paragraph tops work the other way. Without them the gap grows (78 to 63).
- Not fixable here: our wheels' design comes from people who saw the whole book.

## 5. Cheater control: works on crude cheats only
[cheats.txt](cheats.txt)
- **Smudged photocopier:** real pages with one sign changed in every fourth word. Score 89.5, runs of four copied words 0.0%. It passes and would win.
- **Snippet paster:** three real words at a time. Score 60.5, 0.8 to 1.9% in runs. It passes too.
- The battle already prints the cure but does not use it: the count with one sign of slack. The smudged copy gets 100% there, real unseen pages 5 to 7%.
- **No contestant is guilty.** With slack they stand at 1 to 7%, like real pages.
- Repair: also throw out anyone more than 2 points above real pages on the slack count. That catches the snippet paster as well (9.5 to 16%). The "one sheet" side rows would need a look: up to 10%.

## 6. Facts in CONTESTANTS.md, checked on public pages
| Claim | Result |
|---|---|
| Skribe: 73 of 88 unseen, real against real 78 of 88 | **Right**, in its [results table](https://github.com/quimqu/voynich-scribe/blob/HEAD/scribe/results_holdout_table.txt). The front page still says 75 |
| E3: 33 of 40, swapped 28; unfitted 28 and 24 of 31 | **Right**, in its [report](https://github.com/beyse/voynich/blob/HEAD/results/mechanism/e3/report.txt). Note: 33 is for learning on EVEN sheets. Our A1 direction is the one with 28 |
| Syllables: word-pair rate 0.28, 140 pieces, swapped error 4.29% | **Right** for 0.28 and 140 merges ([settings](https://github.com/SachekDenis/voynich-fingerprint/blob/HEAD/frozen/FROZEN_CONFIG.json)) and 4.29% (front page). I did not confirm that the stored pairs are real Voynich words, nor that the author "admits" looking at the test half |
| Remote Fox `gen_e`: shortened alphabet, Currier B, 25 to 30 of 36 | **Right**, by the notes in the [code](https://github.com/Bystroushaak/lets_crack_voynich/blob/main/scripts/archive/gen_e.py). The missing helper is imported by the file, so it will not start without it or a stand-in |
| Markelov: 19 of 19 on 12 unseen sheets, MIT | **Right** on his [front page](https://github.com/amarcus/voynich). The 361 words are not stated there; I counted them on disk |

I read these pages through a tool that summarizes them.

## 7. Picture
The numbers match the tables. Two things to change:
1. The heading "Programs that learned from the same real sheets" misleads. Markelov's words come from one of those sheets.
2. Say on the picture that most tests and four of the fakes are ours.

## Safe wording
"In our own first test, using only fakes we already had, our drift and echo wheels scored 67 of 100 and Markelov's program 58. The real book's other half got 96. The wheels also came out ahead on another reading and on other pages. But most of the tests are ours, our wheels learn from more real text, and on Markelov's own measures he wins. Without five tests that suit our wheels, it is about level on these pages. So we cannot say who has the best fake, and the best-known outside rivals have not been tested."

## Not tested
- The skribe, E3, the syllable generator, Remote Fox's program, W10, Timm's own text.
- A full new search of Markelov's settings for the swapped halves. By his own error measure his published settings fit the A2 learning sheets better (16) than our search did (20), so our search was too short.
- Judges chosen by someone other than us.
- The class of finished texts, and human gibberish.
- Whether adding a paragraph rule to a wheel, or giving all programs truly equal text, changes the order.

## Files
lib.py (set-up), run.py (fresh matches), leak.py, weights.py, tables.py, model_sheet.py, cheats.py, their .txt outputs, and .pkl files with every single measure. Run from battle/: `python -W ignore -X utf8 -B attack/run.py zl.pkl 70000 20 A1 A2 B1 B2`. The redraw figures in redraw.txt came from a short script typed in by hand, the same method as in weights.py.
