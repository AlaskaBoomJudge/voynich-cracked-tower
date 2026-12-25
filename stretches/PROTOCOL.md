# Word-neighbour matching on the two longest even stretches (written 2026-12-24, before any Voynich matching here)

**Question.** The Voynich changes too much from part to part to be attacked whole. Does the word-neighbour match work on one even stretch alone? Star list f104r to f116r (9,907 words, scribe 3), then bathing f75r to f84v (6,957 words, scribe 2). With unreadable words left out, the loader keeps 9,860 and 6,800 (ZL), 9,702 and 6,773 (IT).

**Method.** Same score and search as guides/match2.py. The search was rewritten in C# (st_solve.cs) because the machine is shared; st_check.txt shows that it reaches the same scores and as many right words.

**Already known, so not a surprise:** whole-book Voynich gave nothing; 10,000 words of hidden Latin gave 43 of 78 with a full-size guide.

## Guides (19)
Medieval Latin; all Latin except the Bible; small Latin star books (Scot, Torrella, Bacon); small Latin bath and medicine books (Viterbo, Trotula, Platearius, Aegidius); all Castilian; small Castilian star and stone books; Italian; medieval German manuscripts; one French manuscript; Old Testaments in Latin, Italian, German, Spanish, English, Hungarian, Finnish, Turkish, Hebrew, Korean. No Occitan text is on this disk, so Occitan is not tested. A hidden book is always taken out of every guide.

## Scores that need no answer key
The text is cut into two halves (alternate blocks of 500 words). Each half is solved alone, 8 searches.
- **Halves:** share of the common words (up to 110) that get the same guide word in both halves, less luck (words of like frequency exchanged).
- **Agreement:** how often the best four searches agree, mean of the two halves.
- **Unseen half:** how well the solution of one half predicts neighbours in the other, per 1000 pairs.

For each text the figure that counts is the **highest over all 19 guides**. Controls get the same 19 tries, so the number of guides is paid for.

Added after six development rows, before any control or Voynich row (halving a short text costs too much): two scores from the **whole** text, also with no key.
- **Whole agreement:** how often the best four of the searches on the whole text agree.
- **Whole fit:** how much better the solved guide explains the neighbours than no word ties at all, per 1000 pairs. Any text can be fitted a little, so only the comparison with controls counts.
Searches were cut from 8 to 6 (30 starts each) to save time.

## Practice
Development books (used to choose the score): Platearius, Torrella, Columella, Chirino, Picatrix, Libro dei colori, German surgery F120, Spanish gospels.
Exam books (choice frozen before): Scot, Bacon, Herbarium, Aegidius, Celsus, Livy, Jerome; Libros del saber, Lapidario, Lilio, Sevillana, Compendio; Crescenzi, Ricettario, Spezi; German F116, F137, F112, F065; gospels in Italian, English, Turkish, Hebrew; and as real messy copying Vienna 4135 (Latin). French fr. 412 and Dutch Herne have no guide in their language: they must not pass.
Each at exactly 9,907 and 6,957 words. Truth is measured on the whole text: right among those of the 100 commonest words that the guide list has.
Hard cases on exam books: two and three random spellings of the 300 commonest words; abbreviations (half of the longer words cut to three letters, so different words fall together; small words such as per, pro, prae written alike).

## Controls that must fail (made from each stretch, both transliterations)
- words shuffled inside lines: 10;
- made-up text that keeps the place in the line and the tie from the last two signs to the next first two: 20;
- copy-and-change text of the same length: all there is, 9 to 15 pieces.

## Choice frozen after the development books and 14 development controls, before the exam (2026-12-24)
Development showed (st_dev.jsonl, st_devctl.jsonl): right solutions (43% or more right) had whole agreement 0.73 to 1.00, poor ones 0.26 to 0.56, made-up text 0.28 to 0.35. Halves is weaker, because a half is too short. Whole fit separates language from made-up text sharply but not the right language from a wrong one.
- **Main score: whole agreement, highest over the guides.** The best guide is the one that gives it. In the marks below, 'words on which the halves agree' becomes 'words on which all four best searches agree'.
- **Reading level: 0.65.** On the exam, of the texts whose best guide reaches 0.65, at least 80% must have a guide of the right language and 40% or more right. If so, 0.65 marks a correct reading; between the cut and 0.65 only 'something fits'.
- Halves, unseen half and whole fit are reported beside it.
- Controls for the exam (fresh random seeds): 3 shuffled and 7 join-and-place for each transliteration, plus 9 and 15 copy-and-change pieces: 29 for the star list, 35 for bathing. Page mixes: 5 for each transliteration.

## Pass marks
**The cut** at each size is the highest value any control reaches, over all controls and all guides.
**The score is usable at a size** if, among exam books with a guide in their language and steady spelling,
1. at least half come out above the cut, and
2. for at least 80% of those, the best guide is one in the right language, and
3. of the words on which the halves agree there, at least 60% are right.

If it is not usable, the Voynich stretch may still be run, but only to describe it: no claim and no word readings.
**The Voynich stretch passes** only if the score is usable at its size, ZL and IT both come out above the cut, and with a guide of the same language.

## What each outcome means
- **Passes:** a real lead. The agreed words are then listed as candidates and tested again on fresh pages.
- **Fails, score usable, hard cases also mostly above the cut:** strong evidence against a word-for-word book in the tested languages.
- **Fails, score usable, but hard cases fall below the cut:** speaks only against steady spelling. A loosely spelled or abbreviated book would be missed.
- **Score not usable at this size:** the test cannot answer. The size ladder then tells how many words would be needed.
- **Real books in a wrong language pass too:** a pass would show 'ordered like a language', not a reading.

## Does cutting into even stretches help?
Each stretch against 10 equal-sized random mixes of pages from the whole book: the same three scores, and how well a text's own halves predict each other. **It helps** if the stretch is above at least 9 of its 10 mixes. The same comparison on known books: one book against a mix of pages from five books in the same language.

## Gate, 2026-12-24 20:35, before any Voynich row
Star list / bathing. Mark 1: 22 of 23 / 21 of 23 books above the cut (passed). Mark 2: right language on top 20 of 22 / 18 of 21 (passed). Mark 3: agreed words right 572 of 1,007 (57%) / 464 of 783 (59%), needed 60% (**missed**). So by the rule above the score is **not usable**: the Voynich rows describe, they prove nothing, and no word readings are given whatever comes out. Agreed words that the guide's list does not hold at all count as wrong in mark 3; that is not used to rescue it.
