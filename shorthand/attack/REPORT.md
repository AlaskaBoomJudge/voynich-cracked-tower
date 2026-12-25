# Attack on "Can shortened Latin look like the Voynich?" (2026-12-24)
Rules written before my own numbers: [PROTOCOL.md](PROTOCOL.md).

## Verdict: holds with limits
The main result survived. I could not make any mix of known shortening habits look like the Voynich. But two sentences are too strong, one is misleading, and one habit that matters (letters written as rows of identical short strokes) was left out.

## What I checked
| Check | Result |
|---|---|
| **Recount with my own code**, 11 facts, 6 texts | Agrees on every one, within their noise. (My plan said 12 facts and three recipes; I did 11 facts, two recipes, three Voynich samples and Vienna 4135.) |
| **Marks and counts** | Same: best 8 of 21, unshortened 4, scribes 15, 13, 16 |
| **Known answer (the study had none for the total score)** | Three works shortened one way play "the Voynich"; a fourth shortened the same way is scored. Four Latin prose works: it usually gets 17, and 95% get 13 or more. None got 8 or less. With mixed works (verse, Italian, Castilian) 71 to 74% get 13 or more, and 4 to 6% get 8 or less |
| **Wrong recipe in that same test** | Usually 9 or 10. So 8 against the Voynich is no better than two different shortenings of ordinary books against each other. 13 to 21% of wrong recipes reach 13, so a high score would not prove a recipe |
| **Same yardstick for recipes and scribes** | Recipes were judged by three scribes, scribes by two. With two for both, recipes get at most 8, 7 and 7; scribes 15, 13, 16. The gap stays |
| **Without the two line facts** | Best recipe 8 of 19, scribes 14, 12, 15. The gap stays |
| **Are the shorteners fair copies of real shortening?** | Fairly. Real Vienna 4135 (marks as own signs) fits the study's simple marks recipes on 13 of 21, plain Latin on 5. A true match usually gives 17, so not perfect |
| **Three Latin works they did not use** (Trotula, Torrella, Aegidius) | Their 44 recipes: best 8 again. Their three winners 8, 7, 7 |

## My own shorteners
- **4 looser ones:** a steady clerk who always shortens a word the same way, with no extra sign for the stroke: 3 to 6 inside.
- **6 harsher ones:** also m, n, u written as rows of short strokes, lookalike letters merged, ends cut: 4 to 9. On the three new Latin works 2 to 9; dropping vowels with few shapes and short strokes did best (9).
- **150 random mixes** of known habits, some with small words joined to the next and last words cut at line ends: best 10. The nine leading mixes were retried on the three new Latin works and got 3 to 7.
- Judged by plain EVA, where i-strokes are also counted singly: best 10; on the new works 4 to 10. The 10 there leaves only about 870 different words on the choosing works.
- None reached the 13 set beforehand as "breaks the claim", or the 11 set as "weakens it".

## What has to change
1. **"Every recipe with 1,400 or more different words stays at 3.0 or above"** is true only of their 44. Rows of short strokes (m = iii, n = u = ii), a well-known feature of gothic script, bring next-sign surprise down to 2.5 to 3.0 with 1,400 or more different words (often with lookalike letters merged too). That closes a fifth to three quarters of the gap. **The clash itself stays:** the four mixes inside the Voynich range (2.0 to 2.3) keep only 140 to 540 different words; the Voynich has 1,450 to 1,820.
2. **"Never reached by any"** is about their list, not about shortening. Among my mixes, rare-word-near-common-word was reached by 17 of 150, odd line ends by 23 (by simply cutting some last words), identical neighbours by 1. Only odd line starts were reached by none, and poured books cannot show those anyway.
3. **"No better than luck" should go.** Their shuffle deals each fact's marks among the recipes. It shows that passes do not pile up in one recipe. It does not measure how often a wrong text gets 8. The known-answer test does, and says it better.
4. **The pass mark (19 of 21) is one that real Voynich scribes also miss** when judged by the others (13 to 16). Use 13 to 16 as the yardstick, not 19.
5. **FINDINGS section 3** says shuffled or chained versions get 5 to 7. The table shows 4 to 6.
6. **Cut endings, planted test:** 2.9 against 3 in one of two books. Dropping that fact takes the syllable recipe from 8 to 7. Nothing else changes.

## Leaks and late choices
- No sign that recipes were tuned to the Voynich to make them pass. The added round is labelled exploratory. The file times fit "rules first", but cannot prove it.
- Message-free texts score 8 to 16, some as high as real scribes. The score can reject; it cannot confirm. The study says so.

## Prior work to add
From the project's own copies of front pages; I did not open the projects themselves:
- **coforfe/voynich-decipherment-tests**, test 29: medieval Latin with its abbreviations, "No sign, but explains part of the line effect".
- **aregt/voynich-open-research**, V8.3: shortening at the right margin. The study credits aregt for ciphers only.
- **whitehatnetizen/voynich-investigation**: a script measuring next-sign surprise on CREMMA-Medieval-LAT, the very collection the study asks for.
- **seismicgear/voynich-mcmc-annealer**: an "abbreviation" solver with known answers.
The "seems new" line (many shorteners on one list beside real scribes) still fits what is on disk. No web search was made.

## Picture
Numbers match the table. Changes: grey out the two line columns for poured books, since they had no lines of their own; add a dotted line or note at 13 to 16 for real scribes; say that recipes are judged by three scribes and scribes by two; say the self-copying row is the middle of three runs; write "60 common syllables". The slanted labels are readable but small.

## Safe wording
"We tried 44 ways of shortening Latin and Italian, and the attacker 160 more. None looked like the Voynich on enough facts: at most 10 of 21, and 9 on fresh Latin works, while real Voynich scribes get 13 to 16. In a test with known answers, Latin prose shortened the same way nearly always scored 13 or more. So ordinary word-by-word shortening, as we imitated it, is a poor match. This does not rule out shortening followed by another system, a shorthand unlike ours, or spaces that are not word breaks. Text with no message scores just as high as real scribes, so nothing here shows whether there is a message."

## Not tested
A real Latin herbal or medical text with its signs kept; full Tironian notes; shortening then enciphering; false spaces; a real scribe's changing habits; line starts in books with their own lines beyond the seven manuscripts; scribes 4 and 5. My mixes are also imitations, and merging lookalike letters is my own rough choice.

Files: a1.py/.txt (recount, known answer), a2.py/.json (my shorteners), a3.py/.txt (scores), a4.py/.txt (Vienna), a5.py/.txt (new works).
