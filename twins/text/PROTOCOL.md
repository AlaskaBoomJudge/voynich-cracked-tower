# Twins by counting: plan (2026-12-25, written before any Voynich pair was scored)
Question (owner's idea): are ch/sh, t/k, p/f, cth/ckh, cph/cfh, m/g, l/r one letter in two shapes? And is p on the top line of a paragraph a dressed-up t or k?

**Already known, so not blind:** loop of t/p drops after l; ch/sh and k/t choice follows neighbor signs (.01 to .03 bits per use); p and f sit on paragraph tops. What is new is the word frame.

## Measure
- **Frame:** the word with the sign in question blanked (chedy, shedy -> _edy). Other uses of the pair in the word are merged.
- **Base guess:** a ridge logistic guess of which shape stands there, from: sign before, sign after (across the space at word edges), place from word start and end, place in line, paragraph top, last line, top x first word, scribe, style, picture kind, and the share on the rest of the same page. Fitted on 7/8 of the sheets, scored on the other 1/8.
- **Frame guess:** base plus one number per frame, shrunk toward zero; strength of shrinking chosen on the training sheets.
- **Score S** = percent of the bits still open after the base guess that the frame takes away, on unseen sheets, over uses whose frame was seen at least twice in training. One letter: near 0. Two letters: high.
- **Second measure R** (word level) = frames found with both shapes, divided by the number expected if shapes were drawn from the base guess alone. One letter: near 1. Two letters: well below 1.
- **Strict S:** the same, but the base also knows the pair (sign before, sign after).

## Practice (tinyai/latin.json; checks: Bacon in Latin, Chirino in Castilian, and three manuscripts copied letter by letter where the scribe REALLY used two shapes of one letter)
- For each Voynich pair: planted twins and real letter pairs cut to that pair's numbers of uses.
- Planted: a free; b by page, by scribe; c word end (round s), line start, paragraph top; d by neighbors, by neighbor pair; e habits, mild (half of the 40 commonest words lean, spread 1.5 in log odds) and strong (all 40 lean, spread 3); f everything at once with mild habits.
- **Cut-offs, computed from Latin herbal only and saved in cuts.json before the Voynich is scored:** T = 95% point of planted twins a to d and f; H = 95% point of strong habits; L = 5% point of real letter pairs.
- If T >= L for a pair's numbers: no verdict ("cannot tell").
- The check texts say how often the calls are right. The practice passes if at least 85% of twins and 85% of letter pairs with a verdict are right.

## Verdict for a Voynich pair
- **Like one letter:** S <= T and S < L.
- **Like one letter with word habits, or a small difference:** T < S < L.
- **Like two letters:** S >= L and S > H. Between: cannot tell.
- If fewer than .15 bits per use are open after the base guess: cannot tell.
- **Voynich as its own yardstick:** the same score for all other Voynich pairs with 800+ uses each. If fewer than 75% of them score above L, then Voynich words carry less information than Latin words, and "like one letter" is lowered to "cannot tell between one letter and two letters used alike".
- A call must hold in ZL and IT2a, and not be reversed in scribe 1, 2 or 3 alone.
- Luck check: 40 redraws of the two shapes from the base guess, for each pair.

## Costume (p as t or k at paragraph tops)
Blank the sign and ask how well frames tell p on top lines from t on other lines, and from k, and from every other sign; no line or paragraph facts in the base. Yardsticks: t on top against t elsewhere, k the same, and Latin with a planted costume. Paragraph-first words apart from other top-line words. Costume verdict only if p scores no higher against t (or k) than 95% of planted costumes, and lower than against at least 90% of other signs.

## Amendment (2026-12-25, after the practice, before any Voynich score was looked at)
- **The practice failed its own bar on one side.** Twins were called right in 89 to 98% of cases in both check texts. Real letter pairs were called "two" only 52 to 69% of the time in Bacon and about as rarely in Chirino, because the cut L from one herbal is too high (82; Bacon's lowest pairs score near 70, Chirino's near 58). Most of the misses fell in the wide empty band between.
- **New L:** for each pair's numbers, the lowest of the three books' 5% points. T and H likewise become the highest of the three. Saved in cuts2.json. The independent check is now the three real manuscripts (none used for the cuts).
- The band between H and L is named "in between": real letters and planted twins are both absent there. Below H but above T stays "one letter with word habits or a small difference".
- Everything else as before.

## Added after seeing the first Voynich scores (so: exploring, not a planned test)
- Every other Voynich pair also scores low, so by the plan "like one letter" becomes "cannot tell".
- Added: **leftover** = bits still open after base and frame, as a percent of a fair draw at that share (100 = pure coin toss, 0 = fully fixed). Added: the same background for the Naibbe cipher (carries Latin) and one self-copying fake (carries nothing).
