# Protocol: are the words numbers looked up in a key? (2026-12-24)
Written before any scoring. The user's idea: words = numbers in a Roman-like notation, numbers = places in a list or a book.

**Text.** ZL reading, paragraph text (loader of pixels/dig.py; ch, sh and the bench gallows as one sign). Scribes 2+3 is the main text, scribe 1 the second. The IT reading is a check on any positive result.

## Part 1. Shape
A slot system: K slots in fixed order, each with its own set of digit forms (0 to 4 signs, empty allowed). Fitted to DISTINCT words by EM with a cost per form; K 2 to 8, several starts, best training score wins. Fit on a random half of the distinct words, score on the other half. 2,400 distinct words per text (or all there are).
Scores: (a) coverage of unseen distinct words; (b) capacity = number of possible numbers; (c) fill = distinct words covered / capacity; (d) evenness = perplexity of the digits over the number of digits, averaged; (e) dependence between slots, in bits, shuffled value taken off; (f) bits per unseen word against a two-sign letter chain (positive = slots better).
Texts: Voynich 1 and 2+3; Roman 1-999 and 1-5000, subtractive, additive, medieval (iiij); Latin, Castilian, German; letter chains made from Voynich and from Latin.
**Practice.** Random slot systems of my own, clean and with 10% damaged words. Must reach 90% coverage of clean unseen words with capacity within a factor 3, in 8 of 10, else (b) and (c) are not used.
**Reads as a compact number system** if coverage is 90% or more AND fill at least 0.2 (a list has every number). Coverage high with tiny fill = slot grammar, not a full number list. Coverage under 80% = no simple slot system.

## Part 2. Codes
Latin: message Egerton herbal, key book Platearius. Castilian: message Chirino, key book Sevillana medicina. Message words missing from the key are replaced by the key word sharing the longest beginning. Codes: a list by first appearance; b alphabetical list with gaps; c1 book position, random occurrence; c2 nearest to the last used; c3 nearest to a pointer moving through the key page by page; c4 always the first occurrence; d1 page, line, word as three words; d2 page and word as two words; e1, e2 letters by first letter of a word, random and nearest; f1, f2 list with several numbers per common word, scattered or side by side. Notation: Roman (iiij style) and a compact Voynich notation from Part 1. Same number of words, poured into the Voynich's lines and pages.
Facts measured: order of signs in words; signs in use; distinct words with a twin one sign away; word length; distinct words, share of 100 commonest words, share of the commonest; word order in bits (shuffle within page taken off); end-start tie inside and over lines; line-start and line-end habit; look-alike neighbours and doubled words against shuffled pages; page-to-page spelling difference and its fading with distance.
**Mark.** A fact is met if the value lies in the range of scribe 1 and scribes 2+3, widened by a factor 1.5 both ways. Missed facts are then sorted by reasoning: needs an extra rule, or contradicts.

## The special test: a slow slot
Fit slots to each text blind (same program for codes and Voynich). For each slot: persistence = (same digit in neighbouring words - chance) / (1 - chance), at 1, 5, 20, 100 words apart, chance from the whole text; and the share of the digit's information fixed by the page. Also blind to slots: the same for "contains sign x", first sign, last sign, length.
Prediction of nearest or page-by-page codes: one slot high, others near 0. Then lower the share p of nearest choices (rest random) and find the p at which the code drops to the Voynich's level.
**Reads as a slow slot** if the Voynich's strongest slot is at least 0.2 at 1 apart and at least 3 times its median slot.
Second form, for a list by first appearance: among NEW words in order of appearance, does one slot move in blocks? Same measure, compared with new words shuffled within blocks of three pages.

## Part 3
Which test, if any, must a code pass and a generator fail. A trial with a candidate key: right key against the same key shifted by random amounts, with a share of numbers misread, to see what a real test would need.

Looks at the Voynich are counted. No readings are produced.

## Amendments (after the first run on the codes and the first look at the Voynich)
1. The word-order figure came out negative for the Voynich. Cause: my shuffled pages mixed line-first and line-last words with the rest. From now on words are shuffled within the page AND within their class (line-first, line-last, other). Same change for every text and for tie, look-alikes and doubled words.
2. Added after the look: a hand-made slot list for the Voynich (q, first o, gallows, bench, number of e, d, number of i, last sign), because the blind slots are untidy there; look-alike neighbours in the power runs; and a code f3 (at most 3 numbers per word), chosen to come near the Voynich's word counts. f3 is therefore tuned and marked so.
3. Slots 8 to 10 and dearer forms, to see whether a tidier system appears.
