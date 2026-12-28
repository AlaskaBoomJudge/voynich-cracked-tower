# Do the letters of a key word add up to a place in the line? Rules, written before running
2026-12-27, Opus 5.6. The owner's idea (Hebrew-style letter numbers, first line as key). To run after oneword/ is finished and attacked; same odd-word measure, same lines, same candidates. Written before any oneword result was seen.

**Key words.** (A) first word of the line, for its own line (word 2 is no candidate); (B) word j of the paragraph's first line, for line j+1; (C) the same with the page's first line; (D) whole first line summed, one shift for all lines below.
**Rule.** Each sign has a value. Sum, then wrapped around the number of words in the line, or around a fixed number 5 to 12, counted from the start or the end, gives a place.
**Tables tried.** 1. Fixed: a=1 b=2 in EVA order, order by how common the sign is, stroke counts, Hebrew steps (1-9, 10-90, 100-400) on both orders. 2. Learned: the best table found by computer search.
**Fairness.** The learned table is found on half of the sheets and scored only on the other half, then the halves are swapped. Score = how odd the pointed-at words are against the other candidates. Null: the whole search done again with key words exchanged between lines with the same number of words in the same section, at least 200 times.
**Known texts first.** Hidden words, planted with a made-up letter table, at the oddness levels of oneword/, in all four key forms. State how often the right table or an equal one is found. If the search misses planted tables more than 20% of the time, a null is "cannot tell".
**A second sign that needs no odd word.** If the same key sum points to real words, pointed-at words should differ as a group from the rest (letters, length, repeats). Learned on one half, scored on the other.
**Pass.** p <= .05 corrected for the four key forms, both halves in the same direction, IT2a the same.
**Never:** read, translate or print the picked words as a message. A reading comes only after a pass and an attack.

## Change 1, 2026-12-27, before any run (the owner's point: wrapping is awkward by hand)
- **Main version: no wrap.** The sum itself is the place and is never larger than the number of words in the line. Wrapping becomes a side check, reported apart and not counted as a pass.
- So values must be small: whole numbers 0 to 9, many signs 0 (only some signs count, as in Latin date riddles). Learned tables are held to sums of 1 to the line length in at least 95% of training lines. Place 1 is allowed only for key forms B, C and D.
- Side version: a sum past the end means "no word in this line".
- **New check that needs no odd word: does it fit at all?** With a real key, short lines must have small sums. On the unseen half, count lines whose sum runs past the end, against key words exchanged between lines of different length (same section, same place in the paragraph). Fewer overshoots than chance = pass. Trap: first words and line length can go together for plain reasons (narrow pages, paragraph ends, drawings), so exchange within pages as well, and leave out last lines of paragraphs.
- Also report how evenly the places are used. A table that always gives 2 or 3 is trivial.
- Tests now: four key forms x two checks (odd word, fit). Correct for eight.

## Change 2, 2026-12-27, before any run (the owner's two simpler versions)
- **S1, only some signs count.** At most five signs have a value, all others 0. Values 1 to 10. Also three fixed tables by look: i=1; i=1, l=5, o=10; i=1, d=5, y=10. A run of i counts each stroke. No numeral signs: no word picked.
- **S2, first sign only.** The first sign of the key word gives the place. Each sign one value, 1 to 12, learned on one half.
- Simplest first: S2, then S1, then full sums. Simple tables have few choices, so a null there is stronger. Report the three beside each other.
- Correction: three table kinds x four key forms x two checks = 24, by shuffles that keep the best of all 24.
- Reading guide for S2: line starts have their own favorite signs. That is a key only if the sign goes with a place or a line length beyond page and place in the paragraph.

## Change 3, 2026-12-27, before any run (the owner: the writer may have varied the key to hide it)
- **V1, several letters for one number.** Already allowed: the learned tables may give two signs the same value.
- **V2, a new table per page, side or sheet.** A table for one page cannot be learned (about 20 lines). So a check without any table: take two lines of one page (side, sheet) that start with the same sign, or the same word. Is the odd word at the same place more often than for two lines of that page with different first signs? From the start and from the end. Shuffle the first signs among the page's lines, keeping top lines and neighbors apart (lines avoid the first sign of the line above).
- **V3, varied on purpose.** Lines repeat the first sign of the line above only about half as often as chance (225 against 433). A writer hiding a key would do this, but so would anyone avoiding a dull margin. It is no evidence for a key by itself. Only V2 can tell: if the key is real, letter and place still go together.
- **Out of reach:** a table that changes line by line with no rule. That is said in the result, not tested.
- Counted as one more family of 3 units x 2 directions, corrected together with the 24.
