# Which readable ciphers would hide from our tests? Written 2026-12-24 before any run
**Why.** The judge of [../recut/FINDINGS.md](../recut/FINDINGS.md) found no text that matches the Voynich's order numbers *and* its small word stock *and* can be read back. One family was not tried: every Voynich **word stands for one letter** (or syllable), and each letter owns many words, from which the writer picks freely. Then the word stock can match exactly and the text can still be read back, because each word belongs to one letter only. An old relative: Trithemius' Ave Maria cipher (printed 1518), where each letter becomes a whole word. A plain idea: 21,700 words would hold only about 21,700 letters, some 4,000 Latin words.

**Ciphers built** (Latin, Italian, German; two seeds). The Voynich's own words, shared out so that each unit's words together are as common as the unit:
- L: word = letter. S: word = syllable (cut after each vowel group; commonest 400, others spelled by letters). P: word = pair of letters.
- L30: L with 30% empty words from a set of their own.
The writer picks among a unit's words by their Voynich frequency times the join habit (strength 1 and 2).
**Control for each:** the same with the units shuffled first (no message).

**Scores:** map (repeat, groups; ../joinfree/jf.py, settings unchanged), tie, and total order with its join share (cost.exe, as in ../recut).
**Hides:** groups z under 2 in at least 5 of 6 texts of a kind. **Matches:** also tie 35 to 65, total order 0.20 to 0.30, join share of 90% or more (raw). Voynich: groups 0.1 / 0.4, tie 53 / 43, order 0.26 / 0.23, raw share 95 / 91%.
**Reading.** A kind that does not hide is unlikely for the Voynich. A kind that hides and matches is the best cipher candidate so far; then build a sharper test for exactly that kind (sort words into about 23 hidden letters), prove it on these texts, and only then try it on the Voynich.

**Added after the letter rows (2026-12-24), before the others:** letter rows do not hide (groups 8.7 to 17.8, shuffled -0.7 to 1.0). New kinds: K1000 and K250: word = letter, but the whole table is redrawn every 1,000 or 250 words (a changing key). Total order is computed only for join strength 1; the first run stopped on a missing cost.exe line and ran out of time.

## Second test: a key that changes (written 2026-12-24 before its runs)
Seen: K1000 and K250 hide completely (groups -1.5 to 2.1). The map needs a word to mean the same in both halves. If the table is fixed inside a page, then *inside one page* the same pair of words should come back too often.
**Score:** number of times a pair of neighbouring words occurs again within the same stretch, against 300 reshuffles among pairs with the same join (two signs each side), the same place in line and the same stretch. Pooled over all stretches; z. Stretches of 250 and 1,000 words; the Voynich also by real page. Also leaving out pairs whose repeats touch or overlap.
**Practice:** K250 and K1000, three languages, join 1 and 2; passes if at least 5 of 6 above 3 at the matching stretch; the same with units shuffled and look-alikes under 2.
**Voynich:** both ZL and IT under 2: a letter cipher with a table changed per page is unlikely too. Above 3: compare with fakes that recall or copy recent words before saying anything.
