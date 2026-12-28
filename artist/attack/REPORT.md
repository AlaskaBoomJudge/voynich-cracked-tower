# Attack on artist/ (2026-12-27, Opus 5.6, own code)

**The numbers hold. The reading "drawing habits" does not. A plain count of how much line is on a sheet separates the scribes at least as well as the AI readers, and picks out the same five sheets.**

## What fails first
1. **It is mostly the amount of drawing.** Sort the 16 sheets by line length, or by filled squares in the chopped deck: the top five are exactly the five scribe 2 sheets, with no overlap.
   - Squares alone, used as if they were a reader, score +.406 (p .0017). The real readers score +.255 (lines) and +.314 (shadows).
   - The likeness in line length explains 51% of the lines score, 33% of shadows, 24% of chopped. With it out: lines p .14, shadows p .007, chopped p .10.
   - At page size, not only after scaling to one height, it is still the same five (p .0017).
2. **The readers' other cluster is also about line.** For lines and chopped, the best 6/10 split of all 8,008 is not the scribes. It is D1 D3 D4 E3 F2 G1, all scribe 1 and exactly the six sheets with the least line (+.374, against +.255 for the scribes).
3. **My simple shape measures do not separate the scribes once width is gone.** Eight measures: p .09; left-out booklet 60% right, p .28. With size also taken out: p .47.
4. **"Blind" is true of the readers, not of the cutting.** The cutter was told to read FROZEN.md, which names the other scribes' sheets, and saw the writing on the scans. It reported this itself; FINDINGS.md leaves it out.
5. **"Three of four named exactly the five" is too strong.** See part 1.

## 1. Scoring, key, groups
- Own score from the rules: every main and per-reader p is the same. Key, page lists and the answer files match the readers' originals.
- Named groups, decoded:

| Reader | Firm | Loose |
|---|---|---|
| lines 1 | E1 E2 G2 | F3 (D2 "fits no group well") |
| lines 2 | D2 E1 E2 F3 G2, "fairly firm" | none |
| shadows 1 | E1 E2 F3 G2 | D2, "weaker fit" |
| shadows 2 | E1 E2 F3 G2 | D2, "less surely" |
| chopped | D2 E2 F3 | E1 (G2 in another group) |

- **Right wording:** one reader named exactly the five firmly. Two named four and added the fifth as a weak fit. The fourth named three plus one loose. No scribe 1 sheet was in any of these groups.
- **How to count it:** as a description, not a new result. It comes from the same scores that gave the p-values. The readers are one AI model, two on each deck (they agree .86 and .91), so not three witnesses. Dropping scribe 5 from the target came after the key.
- The scores do agree: of all 4,368 sets of five, the scribe 2 set is the tightest in lines and in shadows (13th in chopped). That is a look, not a p-value.

## 2. Leaks
- **None found to the labels.** The logs show each reader opening only its own deck (the chopped reader also its own close-ups). No page number, scribe or style A/B is mentioned. The memory notes they were shown do not name scribes.
- **Not excluded:** all five recognized the Voynich. The model may know which plant pages are style B. Their hidden thinking is empty in the logs, so this cannot be checked.
- Each reader took under a minute and wrote all 120 scores in one go. These are quick group impressions, not 120 separate judgments.
- **Hand repairs differ:** lost parts were marked by hand on 24 of 40 scribe 1 pages, 4 of 20 scribe 2 pages, 4 of 4 scribe 5 pages (scribe 2 against 1: p .0035, smallest possible). This and ink, grain and pieces taken out: lines p .0017, shadows p .0035. So it is not the cause of the score.

## 3. Plain causes
| Cause | Verdict |
|---|---|
| Amount of line | Main cause for lines and chopped. Part of it for shadows |
| Width | Real (p .007) but explains only 4 to 7% of the scores |
| Root mass | Scribe 2 higher, .23 against .18, but p .18. Not shown |
| Pale ink, skin grain, broken pieces | No. Scribe 2 ink is not darker (p .21), and line length still differs with ink out (p .005) |
| Place in booklet | Not the whole cause. No inner sheet is scribe 2 or 5; without the inner sheets all decks still give the smallest possible p (.012) |
| Room and text | Open. Scribe 2 and 5 sheets have more words (p .007), and their plants start lower and are less tall. With words, height and top out, line length falls to p .11, width to p .38 |
| Kind of plant | Not testable here. Nothing separates it from habit |

More words did not squeeze the plants narrower: these pages have more words and wider plants. Inside scribe 1, words and line length are unrelated (+.05). So text does not simply drive the amount of drawing; both change with the scribe. Which was fitted to which is not shown.

## 4. No AI readers
Measures were fixed before I computed their group difference. **I was not blind:** I had already seen the picture sorted by scribe and the width and line table.

| Measures | Score p | Left-out booklet right | p |
|---|---|---|---|
| Line length only | .0035 | 92% (only F1 wrong) | .005 |
| Width only | .016 | 78% | .05 |
| Both | .0035 | 87% | .026 |
| Eight shapes, width removed | .09 | 60% | .28 |
| All ten | .009 | 82% | .04 |

**So sheets do separate by scribe without AI, on size.** Line length was picked knowing it differed, so its p is not a fresh test.
**What survives for the readers:** with my size and shape measures all out, shadows still give p .0035 and lines .014. Something is left that I did not measure. Chopped also stays (.03), and taking out measures this way is never complete.

## 5. Scribe 1 alone
- It splits too. Best set of four in lines: E4 F4 G3 G4 at +.48, against +.55 for scribe 2's best four. In chopped, scribe 1 is as tight (+.43 against +.42).
- In shadows scribe 2 stands out more: +.60 against +.32.
- These are best-of-many sets, so compare only roughly. One scribe's sheets hold at least two "kinds" a reader would give to different people. **A cluster is therefore not proof of a person.** Scribe 2 is special in having all its sheets in one cluster.

## 6. Safe to say
- **Safe:** in booklets D to G, the plants on scribe 2's sheets are wider and hold far more drawn line than those on scribe 1's. Blind AI readers and a plain line count both find it.
- **One artist or several:** open. All readers said 5 or 6 of 10 for more than one. One artist drawing fuller plants on some sheets fits as well.
- **Artist = scribe:** not shown. Scribe 5 is one sheet that does not join scribe 2 and in line length sits with scribe 1. No conclusion from one sheet.
- **Time of work, source or kind of plant:** all fit, none tested. Sheets of one scribe may simply have been made together.
- **Not safe:** "drawing habits change with the scribe", "three of four named exactly the five", "blind" without the note on cutting, or the chopped pass as proof of a different pen. That deck still shows the amount of line.

**Fix in FINDINGS.md:** add the line count, the cutter note, and the corrected group wording.
**Next test that could decide more:** match sheets, or single plants, on amount of line, then ask readers again. A fair control must have the same amount of line in every picture.

Scripts: base.py, check.py, shape.py, extra.py, logs.py. Output: check.txt, shape.txt, extra.txt.
