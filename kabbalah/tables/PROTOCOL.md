# Protocol: letter tables and wheels (written 2026-12-24, before any scoring of the Voynich)
Seen beforehand: word counts, sign counts and the 20 commonest words of each scribe, and the earlier findings files. Nothing on order, anagrams or combinations.

**Texts.** ZL transcription, paragraph text as loaded by pixels/dig.py, ch/sh/cth/ckh/cph/cfh as one sign. Scribes 1, 2, 3 separately. Every other text is poured onto the same lines and pages, so word counts are equal.
**Yardsticks.** Latin, German, Italian, Spanish (recut/texts/*_clean), self-citation seed 1, Naibbe, and a letter chain (looks back 3 signs, runs across spaces, restarts at line starts) trained on each scribe.

**Generators, unfitted** (20 signs: 15 letters and 5 vowels; nothing else from the Voynich):
G1 gates (all pairs in alphabet order, row after row); G2 gates with all vowel pairs; G3 name permutations, in the cyclic order Abulafia is reported to use; G4 name interleaved with a running letter and vowels; G5 Llull table (triples of nine letters with T, 20 a column); G6 three wheels of word parts, turned like a counter; G7 three wheels all turned one notch a word, inner ones shifted when the round is full; G8 meditative (keep the last word, move one letter one step on in table order, at times swap two letters or start afresh).
**Fitted**, reported apart: wheels carrying the scribe's own beginnings, middles and endings, in proportion to use; knobs set on scribe 1 only; then join rule, line-start rule and page rule added one at a time.

## A. Main tests
A word is cut into beginning, middle, ending as in pixels/make.py `parts`. The word stream runs on inside a page.
1. **Anagrams.** Pairs of different words with the same signs (3 or more), 1, 2, 3 words apart. Null a: words shuffled inside lines (lag 1 and up). Null b: words shuffled inside pages. Also against word-frequency chance. Control: pairs of equal length differing in exactly two places that are not anagrams. *Found* if z against null b reaches the mark and the anagram ratio is at least 1.5 times the control ratio.
2. **Steps in a fixed cyclic order.** Seven places (first, second, last-but-one, last sign; beginning, middle, ending), 1, 2, 3 words apart = 21 looks, plus three "clean" looks (neighbours differing in that part only) = 24. The ten commonest values. The best cyclic order (exact search) is found on odd folios and scored on even ones, and the other way round. Score = steps forward minus steps back on unseen folios, as a share of all moves. Null: words shuffled inside lines, with the whole search repeated, 100 times. *Found* if the highest z of 24 reaches the mark.
3. **Evenness.** (a) chi-square per degree of freedom of beginning by rest, ten by ten commonest: below 1 = combinations dealt out evenly, 1 = luck, above 1 = favourites. (b) same word again within 10 words, against page shuffle: below 1 = no repeats before the round is full. (c) back again: word i+2 equals word i, against line shuffle. *Table-like* if (a) < 1 or (b) < 0.5 with z at most -3.
**Marks** for 1 and 2: z of 4, or the highest z of any yardstick except those made from tables in practice plus 0.5, whichever is larger. Fixed as a number in practice.txt before the Voynich is scored.
**Practice must** find at least 6 of 8 generators by at least one test, and none of the real languages by test 1 or 2 or by table-like evenness. If not, say so and weaken the conclusion.

## B. Smallest effect caught
Plant in fresh letter chains (which hold no tables): (i) a share s of words are permutations of the word before; (ii) in a share s of words, one part is the next one in a fixed order after the same part of the word before, the rest of the word left alone; (iii) the same but the whole rest is copied too. s = 2, 5, 10, 20, 40%. (iv) a share s of the words in unbroken runs of 20 words from an even three-wheel table of the same parts. 12 texts for each. Smallest effect caught = lowest s found in at least 10 of 12.

## C. Known facts
A fact is matched if the text's figure falls within the span of the three scribes, widened by a quarter at each side. Facts: signs covering 99%; mean length and its spread; next-sign uncertainty; strictness of order; different words; share of the 100 commonest; look-alike kinds; same pair again (weak word order); join inside lines; join over line ends; line-start habit; line-end habit; near twins side by side; doubled words; drift between pages.
"Free" = matched by unfitted generators. "Needs a rule" = only after a rule is added. "Contradicts" = the idea predicts the opposite and the Voynich fails test A.

## Conclusion rule
No main test found and evenness not table-like in all three scribes: strict tables and wheels are out down to the strength in B. Free, unsystematic letter play is not tested by this and must be said to stay open. One scribe found: report, repeat on the IT transcription (../../recut/texts/voynich_IT_* have no pages, so use data/raw if a paged file exists), call open.

## Amendment 1 (after practice, before the Voynich was scored)
Practice (practice_1..3.txt): all 8 generators found by test 1 or 2 in all three layouts; no real language found. But the step score also rises in real languages (z up to 13.2, 9.7, 10.3) and in letter chains (up to 5.9), because any steady one-way habit between neighbouring words gives some best circle. So test 2 gets two marks:
- **Strict mark** (as written): z of 13.7, 10.2, 10.8 for scribes 1, 2, 3. Anagrams: z of 4 (the yardsticks' highest is 3.3, plus 0.5, is below 4).
- **Beyond the joins**: the highest z must beat the highest of 30 fresh, clean letter chains of the same scribe, *and* the gain must be spread: at least 8 of the 10 steps go forward more than back on unseen folios. Passing only this = "something one-way beyond the joins", not a table by itself.
B reports the smallest effect for both. Number of shuffles in B: 40, texts: 10 a setting (found = at least 9 of 10).
"Back again" (3c) is not used for the verdict: German and Spanish also score 0.4 to 0.6.

## Amendment 2 (after the planting runs, before the Voynich was scored)
Planting (power_first_*.txt) showed two faults. (1) Clean letter chains can reach z 11.8 and 14.0 in scribes 2 and 3, above the strict marks. **Strict marks are raised to 13.7, 14.5, 14.5.** (2) The "beyond the joins" mark misses planted tables at every strength, because "8 of 10 steps spread" is too much to ask. **It is dropped.** In its place, description only: each of the 24 looks is set beside the 30 clean chains. Planting is repeated with the raised marks and with finer strengths (anagrams 0.2, 0.5, 1%; evenness up to 95%).

## Amendment 3 (a fault found after the first look at the Voynich)
A computing fault (small whole numbers overflowing) made some "best circles" not real circles, in every text alike. Found because the printout for scribe 2 never ended. By then I had seen: scribe 1 step z 5.8, scribe 2 step z 10.2, anagram and evenness results for both. The fault does not touch anagrams or evenness. Everything with steps is run again; faulty output is in with_bug/. The rule for the mark stays mechanical: the highest z of any language, self-citation, Naibbe or letter chain (30 clean ones), plus 0.5, for each scribe.
