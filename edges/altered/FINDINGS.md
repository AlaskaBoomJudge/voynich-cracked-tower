# Altered or chosen? (2026-12-24)
**The Voynich was NOT scored. The test failed one of its own practice marks, so by the rules it counts as blind.** There is no evidence here for "altered" or for "chosen". Rules: [PROTOCOL.md](PROTOCOL.md).

## The idea
After a word ending in y, words with q are common; after l, n, r they are rare. If q is ADDED to a planned word, the rest of the word (the body) should not care what stands before it. If a READY-MADE word is picked to fit, bodies fond of q should pile up after y. The score is 0 for altering and 1 for choosing.

## Practice, scored with q alone taken off
| Made-up or real text | Altering (should be 0) | Choosing (should be 1) | Wrong side of 0.5 | Mark |
|---|---:|---:|---:|---|
| Voynich-like fakes, scribes 2+3 together | -0.01 to 0.06 | 0.95 to 1.02 | 0% / 0% | pass |
| same, scribe 2 alone | 0.09 to 0.11 | 1.05 to 1.13 | up to 4% / 0% | pass |
| same, scribe 3 alone | -0.03 to -0.02 | 0.85 to 0.93 | up to 8% / 4% | narrow fail (5% allowed) |
| same, scribe 1 | -0.08 to 0.29 | 0.92 to 1.06 | 33 to 38% / 25 to 30% | fail, too few cases |
| 21 real books in true word order, q-rule planted | 0.18 (from -0.91 to 1.27) | - | **24%** (5 of 21; 10% allowed) | **fail** |
| 21 real books, words re-ordered to suit | - | 1.00 | 0% | pass, but re-ordering also removes the grammar |

Half-and-half fakes land in the middle (0.48 to 0.53 for scribes 2+3). Ranges in the fake rows are the middle values at three strengths of "neighbours look alike"; 25 fakes per kind and strength (40 for scribe 1).

**Taking off q, then o or y: fail, twice.** First version: altering near -0.8, choosing near +0.5. After the one allowed repair, scribes 2+3: altering of all openings 0.06 to 0.30, with up to 28% on the wrong side; scribe 3 alone up to about 45%. Dropped.

## Why the real books fooled it
Grammar. In real language the word before and the word after are linked anyway, so the body does care what stands before it even when q is only added. The error goes both ways. Shuffling the words of the same books inside each page cures it: 0 of 21 wrong, middle 0.03 ([books_shuffled.txt](books_shuffled.txt)). Subtracting the word on the far side was meant to remove such links. It did not: grammar has a direction. The printed error ranges do not cover this either; they left out the true answer 0 in 9 of 21 altered books.

So the score separates the two habits well IF the hidden word order is about as loose as shuffled words, and not if there may be ordinary language underneath. "Altered" matters most exactly when there is a text underneath, so this gap cannot be waved away.

## What this does not show
- Nothing about which way the Voynich goes. No Voynich value of the score was computed, in ZL or IT.
- Not that the question is unanswerable. This version is not good enough.
- Even a clean "chosen" would not separate picking a q word from altering the ENDING of the word before it.

## Choices, said openly
- The fakes borrow words, place habits, join strength and each body's fondness of q from the ZL Voynich. That shows how strong the q habit is, but not the score.
- The one repair touched only the second reading, and was written after the first practice and before the book test. The book test therefore had no repair left. Another repair now would be tuning until it passes.
- The shuffled-book check was thought of after the failure. It explains; it does not rescue.
- An early six-round practice for scribes 2+3 looked perfect. The books were the harder exam.
- "Neighbouring lines avoid the same first sign" was not built into the fakes. No Welsh or Sanskrit text was at hand; the q-rule was planted instead.
- By mistake four instead of two processes ran for some minutes.

## If someone goes on
The Voynich is still unseen by this score, so a new test would be clean. It needs new rules, new books as the final exam, and a fair way to handle grammar. Two ideas: (1) measure how far real books stray (about -0.9 to +1.3 here) and allow that as error, though that is probably too wide for a verdict; (2) first ask whether bodies that can NEVER take q care about the ending before them. If they hardly do, grammar is weak and the loose-order practice applies. That gate must itself be proven on books first.

## Files
[lib.py](lib.py) score; [fakes.py](fakes.py), [tune.py](tune.py) fakes; [practice.py](practice.py), [practice_rest.py](practice_rest.py), [books.py](books.py), [books_shuffled.py](books_shuffled.py); results: [practice_23.txt](practice_23.txt), [practice_2.txt](practice_2.txt), [practice_3.txt](practice_3.txt), [practice_1_before.txt](practice_1_before.txt), [practice_23_before.txt](practice_23_before.txt) (first version of the second reading), [books.txt](books.txt). practice_*_rest.txt repeat part of the same fakes.
