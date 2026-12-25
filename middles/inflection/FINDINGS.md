# Are the outer parts of Voynich words inflections, as in Latin?

2026-12-24. Marks fixed in [PROTOCOL.md](PROTOCOL.md) before the Voynich was scored. **Attacked afterwards and corrected: read [the corrected version](../INFLECTION_FINDINGS.md) first.** In particular, Latin with shortened stems is not ruled out, and simple copying does not explain the repeated endings.

**Short answer: no sign of it, and nothing points to Latin.** Voynich beginnings and middles do not fall into families that share a set of endings, which every printed Latin book tried does clearly. Neighbouring endings repeat each other a little, but we could not show unlike endings going together. This makes Latin-style endings unlikely. It does not rule out Latin that is heavily abbreviated or in cipher.

| Test (one scribe, 6,000 to 7,000 words) | Voynich scribes 1, 2, 3 | Printed Latin | Best fake | Mark |
|---|---|---|---|---|
| A. Unlike endings go together, next word (z, blunt cut) | 1.0, 3.2, 2.6 | 0.6 to 20.7; 13 of 16 pass | 3.6 | 4 |
| B. Stem families, blunt cut | 0.23, 0.10, 0.32 | 1.27 to 2.63; 16 of 16 pass | 0.71 | 0.9 |
| B. Stem families, cut learned from the text | 0.25, 0.41, 0.27 | 1.24 to 2.88; 16 of 16 pass | 0.74 | 0.9 |

All three scribes together (19,700 words): A 3.9 (mark 8). B 0.29 and 0.56, against 2.7 to 5.0 in eight Latin books and 0.76 to 3.6 in ten other books.

**A. Agreement.** There is a small tie, but it is the *same* ending coming back: about 1 extra pair in 100, z 3.7 to 5.6 with the blunt cut, fading by the third word. Copying or repeating does this. Real Latin also repeats endings, so sameness alone settles nothing. Scribe 2 is the closest call: unlike endings reach 4.1 on the IT reading and 4.3 with joined signs, just over the mark, but only 0.4 and 0.6 with the learned cut. By the rule that both cuts must agree in a claim, I do not count it. Its size is like the weakest Latin books, so this test alone would not exclude Latin.

**B. Stem families.** This is the stronger result. The Voynich sits where free choice of parts, a letter chain and copying sit. When I planted families in Voynich-like text, the test saw them: every stem in a family gave 2.1 to 4.3, half the stems 0.74 to 1.57. The IT reading and joined signs agree with the main result (−0.06 to 0.45 by scribe).

**C. Topic.** Your idea needs one correction: in real Latin the endings carry the subject too (law against letters, one translator: middles z 11, endings z 9). In the Voynich both parts change with page and subject. For scribe 2, plant pages against bath pages: middles 12, endings 15 (blunt); 16 and 13 (learned). Middles hold 66, 72 and 78% of the page news with the learned cut; printed Latin 78 to 96%, so scribe 3 just reaches the Latin range and scribes 1 and 2 fall short (copying fakes reach 80%). With the blunt cut scribe 1 has it the other way round, 33%. So "topic in the middle, grammar at the edge" is not what we see. Subject cannot be told apart from sheet or time of writing here.

**D. Latin in particular?** At 7,000 words no score separates Latin from other languages with endings. At 20,000 words the family score did (Latin 3.0 to 5.0, ten other books up to 2.4). The Voynich has 0.56. That dividing line was found after seeing those books and needs new ones.

## What could be missed
- **Heavy abbreviation.** A real Latin manuscript copied as written (Vienna 4135) fails both marks. Its family scores (0.53 and 0.74 blunt, 0.58 and 1.04 learned) are still above the Voynich's, but it is only one manuscript.
- **Weak endings.** English, French, Hungarian and old Turkish also miss the family mark at 7,000 words. The result is against Latin-like endings, not against every language.
- **Test A is blind** to loose spelling and often to verse, and to agreement touching fewer than about 1 word in 20.
- Ciphers, several written words per real word, and wrong word breaks were not tested.
- The planted-grammar check was added after the Voynich score. The marks were chosen with the practice books in view.

## Files
`lib.py` tests, `run.py` practice, `voynich.py`, `power.py` planted grammar, `table.py` prints any of the `.jsonl` results.
