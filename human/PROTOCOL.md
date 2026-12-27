# The human scribe: rules written before anything was measured or built
2026-12-26, Claude Opus 5.6. The owner's idea: [PLAN.md](PLAN.md). The owner then said twenty habits or "whatever you want".

## Twenty habits, each one a switch or a measurement
**The hand** 1 familiar sign orders. 2 one word flows into the next. 3 word sizes that feel right. 4 small favorite words.
**Eyes and memory** 5 glance at a word close by on the page. 6 recall a word just written. 7 change it a little on the way. 8 look at another page, rarely. 9 ruts: what was just written gets easier.
**Taste** 10 do not start a line like the line above. 11 do not write the same word twice running. 12 swap easy twins (ch/sh, k/t) for variety.
**The page** 13 dress up paragraph starts. 14 dress up the top line. 15 special line starts. 16 special line ends. 17 shorter words as room runs out.
**Time** 18 tire down the page. 19 carry habits to the next page and drift. 20 leave slips.

## Part 1. Eyes or memory, asked of the book itself
Take a word and the words in the line right below. If the scribe follows **memory**, a word is most like what was written last: the right end of the line above, so likeness slopes with sideways distance. If the scribe uses **eyes**, likeness peaks straight above and falls off on both sides. Line edges, paragraph tops and rare signs are left out; the general likeness of each word to its page is taken off (lines four or more apart).
- **Peak** = likeness within 4 signs sideways, minus the mean of 10 to 30 signs to either side. **Slope** = 5 to 30 signs back toward the end of the line above minus 5 to 30 signs the other way.
- 95% range by redrawing pages. Eyes are shown only if the peak's range is above 0 in both styles, and in the fakes with planted eyes but not in those with planted memory.
- **Limit known now:** gaps at drawings are not in this layout, so plant pages are blurred. Star and bathing pages are cleaner.

Also measured in the book, the 38 volunteers and Latin: habits 10, 11, 9 (new words down the page), 18 (word length down the page), 19 (top against bottom of a page).

## Part 2. The program
Writes sign by sign. Habit gives the odds for the next sign. A seen or remembered word multiplies the odds of its own next sign (the pull). Learns only from a match's learning sheets. No stack of cards, no list of words, no real page as a source. **It does hold a large table of sign habits. A fluent writer has one too, but that is a gift from the finished book.**
Practice only on scribe 2's bathing pages, one setting for all four matches. Then freeze, 40 texts a match, score once: 34 tests, detective, page copying. Versions: none, memory, eyes, both; then each habit off.

**Bets.** Eyes peak in the book: 35%. Score 65 to 78. Best habit to keep: line edges and paragraph tops. Looking (eyes or memory) worth under 5 points.

## Changes and additions, dated
- **2026-12-26, after the first look at Part 1.** The peak straight above also shows 2 and 3 lines away, so it is partly "same place in the line". The corrected test takes off the same curve for lines 5 to 9 apart ([eyes2.py](eyes2.py)). The first version is kept in measure.txt.
- **Added at the owner's request while running:** pace down the page ([pace.py](pace.py)) and whether rare signs fall where writing is quick ([oddsigns.py](oddsigns.py)). Not planned beforehand.
- **Each of the four versions gets its own tuning on the practice pages,** same effort, so that none is judged with another's settings. "No looking" also has no ruts. "Eyes" has no ruts either, since ruts are a kind of memory.
- **Habit 11 is dropped:** in the plant and star pages words repeat at once more often than chance (1.34 times), not less. Volunteers do avoid it (0.59).
- **Also added at the owner's request:** pauses ([breaks.py](breaks.py)): likeness across drawings and across likely pen dips. Exploratory.

## For later (the owner's ideas, not started)
- **Ink settling.** Slow drift over many dips, then a jump after stirring or a new batch: a clock for writing sessions. Look for jumps inside a page, where photo light is constant.
- **Pen angle.** Stroke thickness against stroke direction gives the angle of a flat nib. Per scribe, without using spelling. Practice on pages by a known scribe split in two.
- **Pictures seen, not meant.** Do habits shift beside a drawing beyond the known restart?
- **Left or right hand.** A mirrored nib angle, stroke direction, ink pools at stroke ends, smears. Angle alone is only a hint.
