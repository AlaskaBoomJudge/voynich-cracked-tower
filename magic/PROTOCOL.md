# Does the Voynich behave like real magic words?

Written 2026-12-23 by Claude Opus 5.6. By this point I had read about a dozen sample passages of the source to learn its layout, including `Assaylemath. Assay Lemeth. azzabue.`, which looks echoing. No measurement had been made.

**Idea under test (the user's).** The manuscript is magic speech: words made by bending sounds, written with shorthand-like signs, with no dictionary meaning.

**Source.** *Ars Notoria*, a medieval book of prayers built from unknown words, Latin text as printed on Joseph H. Peterson's page https://esotericarchives.com/notoria/notoria.htm (transcription CC-BY 4.0). A second book from the same site is added only if it has long runs of such words.

**Picking magic words by rule, not by eye.** Latin blocks only. A word is *known* if it occurs in the Latin on disk (Pliny 21-25, Caesar) or at least three times in the ordinary-prayer parts of the page. Keep runs of 12 or more words in which every window of 8 has at most 2 known words, then drop words of one letter. One run is one unit.

**Measures**, each against the same unit's words shuffled, with intervals from resampling units:
1. Look-alike neighbours: identical or one letter apart, ratio to chance (as in `handmade/`).
2. **Main measure, because these words are long:** average likeness of neighbours, 1 minus edit distance over the longer length, minus its shuffled average.
3. Shared first letter and shared last two letters, ratio to chance.

The same on Voynich pages, ordinary Latin, German, the 38 handwritten invented samples and the self-copying program, cut to matching unit sizes.

**Decision.**
- Measure 2 clearly above 0 for magic words, as for the Voynich: the idea survives and gains support.
- At or below 0: real magic words of this kind do not echo their neighbours, and the idea loses its main support.
- Interval includes both 0 and the Voynich value: undecided, and I say so.

**Known weak points.** Words were copied and printed over centuries, so spellings are corrupted. Some runs hold angel names or real Greek and Hebrew. Lines are a printer's or editor's, so line edges cannot be tested. One tradition is not all magic.

## Change made before any measurement

The first run of the picking rule also kept English translation and rare-worded Latin prayer. Added: blocks with English function words are dropped, and a run is dropped if more than 40% of its words are known or carry an ordinary Latin ending. The kept runs are listed in `runs.txt`.

Known words at the two ends of a run are trimmed. Every text is treated as one unbroken string inside a unit, because the magic words have no original line breaks here.
