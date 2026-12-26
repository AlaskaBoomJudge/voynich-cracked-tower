# Which of two near-copies came first? Plan
Written 2026-12-25 before any number was computed.

**Pairs.** Two words on one page that differ by one sign (one swapped, added or lost). Shorter word at least 3 signs. No unreadable signs. First and last words of lines and top lines of paragraphs are left out. Distances: same line, next line, 2-5 lines. Also 6 or more lines, as a check on slow drift.

**Rarity.** How often each word occurs on OTHER sheets of the same style. Equal counts are dropped. Pages with no style label are left out.

**Measure.** Share of pairs in which the later word is the rarer one. Main number: all pairs from the same line to 5 lines away. Second number: only "strong" pairs, (count+0.5) differing at least fourfold.

**Chance.** 200 shuffles. Words change places only with words of the same page that stand in the same fifth of the line (inner words, non-top lines). This keeps habits along the line and each page's words. Excess = real share minus shuffled share. Error by resampling whole sheets, 2,000 times. z = excess / error.

**Kinds of change.** For each directed change (sign, place: front, inside, end), forward minus backward within 5 lines. At least 40 pairs. Allowance for many looks: the largest |z| in each shuffle.

**Practice.**
- Copiers: Timm's self-citation (3 seeds, his own lines, 25 lines a page, 4 pages a sheet, lines opening with p or f treated as top lines); the skribe (as published, 20 books); Markelov (fresh texts, 20 books, plus those on disk). One battle "book" is A1+A2 as style A and B1+B2 as style B.
- No copying: letter chain, big wheel, shuffled words (disk), Voynich words shuffled within pages (20), medieval books of 30,000 words or more in the Voynich layout.
- Planted dose, only to understand the test: shuffled Voynich in which 5, 10 or 20% of words are changed copies of a word up to 3 lines back. "Careless" = any change seen in the book, whatever word results. "Tasteful" = the resulting word chosen by how common it is.

**Can the test see?** A copier family shows the arrow if its mean excess is above zero with z > 2 across its books and at least 80% of its books have z > 2 alone (Timm: all 3). The test is sighted if at least 2 of 3 families show it and no-copy books pass z > 2 in at most 10% of cases. If fewer than 2: BLIND, and the real text is not judged.

**Real text, only if sighted.** Arrow: main z > 2.6, both styles above zero, near pairs above the 6+ lines pairs. No arrow: 95% range excludes half of the smallest passing copier's excess. Otherwise undecided.

**Breaking it.** Words of 2 signs allowed; each word pair type counted once per sheet; without the ten commonest words; by scribe; each sheet left out; both words seen elsewhere.

## Added after the main practice run (main test: blind, 0 of 3 families)
Written before computing what follows. Practice texts only. The real text stays closed whatever comes out.
- **Kinds test, practice.** Per kind: forward minus backward within 5 lines, z against 200 shuffles. A book "shows" it if its largest |z| beats 99% of the shuffles' largest. Sighted if at least 80% of books do in 2 of 3 copier families, and at most 10% of no-copy books.
- **Why blind?** In Markelov's program, note the true model word and the written word, and count how often the copy is the rarer one.
