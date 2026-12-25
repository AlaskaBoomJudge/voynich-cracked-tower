# Attack on "the strangest single lines" (2026-12-25)

**Verdict: holds with limits.** The top line stands. Line 3 is truly odd, but for a different reason than the study says. The two lines of repeated words miss the study's own mark once enough shuffled books are counted. Line 5 is fragile. The counts are nearly all right.

## Safe wording
> We looked for the oddest single lines in the Voynich's running text. One stands out: **f111v line 33, where four words end in the rare "an"**. Shuffling words among nearby lines gives a line this odd in about 1 book in 240 (about 1 in 35 after allowing for seven kinds of oddness). Shuffling only inside each page gives about 1 in 45 (about 1 in 6 after the seven). A second, **f114r line 14, has four words in a row sharing "opd"**, a string found in 11 words of the running text. The famous repeat lines f113v.22 and f75r.38 are rare too, but a line like them turns up in roughly 1 shuffled book in 7 to 10. Over the whole book, more lines than luck gives are crowded with one word part. None of this is a reading, or a sign of a message.

## The five lines, with enough luck
The study used 100 shuffled books and stretched the tail beyond them. I ran its own code with 1,000. E = such lines per shuffled book, worse of the two readings. Its mark is 0.1.

| Line | Study | 1,000 books | Shuffled inside the page only (600 books) | Verdict |
|---|---|---|---|---|
| 1. f111v.33 | 0.0055 | **0.004** | **0.023** | holds |
| 3. f114r.14 | 0.060 | **0.035** | **0.058** | holds, wrong label |
| 5. f102r2.3 | 0.091 | **0.070** | 0.31 | fragile |
| 2. f113v.22 | 0.053 | 0.115 | 0.34 | misses the mark |
| 4. f75r.38 | 0.064 | 0.141 | 0.18 | misses the mark |

- Inside-page shuffles matter because this project's result A3 says spelling jumps at page turns.
- For the two repeat lines the stretched tail was too kind. 25 to 33 real hits in 1,000 books show it.
- With 1,000 books **f3v.3** (two words ending in *m* inside the line) comes under the mark: 0.056, and 0.074 inside the page. The study calls that test blind, so I would not promote it. It does show that the list of five is not fixed.
- **The group claim holds.** One reading has 6 such lines and the other 9 (six kinds; copies not rerun). Luck gives about 0.6, and never more than 4 in 300 shuffled books.

## Claim by claim
| Claim | Result |
|---|---|
| Counts: 3,627 lines, 24 *-an* words, no other line with three, *okaiin* five times | **Right.** My own loader agrees. The *opd* words number **11, not 10**, also in the study's own loader |
| f111v.33 is strangest | **Holds** under every fair setting, also in my simpler measure (0 to 2% of shuffled books) and in a third reading (RF). Photos: all four really have one short stroke, and the *ain* before them has two |
| It hangs on single strokes | If one *an* were read *ain*, E rises to about 0.2. If two, nothing is left. One old reading (marked F) has *okaiin* for *okan* |
| f114r.14 "spelled like another scribe" | **Not carried.** Swap three of the four *opd* words for others and E goes from 0.03 to about 9 or more, never under 0.1 in 48 tries. The score counts one odd string four times. The cluster itself is real: a shared three-sign string this rare turns up in 0.3 to 0.4% of shuffled books (added later) |
| f113v.22, one word five times | **Count right, rarity overstated.** *daiin* also comes five times in f101r.8, a line twice as long. The RF reading has *otaiin* for the last one; the photo looks like *okaiin* to me |
| f102r2.3 | **Fragile.** At the study's settings it passed in 5 of 10 IT reruns. RF reads *qokal*, not *qokol*, and is unsure of two spaces. No photo on disk |
| Crowding beats chance | **Holds.** 10 and 10 lines, luck about 1, most 7 in 300 books. Inside the page only: 6 and 5, still more than nearly all lucky books |
| Repeats beat chance | **Holds against the study's shuffle** (6 and 7, most 5). **Narrow inside the page** (3 and 4; 6% and 2% of lucky books do as well) |
| Far fewer near-copies than real books | **Holds for prose.** Lines sharing a three-word run: Voynich 267, thirteen prose books 989 to 3,228. **Not for verse:** in 1,300 lines Ovid has 18 and Vergil 23, the Voynich 33 to 111. It is also above its own luck (267 against 72), so "hardly any" is too strong. The study tried no verse |
| A line of disguised plain Latin would show | **Holds when signs stand for letters.** Four disguises, also random tables and two signs per letter: 88 to 100% caught. **Fails for a word code** (each Latin word replaced by a Voynich word): 7%. Say "Latin in a letter-by-letter disguise" |
| Most ordinary line f112v.27 | **Holds.** First in five of six settings, second in the other. Note that *pchodain*, *teeedy* and *qokeear* are rare words (2 to 4 uses). "Ordinary" means only "no check rings" |
| Photo remarks | I looked at lines 1 to 4 and agree: no other hand or erasure seen |

## The picture
Clear, readable, right crops. It should change:
1. Line 1 "1 book in 180" is fair (I get about 240). Line 2 should say about 1 in 9, line 4 about 1 in 7. Line 5 about 1 in 14, or 1 in 3 inside the page.
2. Line 3: drop "Spelled more like another scribe's pages than its own". Keep the four *opd* words, with 11 for 10.
3. The large odds on the right are before the seven tries; the warning is only in the small gray note. Put it at the top.
4. "The five strangest lines" would be safer as "Five strange lines".

## Where my own test was weak
My simpler measures found only 50% (one word five times) and 68% (four *an* endings) of planted lines at the 0.10 mark. I had asked for 80%. So where they fail to confirm lines 2, 4 and 5, that means little. The verdicts on those lines rest on the study's own measure with more shuffles. In my measure line 3 is unremarkable across the whole book, but first inside its own section.

I made two mistakes on the way, both fixed and noted in the protocol: a wrong word count for lines with unreadable words, and opening-line words leaking into other lines in one shuffle.

## Not tested
- The near-copy score with 1,000 shuffles, and its pairs f84r.15 with .22 and f10r.4 with f44v.12.
- The lines kept apart (rings, f57v, f66r), and the patterns by place, scribe and distance.
- RF as a full third reading. Its file marks paragraphs differently, so only single lines were compared.
- The scan of f102r2 (not on disk), and the forum threads.
- ZL, IT and RF are readings of the same pages, not independent proof.

Files: PROTOCOL.md; own.py, a_count.py, b_own.py, c_seeds.py, d_change.py, e_later.py, f_own2.py, g_phrases.py, g2.py with their .txt outputs; an_zoom.jpg, lines_zoom.jpg. In b_own.txt ignore the S3 crowding rows; f.txt has the corrected ones.
