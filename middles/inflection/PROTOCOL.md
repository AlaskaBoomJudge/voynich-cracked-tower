# Protocol: do the outer parts of Voynich words behave like inflections?

Written 2026-12-24 after practice on books and fakes, before any Voynich score from these tests. (Known beforehand: the first look in middles/result.txt. The Voynich was used in practice only for page shapes and to train fakes.)

**Text.** ZL reading, paragraph text, no top lines, first and last word of each line left out. Scribe 1 (A), scribe 2 (B), scribe 3 (B), and all three together (cut and shuffled scribe by scribe). Books are poured into the same page and line shapes.

**Two cutting rules, same for every language.** Blunt: first sign, middle, last two signs. Learned: the text itself says which starts and endings (0 to 3 signs) are reused over many different words; no language told. A result counts only if both cuts agree, except where stated.

**A. Agreement.** Endings are swapped only among words with the same beginning and middle; swaps respect how much a page and a line place like an ending. Then: which endings go together at distance 1, 2, 3 more than in the swapped texts? Split into *same* ending, look-alike, and *unlike* (no sign shared).
- *Language-like* = unlike pairs at distance 1, blunt cut: z 4 or more for one scribe (highest of 63 fakes 3.6), 8 or more for all three together (highest fake 7.3).
- *Copying-like* = same ending z 3.5 or more at distance 1, 2 and 3 with the unlike pairs below the mark.
- Copying fakes meet the copying mark in only 24 of 40 runs at one-scribe size and 6 of 6 at full size; no book meets it.
- *Neither* = no tie between endings beyond the join.
- Far control (three lines down) must stay under 3.5, or the page was not held.

**B. Stem families.** Over different words only: which endings share stems, holding endings per stem, stems per ending, and the last two signs of the stem.
- *Families as in Latin* = score 0.9 or more and z 8 or more in both cuts (one scribe); 1.5 or more in both cuts (all). Latin printed books pass at both sizes, but the one Latin manuscript copied as written, with its abbreviations and with words broken at line ends (Vienna 4135), fails (blunt 0.53 and 0.74, learned 0.58 and 1.04). Best fake 0.71 blunt, 0.74 learned (0.89 for all).
- *Weak families* = above every fake but under that mark. English, French and Hungarian can sit here or lower.

**C. Topic.** News about the page in the middle (edges held) and in the ending (rest held); "stem share" = middle / (middle + ending). News about the subject: do pages of one subject share parts, whole pages dealt afresh, inside scribes 2 and 3.
- Practice already corrects the idea: in real Latin the endings carry page and subject news too (same translator, law against letters: middles z 10 to 11, endings z 9). So "endings carry none" is not asked of the Voynich. Latin's stem share is 0.78 to 0.96 (learned), 0.41 to 0.91 (blunt). Copying fakes reach 0.80, so a Latin-like share proves nothing alone; one below the range counts against stems.

**D. Latin only?** At 6,000 to 7,000 words nothing separates Latin from the rest. At 20,000 words, learned cut, the family score does: 8 of 8 Latin books 3.0 to 5.0, 10 other books at most 2.4 (Castilian). Loose spelling pulls Latin down to 1.9 to 3.1. *Points to Latin* = 3.0 or more for all scribes together, and B passed. This mark was chosen after seeing those books, so a pass would need new books.

**Looks.** Eight main ones: A and B, for three scribes and all together. Marks sit above every fake; z 4 is about 1 in 4,000 after eight looks if luck is bell-shaped. All else is description. If something passes: repeat on the IT reading and with runs of i(n) and e joined as one sign.

**Outcomes.** A and B pass: inflection becomes a live idea. B only: word building with families, no sentence grammar shown. A only: word order of some kind. Neither, while books in the same shapes pass: outer parts are not inflections of the Latin, Italian, Castilian or German kind, unless disguised as below.

**What the tests miss.** A misses Latin with loose spelling (two forms of three letters, doubling, empty signs), verse, sometimes Pliny, Hungarian and Turkish. It keeps the herbal, but not Pliny, under heavy abbreviation or joined signs. B finds Latin under the made disguises at 7,000 words (abbreviation, joined signs, loose spelling, two at once; lowest blunt 0.93), but abbreviation with loose spelling can fall to 0.74 at 20,000, and the real abbreviated manuscript is missed. **So a miss on both does not exclude heavily abbreviated Latin.** Not covered: ciphers, more than one written word per word, changed word breaks.
