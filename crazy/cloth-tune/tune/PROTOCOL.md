# Concept 7, tune: rules fixed before scoring the Voynich (2026-12-24)
**Earlier work here.** None on tunes. (`guides/MATCH_FINDINGS.md` "isomorphism" is about word networks; one outside list, Frank-Masciopinto h01/h02, tried fixed tone maps and reported them against chance.) 

**Picture.** Signs are notes, we do not know which is high or low. A tune that comes back higher or lower keeps its *pattern of repeats* while *every* note changes: abcab returns as cdecd. No order of pitches is needed.

**Main score (one number, test A).** On each page join the signs into one stream (ch, sh, benched gallows one sign; word gaps ignored). Count pairs of non-overlapping stretches of 7, 9 or 12 signs with the same repeat pattern, holding at least 3 repeated notes, in which every sign differs. Two readings: all signs, and runs of e and i as one sign. Score = the largest of the six excesses, in units of chance spread.

**Two chances, both must be beaten.** Words trade places on the page (*page*), or only inside blocks of 5 lines (*near*), always with the same first sign, last sign and place in the line. All words, all joins, line edges and page vocabulary stay. Only phrases longer than a word can score: a tune whose repeats lie wholly inside words is not visible here.

**Second score (test B, reported apart, not a second chance to pass).** Learn heights for the signs on half the sheets (so that up/same/down contours of 9 signs return most, against traded words), then ask on the other half if contours return with at least half of the signs different, more than under traded words and more than with random heights.

**Pass:** test A p at most 0.002 in ZL and IT for the same scribe, two thirds of sheets positive. **Dies** if p > 0.05 for scribes 1, 2, 3, 2+3. Between: something odd, not a tune.

**Practice.** Must be found: real tunes and made tunes written in letters, with phrases returning higher or lower, at Voynich size, also mixed into a Voynich-like fake at smaller shares. Must not: habit-keeping fakes, join-only fakes, self-copying fakes, Naibbe, real prose and verse. Tunes that repeat only at the same height are tried too and are expected to be missed.

**Written before any Voynich scoring.** To save time each Voynich run uses 200 chance copies; only a run with p at most 0.02 is repeated with 1,000 (new random numbers). No change to the score, the pass mark or what kills it.

**Test B failed practice** (it found the learned order of heights in tunes, but also raised an alarm on a join-only fake, 5.5 spreads, and weakly on German prose, 3.0; it was weak on a hidden 40% tune). It is called blind and is not run on the Voynich.

**Follow-up written after seeing the main score (so it can only weaken a claim, not make one).** Scribe 3 reached the mark (ZL 0.001, IT 0.002, all sheets) and scribe 2 about 0.01. Listing the pairs shows they are doubled words read from two starting points (`qokedy qokedy`: edyqokedy against yqokedyqo). Neither chance keeps doubled words, a known habit, so the protocol had a hole. Checks: (1) habit-keeping fakes with some words simply doubled must also set off the main score if this is the cause; (2) the score again, counting a stretch only if no group of two neighbouring signs comes twice in it, and a pair only if at least two signs are new. (2) must still find hidden tunes and stay quiet on the doubled-word fakes. If the Voynich excess goes away in (2), at p > 0.05, it was doubled words. The pooled 2+3 rerun with 1,000 was stopped to make room for this.
