# The strangest single lines: method and marks
Written 2026-12-25 before any line was scored. I had seen the raw text of f58r, f49v, f66r and the first lines of f76r while checking the file format, and I knew the famous repeats ("qokedy qokedy", f58r full of "al", f105v full of "aiin").

**Text.** Running paragraph text of ZL3b, lines of 5 words or more. IT2a is the second reading, each line matched to the same page's best fitting line. Kept out and looked at apart: ring and circle text, labels, f57v, f66r, the single-sign columns of f49v (and f76r), f116v. Words with an unreadable sign are not scored.

**The yardstick, E.** For every kind of strangeness: how many lines THIS strange would a lucky book of the same size contain? E = 1 means one per book by luck. The lucky book is made by shuffling the real words among places of the same role (first, inside, last word; paragraph top line or other line) within the same scribe, style and picture kind and within runs of about three neighboring pages. All words, page habits and edge habits stay; only the company of words on a line is lost. 100 lucky books (20 for the copy search). Beyond the reach of the count, the tail is extended by a straight exponential fit to the top 1 in 200. Ranked within groups, so a badly fitting group cannot fill the list.

**Seven kinds.**
- a SPELLING: words hard to guess, sign by sign, for a model learned from other sheets, mostly the same group. Allowed for word length.
- b ONE-OFFS: more words found in no other line of the book than the group's rate gives.
- c REPEATS: same words (1 point) or one sign apart, 3 signs or more (half a point), anywhere in the line, double when side by side; against the usual for that many words.
- d EDGES: unusual first sign and last sign for a line of its type, tall p/f signs in number, words ending in m inside the line.
- e CROWDING: one sign, or one word beginning or ending, in far more words of the line than the neighboring pages lead one to expect.
- f WRONG HOME: another group's spelling model fits better than its own, in bits.
- g NEAR-COPY: longest matched run of words with any other line (same word full points, one sign apart half, rarer words more, a mismatch costs 6 bits).

**Firm.** E at or below 0.1 in BOTH readings. Main rank: the worse of the two readings' E, best kind first.
**A kind beats chance** if the number of lines with E at or below 1 in both readings is higher than in every one of 20 lucky books scored the same way, in each reading.
**Seven tries:** with seven kinds a lucky book gives up to 0.7 lines at the firm mark in one reading.

**Other controls.** (1) Real books cut to the same line shapes (Latin, Castilian, Italian), with their own lucky books: is the Voynich above, inside or below them? d and f have nothing to find there and should stay at luck. (2) A book spun from the sign model. (3) Planted lines, 40 of each: Latin letters mapped to signs by rank; words from another group; copy of a line exact and with one word in three altered; one word three times in a row; the line backwards; half the words given one shared ending. Report the share found at E 1 and 0.1. A kind that finds under half of its own plant at E 1 is called blind.
**Steadiness.** Rerun with blocks of a whole group instead of three pages, and with a simpler model; say which top lines keep E at or below 1.

**Patterns among firm lines.** Place in paragraph, drawing break in the line, scribe, picture kind, page, distance: compared with 2,000 random picks of as many lines (for distance: within the same groups). Mark p 0.01 because several are tried.
**Ordinary line.** The line of 8 words or more whose worst kind is mildest, in both readings.
**Scans.** Look at the ten or so firmest.
Anything added later is marked LATER.
**Detail fixed while coding, before scoring:** top-line first and last places are shuffled over 12 pages instead of 3, because three pages have too few of them. Groups under 60 lines are ranked together.
**LATER, after seeing results:** count of runs of three or more (runs.py); the plant "one word five times"; the plant "another group's line" rerun with the source line removed, because the first run found the copy instead; counts of -an and opd words; the look at whether strange lines gather on f108, f111, f113, f114. Two Spanish books were too short to fill the line shapes and were replaced by two others.
