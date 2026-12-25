# Protocol: are the words numbers written with letter numerals? (2026-12-24)
Written before the Voynich was scored here. Seen beforehand: sign counts, word counts and commonest words per scribe, and the finished shape table of ../../numerals/shape.txt (blind slots, 7 slots, 79% of unseen words, forms far too many). So the outcome of part 1 is partly foreseen.

**Text.** ZL paragraph text through pixels/dig.py, ch, sh and bench gallows as one sign, words with "?" dropped, scribes 1, 2, 3 separately. Every other text is cut to the same number of words and poured into the same lines and pages.

## Part 1. Shape
Distinct words split at random in two halves; search on one, score on the other, 2 splits. The search maximises the mean of the token share and distinct-word share. Two searches:
- **A, letters** (Hebrew/Greek proper): each unit belongs to ONE slot, at most once per word, fixed order. Units are signs plus groups the search may glue together (30 commonest pairs offered, kept if they help). A1 Greek: 3 slots of 9. A2 Hebrew: a repeatable 400 sign, 3 hundreds, 9 tens, 9 units. A3: A2 plus a thousands sign in front (9, may reuse other signs). A4 free: 2 to 8 slots, no limit per slot, 40 units.
- **B, digit forms** (generous): 3, 4 or 5 slots, each empty or one of 9 forms of 1 to 4 signs, forms may share signs. This includes Hebrew, Greek and Roman decimals.
Scores: share of unseen distinct words, of tokens, and of tokens with 4+ signs. Also the blind slot scores of ../../numerals/slots.py (coverage, capacity, fill, evenness, dependence).
Texts: Hebrew 1-999 and 1-9999, Greek 1-999 and 1-9999, Roman 1-999, Hebrew, Latin, German, letter chain of each scribe, self-citation seed 1, Naibbe, and Voynich words with their signs shuffled inside each word.
**Practice mark.** Hebrew 1-999 at least 95% under A2 or B3; 1-9999 at least 90% under A3 or B4; Greek 1-999 95% under A1; Latin and Hebrew text under 60% in all of A1-A3 and B3-B4.
**Reads as numbers** if a scribe reaches 90% of unseen tokens in A1-A3 or B3-B4. 70 to 90% = close, needs an added rule. Below 70% = not a decimal letter numeral as described. A lead over the letter chain under 5 points is not counted as evidence.

## Part 2. Gematria
Sources: Hebrew gospels (standard values, final letters as ordinary ones), Latin herbal Egerton 747 with a=1..z=23 (plain) and 1-9, 10-90, 100-500 (tens). Every word is replaced by its sum, written as Hebrew number, Roman number, and in the Voynich slot notation (B4 fitted to the same scribe; taken from the Voynich: signs, forms and their order of commonness; 0 to 9 given to forms by commonness). Extra rows: plain sources, random natural numbers (log-uniform 1-9999), letter chain, self-citation.
Facts, each a number, on the layout of each scribe:
1 order: share of sign pairs inside words standing in their usual order. 2 signs needed for 99% of the text. 3 distinct words having a one-sign neighbour. 4 mean word length, 5 its spread. 6 distinct words, 7 share of the 100 commonest, 8 Zipf slope ranks 1-300. 9 word-order bits beyond the page (300 commonest words, shuffle within page off). 10 tie last sign > next first sign inside lines, 11 same over line ends. 12 line-start habit (bits, first sign), 13 line-end habit (last sign). 14 neighbour likeness against shuffled page. 15 doubled words, share, 16 doubled words against shuffled page. 17 page-to-page sign difference against shuffled pages, 18 its growth with page distance (rank correlation). 19 A/B: sign difference of the first and second half of the source, against scribe 1 v 3 (separate line).
**Mark.** Met if inside the range of the three scribes widened 1.5 times both ways (for 11: 0.02 bits or less). Missed facts sorted by reasoning into "added rule" or "contradicts". Practice: a page-shuffled Voynich must lose 9-14 and 16 and keep the rest; the unchanged Voynich half-samples must meet nearly all.
Reading back: words per number, share of running words recovered if the commonest word for each number is always chosen, bits left open.

## Part 3. Numbers or strict spelling?
Blind slots (../../numerals/slots.py, same settings) on each text; on parsed distinct words:
a dependence between slots per bit; b evenness; c empty as a tenth digit: share of empty / mean share of the other digits; d share of digit pairs (neighbouring slots) expected 5+ times but seen less than a fifth as often; e fill; f gain over a letter chain, bits.
Training lists: numbers in Hebrew, Greek, Roman and an invented notation, from (i) 1-N, (ii) log-uniform natural numbers, (iii) gematria sums, (iv) places in a book; not numbers: Latin, Hebrew, German, Korean syllables (real strict spelling with slots), letter chains, self-citation, Naibbe. For each measure a cut is chosen on one half of the texts and tested on the other half, whole sources held out. A measure is used on the Voynich only if it sorts at least 80% of held-out texts right. Verdict by the majority of usable measures.

Looks at the Voynich are counted. No readings.

## Amendments after the practice of part 2, before any number text was scored
- Fact 11: mark raised from 0.02 to 0.03 bits, because scribe 3 himself scores 0.025 (noise).
- Facts 14 and 16 FAILED practice: a page-shuffled Voynich still passes both. They are printed but not counted. 16 facts count. Facts 9, 10, 12, 13 were lost by the shuffled Voynich, as they should be.
- Part 1: a bug (one-sign words never counted during the search) was found on Hebrew and Greek numbers and mended before any text beyond those two was used; controls rerun.
- Part 3, settled before running it: slots fitted on half of up to 2,400 distinct words (2 to 7 slots, 3 starts). Added measure g: evenness of the digits over RUNNING words (natural numbers have digits that fall slowly, like Benford's 30% to 5%, which gives about 0.8). Halves are used both ways round. Korean is reported separately, since it is the only real strict spelling here.
