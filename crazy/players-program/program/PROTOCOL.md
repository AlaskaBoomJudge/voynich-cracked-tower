# Program: plan, written before scoring the Voynich (2026-12-24)
**Earlier work here:** no search for opening and closing pairs was found.

**Question:** is there a pair (opener, closer) that nests inside paragraphs?
**Candidates:** signs, word starts (1 or 2 signs), word ends (1 or 2 signs), whole common words. Both members at least 40 times, neither more than twice as common as the other.
**Measure for a pair:** the share left unmatched when brackets are matched in order inside each paragraph of 10 words or more (0 = perfect program). Balance is read after each word. An unread word counts as nothing.

**Two chance cases, and a pair must beat both.** (A) order: the middle lines of a paragraph change places and inner words move inside their line, neighbour habits kept as in the two-players plan. Paragraph totals stay. (B) totals: words change places between paragraphs of the same sheet, same third of the paragraph, same kind of place (top line or not; first, inner, last in line), neighbour habits kept. A pair's score is the smaller of its two z values.
**Main score:** choose the best pair on half of the sheets, take its score on the other half; average over 20 random halvings, both ways. Chance level: the same whole search run on the fakes themselves, 599 of each kind; the worse of the two p values counts.
**Pass mark:** p 0.002 or better in ZL and IT for scribe 1 or 2+3, and a pair with less than 15 in 100 unmatched. A lower p with much left unmatched is a habit, not a program.
**Practice.** Must be found: ordinary Latin with nested opening and closing words put in, the same with 10 in 100 brackets lost, brackets hidden as a sign inside ordinary words, real computer code. Must not be found: ordinary books, join-only fakes, self-copying text, Naibbe cipher.
**Known blind spot:** openers standing only at line starts, because those stay in place in chance case A apart from line order.

## Amendment 1, after one practice run, before any Voynich score
The first planted text was found (held-out z 4.0) but the search was far too slow and tried 13,520 pairs. Now neither member may be more than 1.25 times as common as the other (a bracket and its partner are equally common), and the counting is done by a small compiled helper (match.cs). The planted words are now XX and YY, which share no sign. First run kept in practice_first_try.txt.

## Note after practice, before any Voynich score (no rule changed)
All eleven planted texts were found, held-out z 1.6 to 9.9, with 0 to 19 in 100 unmatched. None of the fakes came near (z below 0). But most ordinary books also beat chance on the p value (z up to 2.4): set phrases such as Spanish "he aqui" have an order and stay together. They leave 22 to 83 in 100 unmatched. So the rule "less than 15 in 100 unmatched", fixed above, is what separates a program from a phrase. A low p with more left over will be reported as word order, nothing more. `latin_clean` and `latin_egerton` are the same text and count once.
