# Altered or chosen? Rules, written before any Voynich score (2026-12-24)

**Already done elsewhere:** q depends on the ending before it with the rest of the word held fixed (layers, joinfree, others). drawings/ showed words were changed or newly picked beside drawings, not only shifted. Nobody checked the balance of word bodies at ordinary joins.

**Cases.** Neighbouring words inside a line of paragraph text (P loci). No pair across a drawing, a line end, or an unreadable word. Left word ends in y, or in l/n/r (other endings left out). Uncertain spaces count as spaces.
**Reading 1 (main): q alone.** Right words whose body (word without first q) starts with o. Only these take q, so words such as chedy cannot blur the result.
**Reading 2 (second): q, then o or y.** Strip q, then one o or y if something is left. All bodies; compared only with bodies having the same first sign.

**Idea of the score.** Let E = left word ends in y (1) or l/n/r (0).
- ALTERED: the body is planned first, q added to suit. E and body are unrelated. Bodies fond of q are no commoner after y.
- CHOSEN by first sign: E and body are related only through q. Bodies fond of q must be commoner after y, by exactly (their fondness of q) x (effect of q).

**MAIN SCORE L** = (rise of E with the body's fondness of q, per unit of actual q) / (effect of q on E inside one and the same body), minus the same first number for the word on the FAR side (ending of the word after), which shares page and similar neighbours but has no join with this opening. Altered = 0, chosen = 1.
- Fondness of q is measured on other physical sheets only, as the plain average of the q rate after y and after l/n/r (so that a body often found after y does not look fond of q for that reason).
- Held fixed: page, place from line start and line end, paragraph top line, last sign of body, length of body.
- Uncertainty: resampling whole physical sheets (quire+bifolio), 1,000 times, 90% range.

**Practice, at the Voynich's size and layout, scribe 1 and scribes 23.** Fakes drawn from words of the same page and same place class, with join, start/end/top-line habits and similar neighbours (none / as Voynich / twice that). (The habit of neighbouring LINES to avoid the same first sign is not built in; line-first words are never the right-hand word here.) Kinds: altering, choosing, half-and-half mix. For reading 2 also altering of all openings. Real books with a planted q-rule (altering) in their true order: does grammar fool the score? And the same books with word order picked to suit (choosing).
**Pass marks (each scribe group, per similarity dressing):** middle L of altering within 0.20 of 0, of choosing within 0.20 of 1; cutting at 0.5, at most 5% of altering and choosing fakes on the wrong side; mix in between. Real books: at most 10% on the wrong side. If scribe 1 fails alone, scribe 1 alone is blind. Reading 2 is judged by the same marks separately.

**What each Voynich outcome would mean**
- 90% range contains 0, not 0.5 or more: altered. 
- contains 1, not 0.5 or less: chosen. (Also fits: the q word is planned and the ENDING BEFORE is altered to suit it. The score cannot separate these.)
- wholly between, or both 0 and 1 outside: mixed. Range containing 0.5 and an end: only a lean.
- below 0 or above 1 clearly, or ZL and IT disagreeing: neither picture fits; say so.
- If reading 2 says the opposite of reading 1: answer depends on the list of openings; reported as unsettled.
**Second checks (no veto on their own):** (a) does the body tell E beyond q (choice by first sign too simple)? (b) does the body tell E at all (altering too simple)? (c) near and far parts separately; (d) also holding the left word's first sign and length; (e) uncertain spaces dropped; (f) plain counts of low-q bodies after y and after l/n/r.
Order: practice, then Voynich once.

## Amendment 1 (the only one; after practice, before any Voynich score)
- Reading 1 stays exactly as it was. First practice: scribes 23 fine; scribe 1 fails (38% of altering and 25% of choosing fakes on the wrong side): blind, will not be scored for a verdict.
- Reading 2 failed (altering -0.8, choosing +0.5 instead of 0 and 1). Suspected cause: the value of an opening is learned on the other sheets, so a sheet rich in y gets too low values for the whole first-sign group. Fix: the value of an opening is now measured relative to its first-sign group's average on those same other sheets. If it still fails it is dropped.
- Added: scribes 2 and 3 singly get their own practice. Real-book test as planned: rule planted after words ending in vowels against consonants.
