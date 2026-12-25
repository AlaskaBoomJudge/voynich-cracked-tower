# Are some Voynich words fillers, placed by a rule? (2026-12-23, written before any Voynich result)
**Idea.** If dummy words stand between real ones, they hide the order of the real ones. Leaving out the right words should bring it back.

**Measure.** Order = bits the previous word saves in guessing the next word of the same piece of line, on lines not used for learning, less the same after shuffling words inside the piece. Unreadable words and drawings end a piece. For each rule: order among the words left, less the average after leaving out the same number of equally common words by chance ("gain"). Rules that depend only on the word itself are compared with random sets of equally common words; rules that depend on place, with random tokens.

**Rules, fixed now**
- Place: first word of the line; last; both; every second word (both ways) and one in three or two in three (all phases), counted per line and per page.
- Neighbour: words within one change of the word before; same first sign as the word before; same last sign.
- Form: words that begin with, end with, contain, or lack each common sign; words of 1 sign, up to 2, up to 3, 6 or more; words with any tall sign, or none.
- Particular words: each of the 20 commonest; the 5 commonest together; the 10 commonest; words used once.
- Signs inside words: the first sign, last sign, first two, last two, every second sign mean nothing.
- Combinations: greedy, up to 6 rules chosen on half the pages, scored once on the other half.

**Line edges** need their own test, since one dummy a line hides little order. If the first or last words are dummies, order should run on from line to line once they are skipped. "Bridge" = the same saving for the last kept word of a line and the first kept word of the next line of the paragraph, skipping 0 to 2 words at each edge, less the same with next lines dealt at random.

**Proof.** Pliny, Italian and German with planted fillers. Fillers for the place rules are ordinary words of the same book, so they do not look odd: (1) first word of each line, (2) last, (3) every second word, (4) every third word, (5) words with a marked first sign, 30%, (6) a one-sign variant of the word before, after 35% of words, (7) five dummy words, 35%, (8) a meaningless first sign on every word. Works if the planted rule or a near copy (same words, overlap 0.8) has the largest gain, or the combination wins back half the lost order, in at least 2 of 3 languages for each kind. Kinds that fail are named as not covered. Untouched books show gains that mean nothing.

**Verdict**
- SUSPECT: a rule or combination gains at least 50% of the text's own order in all three scribes and both readings, and more than in every one of 10 made-up books per scribe that have only the known tie between neighbouring words ("two-sign seam" books, spellings/seam.py).
- CLEARED, for the rules and kinds covered: the proof works and no rule does this.
- Otherwise undecided. Line edges: suspect if skipping lifts the bridge by 2 standard errors and to half the order inside lines, in all scribes and both readings.
- This never clears fillers in general. Fillers placed by a secret or irregular rule stay possible.

## Amended after the first proof ([known_first.txt](known_first.txt)), before any Voynich result
- Found at once in all three languages: kinds 1 and 2 (by the bridge), 3, 4, 5, 8. Kinds 6 and 7 were not reliably found.
- Why 7 failed: the commonest words have too few equally common partners, so the chance version was often the rule itself. Why 6 failed: cutting signs off words makes neighbours identical where look-alikes are common, and that beats every other rule.
- Changes: (a) a rule must also raise the plain order above the text's own, not only above chance; dropping real words almost never does that. SUSPECT now needs both at +50%. (b) For rules about particular words only the plain order counts. (c) Combinations choose by plain order and stop when a step adds less than 5% or 0.01. (d) Rules that cut signs off words are ranked apart from rules that drop words.
