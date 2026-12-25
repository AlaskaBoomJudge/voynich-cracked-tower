# Can shortened Latin look like the Voynich on every fact at once? (rules, 2026-12-24, before any Voynich number here was computed)
Only word counts per scribe were looked at (10,584 / 10,841 / 11,000 words). Known beforehand from older work in this folder: Voynich signs are easier to guess than shorthand Latin's, and no squeeze tried in ideas/shorthand.txt made lookalike neighbours. So those two misses are expected, not discoveries.

## Texts
- Works that choose the best recipe: Egerton herbal, Platearius (medicine), Michael Scot (astrology), Italian book of colours. Works kept back to confirm it: Bacon's Secretum, Macer (verse), Castilian lapidary.
- Spelling first made medieval: ae, oe > e; j > i; v > u; accents dropped; only letters kept.
- Real shortened writing on disk: Vienna 4135 (Latin, 15th c., signs kept, about 29,800 words, own lines). Also six other manuscripts as written (Castilian, French, Dutch, German x3).
- Controls: the works unshortened; letter chains of 1, 2, 3 signs and part-by-part fakes learned from each Voynich scribe; copy-and-change fake (inflection lib) and three outputs of the outside self-copying program; the Naibbe cipher; for the best recipe also a letter chain learned from it and its own words in shuffled order.
- Every text is cut to two separate samples of 5,000 words, scored apart and averaged. Books without lines are poured into scribe 3's lines. Voynich: first and last 5,000 paragraph words of scribes 1 (style A), 2 and 3 (style B), in ZL and IT.
- "Neighbourhood" = 250 consecutive words in every text, so page size does not matter. Shuffles stay inside it and swap line-first words with line-first, line-last with line-last, the rest with the rest.

## The facts (21, in ten groups)
1 next-sign entropy (12,000 signs, space counts) | 2 signs locked to first/middle/last place (bits) | 3 word length mean | 4 its spread | 5 kinds of word in 5,000 | 6 share of kinds used once | 7 share of text in the ten commonest words | 8 neighbours one sign apart v shuffled (log2) | 9 neighbours identical v shuffled (log2) | 10 share of common start sign x common end sign pairs in use (signs covering 90%) | 11 tie of start and end sign over word kinds (bits, luck off) | 12 once-only words one sign from a word used 5+ times | 13 tie of last sign to next first sign (bits, luck off) | 14 repeated word pairs v shuffled (log2) | 15 the same with first and last signs held (within 1,000 words) | 16 repeated pairs two words apart v shuffled (log2) | 17 ending families (testB of middles/inflection, blunt cut) | 18 odd first signs at line starts (distance, luck off; paragraph top lines left out) | 19 odd last signs at line ends (same) | 20 drift of the 40 commonest words over neighbourhoods (bits) | 21 drift of start+end signs (bits).
Fact 15 is "cannot say" when under 30% of words have a different word to swap with. Not covered: jumps at page turns, room left at line ends, drawings.

## Marks
- Voynich range = lowest to highest of 3 scribes x 2 readings. Noise s = usual difference between two samples of one text (root mean square over unshortened books and real manuscripts, divided by 2: the spread of a two-sample mean).
- INSIDE: within the range widened by s each side. NEAR: within a further max(2s, one range width). Else OUTSIDE.
- A recipe's mark on a fact is the middle value over the four choosing works.
- A recipe "looks like the Voynich" only if no fact is outside and at least 19 of 21 are inside. Benchmark: each real Voynich scribe scored against the range of the other two.
- Reachable: inside for at least one recipe. "Any shortening explains it": inside for at least three quarters of shortening recipes and outside for the unshortened works.
- Best of many: the winner's count is compared with the best count when each fact's marks are dealt at random among the same recipes (2,000 deals), and confirmed on the kept-back works.

## Practice gate (before Voynich scores)
Plant in a plain book: line-start signs, line-end signs, copy-and-change, a join rule, shuffled order; each must move its own fact by more than 3s. Cutting endings must lower the family score. A fact that fails is shown but not counted.

## Shorteners (chance = how often a rule is used; choices per word at random unless said)
Known practice: M brevigraphs (-us/-bus/-que/-rum/-tur/-er/-ur/-is, con/com, per/par, pro, pre, m or n as a stroke, qu-forms) at 35, 70, 100%; S suspension (keep first 4, 3, 2 letters, stroke added); C contraction (first+last, first two+last, first two+last two, stroke added); W one sign per common word (top 10, 30, 100; et, est, quod... are known, 100 is a stretch); P letter shapes set by place in the word (long/round s, u/v, final m, i/j, two r's); O one mark for many uses (all marks fall on 3 signs).
My assumptions: V vowels dropped (known for some words, not as a system); Y one sign per syllable (20 or 60 commonest consonant+vowel; Tironian and later syllable systems exist, not shown for books of this kind); F free choice of 2 or 4 shapes for the commonest letters; O16 alphabet squeezed to 16 signs by merging rare ones.
Grid 1: the list in recipes.py, frozen with this file.
Grid 2, extra steps on the three best of grid 1 and nothing else: line-start sign added (40%); line-end flourish (25%); last word of the line cut hard to fit (known practice); copy-and-change words (15, 30%); join rule (a link sign before the word when the last sign is of one class); build-up spelling (each sign written with two strokes from a small set); order shuffled in the line; and combinations. Grid 2 imitates Voynich facts on purpose: a pass there shows what must be ADDED and is never evidence.
## Alphabets
Main: ch, sh, cth, ckh, cph, cfh one sign each. Second: plain EVA letters. Third: also runs of e, runs of i with the sign after them, qo, and ol/or/al/ar as one sign. Ranges are remeasured each time; books keep their letters. Vienna 4135: letter+mark as one sign, mark as its own sign, marks removed.
