# Subject change or shifted recipe? Rules fixed 2026-12-24, before any Voynich picture kinds were compared here
What was seen before this was written: how many words and sheets each Voynich section has, the older quick look in pixels/subject.py, and tuning practice (`tune_*.jsonl`). The mixed stock of Voynich words was used to build fakes, without looking at which section a word came from.

**Words used.** ZL reading, paragraph text, no top lines of paragraphs, no first or last word of a line, no word with an unreadable sign. Unit of chance = whole sheet (whole quire for scribe 1 plants, so units have like size). Each unit cut to the same number of words by lot (500 scribe 1, 340 scribe 2).

**Measure** (`core.py`). Guess from one word which section it comes from, always scored on a sheet left out. Three guessers: spelling traits only (first sign, first two, last sign, last two, every sign, every pair of signs, length), whole words only, both. Gains in bits a word.
- ALL: gain of both. WORD: gain of whole words beyond the recipe. REC: gain of the recipe beyond whole words.
- CARRY: recipe learnt only from the less common words (about 65% of the text), used to foretell which of the COMMON words (about 35%) rise or fall. A shift that hits all words alike must carry over; subject words must not.
- Chance: deal the sheets anew to the two sections (up to 200 times).

**Labels** (`label.py`). WORD+ if p<.05, gain above 0 and at least 20% of ALL. CARRY+ if p<.05 and gain above 0.
WORD+ only: "WORDS". CARRY+ only: "RECIPE". Both: "both". Neither: "some difference" if any p<.0167, else "nothing".

**Main comparisons.** V1 scribe 1, style A: plants (9 quires) v jars (3 sheets). V2 scribe 2, style B: plants (5 sheets) v bathing (5 sheets).
**Controls.** C1 scribe 1 plants, quires A to D v later (same pictures, other place). C2 star list, first three sheets v last three (same pictures). C3 jars v only the later plants of scribe 1 (nearer in the book). C4 plants of scribe 1 (A) v plants of scribe 2 (B): spelling is known to differ, should show RECIPE. C5 bathing v star list, scribes 2 and 3.

**What each outcome means.**
- WORDS: section-own whole words, beyond a shifted recipe. Fits subject, but ALSO word-by-word spelling habits (tuning: Macer print v manuscript) and a copying machine that keeps to its own earlier pages. Not proof of meaning.
- RECIPE: a shift that moves all words alike. A subject change can hide behind it (tuning: a strong spelling change hides it about 3 times in 4). Not proof of nonsense.
- both / some difference / nothing: no choice made.
- If a same-picture control (C1, C2) shows the same label with as large a gain, the result is about place in the book, not picture.
- If fresh practice gets fewer than 70% of S as WORDS (or both), or more than 10% of G (made fakes) as WORDS, no claim.
**Fresh practice** with new random draws comes next, then the Voynich once. V1 and V2 are two tries: read p against .025.
