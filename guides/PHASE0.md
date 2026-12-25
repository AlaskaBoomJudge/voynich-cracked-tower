# Phase 0: does the method work on disguised Latin? (rules fixed 2026-12-23 before any result)
Target: Pliny books 21 to 25, 38,000 words, every word replaced by a random number, section breaks kept. Guides: (a) easiest: Pliny 26 to 30, same author; (b) the real test: Celsus 2 to 6 with Isidore 4 and 17.
Words used 20+ times. Hand labels for scoring only (labels.py, written before the run): F small grammar words, B body, D complaint, P plant and plant part, I ingredient, liquid or measure, V verb.
**Methods.** M1: behaviour (frequency, spread over sections, clumping, place in section, variety of neighbours before and after) and a vote of the 7 nearest guide words. M2: M1 as a start, then the two word maps (PPMI and SVD) are turned onto each other step by step. M3, cheating, to show the ceiling: M2 started from 30 true pairs.
**Score.** Average share right over the six classes (guessing 0.17) and against 200 shuffles of the guide's labels. Also: how often the true word is among the 10 nearest.
**Pass:** M1 or M2 with guide (b) scores at least 0.45 and beats all 200 shuffles. **Fail:** otherwise. Then stop, as the brief says.
**Extra, no guide:** do word groups alone match the labels? Groups by k-means on the word map, compared with a copy shuffled inside sections.
