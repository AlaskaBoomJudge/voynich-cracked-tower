# Can shortened Latin look like the Voynich on every fact at once? (2026-12-24, attacked: holds with limits)

> **CHECKED by a second agent: holds with limits. This box replaces the text below where they differ.** Details: [attack/REPORT.md](attack/REPORT.md)
>
> We tried 44 ways of shortening Latin and Italian, and the attacker 160 more. None looked like the Voynich on enough facts: at most 10 of 21, and 9 on fresh Latin works, while real Voynich scribes get 13 to 16. In a test with known answers, Latin prose shortened the same way nearly always scored 13 or more. So ordinary word-by-word shortening, as we imitated it, is a poor match. One clash stands out: when shortening makes the signs as easy to guess as in the Voynich, too few different words are left. This does not rule out shortening followed by another system, a shorthand unlike ours, or spaces that are not word breaks. Text with no message can score as high as real scribes, so nothing here shows whether there is a message.
>
> - **No shortening recipe matches the Voynich on all facts at once; the best of 44 gets 8 of 21, real scribes 13 to 16**: holds. My recount gives the same counts, and my own fact code agrees on 11 facts in 6 texts. My 160 extra recipes (4 looser, 6 harsher, 150 random mixes of known habits) reach at most 10. The nine leading mixes fall to 3 to 7 on three Latin works the study did not use (Trotula, Torrella, Aegidius); one harsh recipe gets 9 there. The study's own 44 again top out at 8 on those works. With two-scribe ranges for both sides, recipes get at most 8 and scribes 13 to 16.
> - **A score of 8 counts against ordinary shortened Latin**: holds, and is better supported than the study showed. The study had no known-answer test for the total score, so I ran one. Three Latin prose works shortened one way set the range, and a fourth shortened the same way is scored. It usually gets 17, 95% get 13 or more, and none got 8 or less. With verse, Italian and Castilian mixed in, 71 to 74% get 13 or more and 4 to 6% get 8 or less. Wrong recipes usually get 9 or 10.
> - **The best recipe is 'no better than luck' (dealt marks give 8 to 10)**: misleading, drop it. The deal only shows that passes do not pile up in one recipe. It does not say how often a wrong text gets 8. Use the known-answer test instead.
> - **Real shortened Latin (Vienna 4135) gets 3 of 21**: holds with limits. The count was recomputed: 3 with marks joined to letters, 6 with marks as own signs, 4 with marks removed. With short strokes merged it gets 5. It is one manuscript of church prose, not a herbal.
> - **Central clash: every recipe with 1,400 or more different words stays at 3.0 bits or above**: fails as a general statement; a weaker form holds. Writing m, n and u as rows of short strokes, a known gothic habit the study left out, gives 2.5 to 3.0 bits with 1,400 or more different words. No recipe got inside the Voynich range (2.0 to 2.3) with a rich vocabulary: the four mixes that got inside keep only about 140 to 540 different words, against 1,450 to 1,820.
> - **Four facts are never reached by any recipe**: true of the 44 only. Of my 150 mixes, 17 reached rare-near-common, 23 reached odd line ends by cutting some last words, and 1 reached identical neighbours. Odd line starts were never reached, but books poured into Voynich lines cannot show them.
> - **The shorteners are fair to the idea**: mostly holds. Vienna 4135 with marks as own signs fits simple marks recipes on 13 of 21, against 5 for plain Latin. A true match usually gives 17, so they are not perfect copies. Left out: short strokes, steady clerks, small words joined to the next. Adding them did not change the main result.
> - **The pass rule of 19 of 21 is a fair bar**: too strict. Real scribes judged by the other two get 13 to 16 and would fail it. The yardstick should be 13 to 16. The conclusion does not depend on this, since no recipe reaches 13.
> - **A high score would not show a message**: holds. Texts without a message score 8 to 16 in the study's table, and wrong recipes reach 13 or more in 13 to 21% of my known-answer comparisons.
> - **What would have to be added (built-up signs, a source of copies, a line-start rule)**: exploratory only. These steps were built to copy Voynich facts, and one round was added after scoring. Both are stated openly. The built-up-signs item should now mention short strokes as a partly known habit.
> - **Prior work is credited**: incomplete. From front pages on disk, add coforfe test 29 (medieval Latin with abbreviations, explains part of the line effect), aregt V8.3 (shortening at the right margin), whitehatnetizen (script for next-sign surprise on CREMMA-Medieval-LAT, the collection the study asks for) and seismicgear (abbreviation solver). The 'seems new' line still fits what is on disk; no web search was made.
> - **Small errors**: to fix. FINDINGS section 3 says shuffled or chained versions get 5 to 7; the table shows 4 to 6. The cut-endings planted test was 2.9 against 3 in one of two books; dropping that fact only lowers the syllable recipe from 8 to 7.

Rules written first: [PROTOCOL.md](PROTOCOL.md). Picture: [facts.png](facts.png). All recipes: [score_main.txt](score_main.txt), [score2.txt](score2.txt).

## Answer
**No recipe we tried does.** The best of 44 ways of shortening gets 8 of 21 facts inside the Voynich range. Unshortened books get 4. Each real Voynich scribe, judged by the other two, gets 13 to 16. Text without any message gets 8 to 16.
This speaks against ordinary shortened Latin or Italian written out word by word with these methods. It does not rule out shortening followed by a further system. Nothing was read or translated.

## 1. Real shortened writing on disk
- **One good Latin source:** Vienna 4135, 15th century church prose, about 29,800 words with its signs and its own lines. It gets only 3 of 21 inside, 10 outside. With marks counted as separate signs 6, with marks removed 4.
- Six other manuscripts copied as written (Castilian, French, Dutch, three German) get 5 to 8.
- **Missing:** a Latin herbal or medical book with its signs kept. We know of no ready one, and could not search. Worth asking for, none downloaded: CREMMA-Medieval-LAT (HTR-United, GitHub, signs kept) and CATMuS Medieval (Hugging Face, many manuscripts); sizes not known here. Trevet on Livy, Vienna 4680 and Sorbonne 193 are noted in guides/MANUSCRIPT_LIST.md as Latin with signs, but short or broken up.

## 2. Fact by fact, 44 recipes
| | Facts |
|---|---|
| **Tell us nothing** (unshortened books pass too) | how often word pairs come back; common words drifting; signs drifting. Number of different words also passes unshortened |
| **Shortening helps, many recipes reach it** | word length (20 of 44); ending families fade (18); word pairs once the join is held (20) |
| **Reached by a minority, some by one recipe only** | share of words used once, spread of word length, tie of start to end, join between words (10 inside, the rest near), ten commonest words (1), lookalike neighbours (3), starts x ends in use (2), signs keeping to their places (3), easy-to-guess signs (1), weak order two words apart (1) |
| **Never reached by any** | identical neighbours; rare words one sign from a common word; odd line starts; odd line ends |

- By the preset rule, **no fact is one that "any shortening explains"** (inside for three quarters of recipes, outside for plain books).
- **The central clash: easy-to-guess signs against a rich vocabulary.** The surprise of the next sign is 2.0 to 2.3 bits in the Voynich and 3.2 in unshortened books. Scribal marks, word signs and syllable signs push it up (3.2 to 3.6). Only harsh cutting pulls it down, and only keeping two letters gets inside (2.31). That leaves about 255 different words in 5,000, where the Voynich has 1,450 to 1,820. Every recipe with 1,400 or more different words stays at 3.0 or above.
- **Letter shapes set by place in the word** (a known habit) move the "signs keep to places" fact the right way.
- **Line starts and ends are not a fair miss for the poured books**, which have no lines of their own. The seven real manuscripts do: line starts 0.00 to 0.12 against 0.28 to 0.50 in the Voynich; line ends 0.05 to 0.12 against 0.12 to 0.21, so ends come close and starts do not.

## 3. Closest recipe
- Marks + 30 word signs + some cut endings: 8 inside, 6 near, 7 outside. Two others also have 8 (100 word signs; syllable signs).
- **That is no better than luck.** Dealing the same marks at random among the 44 recipes gives a best of 8 to 10. On three works kept back it falls to 5 inside.
- Shuffling its words, or replacing them by a letter chain, still gives 5 to 7. So most of what it passes does not come from the Latin.

## 4. What would have to be added
These steps were built to imitate Voynich facts, so passing is **not evidence**. 33 combinations on the three best, then one full package on all 44 (this last round was added after the first 44 had been scored, so it is exploratory).
- Best on the choosing works: 11 of 21. Best on kept-back works, among those checked: 11. No recipe reaches 19.

| Added step | What it mends | Known in the Middle Ages? (general knowledge, not checked here) |
|---|---|---|
| Whole-word signs | join, starts x ends | Yes for a small set; 100 is a stretch |
| Letter shapes by place in word | signs keep to places | Yes |
| Last word cut to fit the line | line ends, though ours overshoots | Yes |
| Extra sign at line starts | line starts | Only for verse, paragraphs and lists as far as I know |
| About 3 words in 10 copied and changed from just before | lookalike and identical neighbours | As a slip yes, as a habit no |
| Each sign drawn as two strokes from a small set | easy-to-guess signs | As cipher or notation possible; I know of no such shorthand. It makes words too long |
| Joining rule between words | nothing here: it overshot when used alone | Not known to me for Latin script |

**Smallest set for the idea to survive:** at least build-up spelling, a source of lookalike and identical neighbours, and a line-start rule. The first two are not known shorthand habits. Even together they left rare-words-near-common, places, word length or drift unmet.

## 5. Controls
- Outside self-copying program: 10, 14, 13 inside (it was designed to imitate the Voynich). Letter chains of three signs learned from the Voynich: 13 to 15. Copy-and-change: 11 to 16. Naibbe cipher: 10.
- So a high count would not show a message either. A pass means "not excluded", no more.
- Planted line signs, copying, joining, shuffling and cut endings each moved their own fact, in one of two books only just for the endings (2.9 against a mark of 3). The two drift facts had no planted test.
- Other alphabets: plain EVA gives a best of 8, long runs joined into one sign also 8. The unreachable facts stay nearly the same: with joined runs line ends become near, with EVA three recipes reach rare-near-common.

## Limits
- Rules used at random per word. A real scribe has habits, and could shorten more in some places than others.
- Few texts: four to choose, three kept back; kept-back results include verse and one Castilian book. The Italian is from a printed edition with reading errors.
- Range taken over all scribes, which is generous to the recipes. Scribes 4 and 5 are too short. ZL and IT are two readings of the same pages.
- Spaces taken as written. If Voynich spaces are not word breaks, this test does not speak to it.
- The facts are related to each other, so 21 is not 21 separate proofs.
- Not tested: jumps at page turns, room left at line ends, drawings, labels, full Tironian notes.

## Who tried it before
- **The idea is old.** Feely (1943) and Gibbs (2017) claimed readings in abbreviated Latin, both rejected; D'Imperio (1978) kept shortened Latin open.
- **Tests before ours:** smitterer/voynich_manuscript found real abbreviated texts much harder to guess (3.05 to 3.83 bits against 2.1 to 2.5) and left abbreviation open. Pantani/voynich reports that abbreviated Latin fits worse than message-free generators. aregt/voynich-open-research and Savirinc tried solving shortened Latin with ciphers. incrediblecrab compared 109 manuscripts as written for the join between words. ideas/shorthand.txt here tried nine squeezes on three facts. mruckman1/voynich_2 argues for Italian syllable shorthand on three measures.
- **Seems new, not found by us:** many shorteners at several strengths, scored on one fixed list with real Voynich scribes and message-free text on the same scale.

## Files
recipes.py (shorteners), facts.py (measures), texts.py, practice.py/.txt, run1.py, run2.py, score.py, score2.py, score_main/eva/group.txt, pic.py.
