# How Jackdaw thinks
2026-12-25, Claude Opus 5.6; the owner's idea. **Attacked: holds with limits** ([attack/REPORT.md](attack/REPORT.md)). Rules: [PROTOCOL.md](PROTOCOL.md). Numbers: [run.txt](run.txt), [more.txt](more.txt).

![picture](mind.png)

- **It mostly uses the word and the line.** Copies trained with a short view: last sign only 2.29 bits per sign, plus the word so far 2.06, plus the line 1.93, plus earlier lines 1.85 (2 of 8 sheet groups). Earlier lines are worth about 0.08.
- **One eye watches for the end of the line.** Without it, guesses at line ends get worse by 0.82 bits, at ordinary spaces by 0.008.
- **It keeps track of the layout:** first line of a paragraph 96%, which word of the line 34%. An untrained network gives 74 to 82% and 24 to 28%. The same model on Latin poured into the lines drops both (51%, 12%), because there the layout is useless. So Voynich spelling is tied to the layout, as counting had shown.
- **It hardly copies, and that says nothing about the book.** The same design did not learn copying even from a text full of copies.

**Withdrawn after the attack:** the eyes sorting themselves into near, line and page (I built that in); "without being told" for first lines (paragraph ends are marked in its input); most of the list of signs helped by earlier lines.

**A clue it left, not attacked, picked after looking:** lines rich in *t* stand next to lines rich in *t* in the same paragraph: 16.1% of words have a t after a t-rich line, 12.4% after a t-poor one (shuffled lines 14.9 and 13.6). Gone two lines away; not seen with scribe 3.
