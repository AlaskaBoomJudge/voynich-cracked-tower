# Can ordinary scribal mess explain the weak tie between neighbouring Voynich words?

Written 2026-12-24, before any new manuscript was found, downloaded or scored.

**Already seen:** the judge's measure ([medieval_check/judge_med/jstat.txt](medieval_check/judge_med/jstat.txt)). Voynich scribes 2 and 3: 49 (ZL), 42 (IT); scribe 1: 18, 10; made-up look-alikes and Naibbe 6 to 21; 12 medieval books 111 to 1,201; seven languages' gospels 190 to 696. The measure was picked after seeing the data, so this is its fresh test. Also already seen: the five Castilian books among the 12 come from semi-paleographic transcriptions (scribes' spelling and many of their word breaks kept, abbreviations expanded) and scored 509 to 1,201.

**Question:** does any real manuscript, transcribed as written, tie its neighbouring words as weakly as the Voynich?

**Measure:** thousandths of a bit saved per word by knowing the word before, 100 commonest words, learned on one half (alternate 500-word blocks), tested on the other. Code: `tie` in jstat.py, with one change fixed now: only pairs inside a line count, wherever a text has its lines, because words split over a line end are often unmarked. The Voynich is measured again the same way. Texts without line breaks are measured both as they are and beside the Voynich run together.

**A manuscript qualifies if**
- it is one manuscript, running text, 8,000 words or more;
- a person transcribed or corrected it (raw machine reading does not count);
- its spelling is as the scribe wrote it. *Tier A* also leaves abbreviations and word breaks as written; *tier B* expands abbreviations or tidies word breaks.

Texts are cleaned only of markup, folio marks and editors' notes. No spelling is evened out, except as a second row for comparison.

**Comparison:** always at equal length. V = mean over Voynich stretches (scribes 2 and 3, ZL and IT) of the same number of words as the manuscript, 21,700 at most. Every row also gets its shuffled version, which must come out near 0 (within 5).

**Verdicts**
- **Scribal mess can explain it:** at least one qualifying manuscript of continuous prose comes out at 1.25 V or less. One is enough to show that it can happen; then look at why.
- **Scribal mess does not explain it:** at least 8 qualifying manuscripts, in 3 languages or more, at least 4 of them tier A, and every one at 2 V or more.
- **Undecided:** anything else.

Lists, tables, verse and glossaries are reported apart and count for neither verdict.

**What this cannot show:** a "does not explain" leaves cipher, invented text, a list-like book, a language unlike those tested, and a misread alphabet all open. It would only close the door on "an ordinary book, just messily written".

**Would move the theory odds:** "does not explain" moves the plain-language theories down by one point at most, since weak word order was already counted. "Can explain" moves them up by two or three.

## Settled after seeing the list of finds, before any file was downloaded or scored
List: [MANUSCRIPT_LIST.md](MANUSCRIPT_LIST.md). Only samples of a few words were seen.
- **Tier A strict** = abbreviation signs kept and the scribe's word breaks kept by a written rule or plainly visible in the samples (Salamanca 2709, BnF fr. 412, the Early New High German corpus). The other finds are **tier A signs only**. "Scribal mess does not explain it" needs at least 4 strict ones.
- One work or one manuscript counts once. Several German manuscripts by different scribes count one by one.
- Punctuation glued between words is a word break. Abbreviation signs stay part of the word. Where a file marks a word split over a line end, the halves are joined and put on the first line; where it does not, nothing is done.
- Recipes, formula books (Formulary of Frederick III) and extracts are reported apart, as set above.
- Doubtful human checking (Herne, Cod. 4135, Cod. 2875) is stated beside the row.

## Second question, added 2026-12-24 after Vienna 4135 came out at 0.9 V: weak in the same way?
Seen before writing this: seam books (last two signs to first two) carry 93 to 97% of the Voynich's order bits, 29 to 58% in eight real books, and 147% in Vienna 4135, so that control over-learns rare endings and is void there.
**Fairer test (deep order):** swap only words that share place in line, first sign(s) and last sign(s), inside blocks of 1,000 words. Every tie from word end to next word start stays exactly as it was. Deep order = extra bits the predictor needs after the swaps, per word that really changed, mean of 4 swaps. Two versions: one sign at each end, two signs at each end. Marks over letters are dropped first, for all texts alike, so that a "sign" is a letter.
- Must hold, or the test is void: seam books near 0; Latin, French, Dutch, German books clearly above them.
- **Weak in the same way:** Vienna 4135 lies as near to its floor as the Voynich does (both under a quarter of the weakest other book).
- **Different kinds of weak:** Vienna 4135 is at least twice the Voynich and above every seam book.

## Outcome
Results and the judge's corrections: [../recut/FINDINGS.md](../recut/FINDINGS.md), 4 and 5. The one-sign version of the swap test is void. The preset verdict "can explain it" was met formally, by one manuscript, at full length only.
