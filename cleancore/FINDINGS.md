# The clean core: do our main results survive on the plain middle of the text?

> **CHECKED ([attack/REPORT.md](attack/REPORT.md)). It overrules the text below where they differ.**
> - **Stand (1, 2, 3, 4, 6, 7, 8):** like words crowd; word ends go with next starts; sh rather than ch before a q-word; neighbor lengths go together; page flavor; sheet flavor; star fronts and backs alike.
> - **Weaker (5):** "alike two apart" is mostly plain nearness. That it shrinks in the core came from the shuffle, not from the edges.
> - **8** is not special to the foot and the head of a page: all neighboring thirds of a star leaf are about as alike, and self-copying fakes do it too.
> - **Cannot tell (9, 10):** matching endings are low, but not far below every real text; the test for traveling rare words is nearly blind.
> - None of this shows meaning.
2026-12-26, Claude Opus 5.6. Rules: [PROTOCOL.md](PROTOCOL.md), written first. Idea: clean first, count later, after Nick Pelling (2016, 2017); the recipe is ours. Not attacked yet.

**Answer: eight of the ten results are still there in the core, and none of the ten turned out to be an edge effect. The other two (matching endings, traveling rare words) stay open: cannot tell.** The core is 18,028 of 31,803 paragraph words (57%), on all 45 sheets.

## What fails first
- **10, rare words that travel together: not there, before or after cleaning.** For the core this says little: only 5 of 16 real texts pass there, against 12 of 16 in full. Cannot tell.
- **9, matching endings: "far below real languages" is too strong.** The Voynich is well below 15 of 16 real texts, but one real manuscript, Vienna 4135 (Latin), is almost as low: 28 against 21 (letters) and 20 (units) in the core. The error is 4 to 8, and the error itself is shaky. Cleaning does not change the picture.
- **5, two-apart: survives, but gets smaller.** In units the core is below all 40 thinned texts (ZL) and all 20 (IT2a), so part of it seems to come from the edges. In letters the drop is within luck. Words one and three apart are also more alike than chance (+25% each, against +32% two apart), so most of it is plain nearness.

## The table (ZL)
\* = passes: p times 10 is .05 or less, in all blocks together or in two blocks. Thinned = full text cut at random to the core's size, 40 times; mean and middle 95%.

| Question | Full L | Thinned L | Core L | Full U | Thinned U | Core U | Label |
|---|---:|---:|---:|---:|---:|---:|---|
| 1. Like words crowd (extra pairs) | +8.6%* | +9.3 (8.0 to 10.3) | +9.0%* | +7.9%* | +8.6 (7.4 to 9.8) | +8.6%* | **Survives** |
| 2. Word end goes with next start (thousandths of a bit) | 211* | 217 (209 to 226) | 232* | 221* | 228 (218 to 236) | 240* | **Survives** |
| 3. *sh* rather than *ch* before a q-word (log odds) | .64* | .66 (.58 to .75) | .74* | .63* | .65 (.50 to .74) | .75* | **Survives** |
| 4. Neighbor lengths go together (r) | .131* | .136 (.126 to .145) | .158* | .129* | .136 (.126 to .146) | .148* | **Survives** |
| 5. Alike two apart (extra pairs) | +38%* | +38 (24 to 50) | +32%* | +36%* | +37 (30 to 45) | +28%* | **Survives, smaller** |
| 6. Page flavor (likeness) | .28* | .22 (.20 to .23) | .27* | .26* | .20 (.19 to .22) | .25* | **Survives** |
| 7. Two leaves of a sheet (likeness) | .37* | .29 (.27 to .31) | .36* | .33* | .26 (.25 to .28) | .33* | **Survives** |
| 8. Star pages, foot of front and head of own back (likeness) | .48* | .38 (.33 to .42) | .49* | .46* | .36 (.31 to .42) | .46* | **Survives** |
| 9. Matching endings (thousandths of a bit; lowest real text 25 full, 15 thinned, 28 core) | 18 | 15 (10 to 19) | 21 | 16 | 13 (10 to 16) | 20* | **Cannot tell** |
| 10. Rare words travel together (extra pairs) | -0.2% | -0.4 (-0.9 to 0.4) | -0.6% | -0.1% | -0.5 (-1.0 to 0.3) | -0.6% | **Cannot tell**, absent in full too |

L = letter by letter, U = units (qo, iin, in, ch, sh, cth, ckh, cph, cfh as one sign). IT2a gives the same labels for 1 to 8 and 10. It passes 9 in both, but the L pass in ZL is needed too.

## What to know about the eight
- **By block (ZL):** 2 and 4 pass in every block. 1 is weak in A plants (+2 to +3%, misses in letters, just passes in units) and passes in the other four. 3 leans the same way in all five blocks. 5 passes alone only in bathing and stars.
- **6 to 8, small blocks:** jars (3 sheets) and bathing (5 sheets) cannot pass alone however strong the effect. 6 and 7 rest on A plants, B plants and stars.
- **7 does not rule out slow change through the quire.** The other leaf is always from the same quire.
- **8, the sharper form** (front-to-back beats back-to-front) holds in 10 of 11 star leaves in the core, 11 of 11 in full. With six sheets its p cannot go below .016, so after correcting for ten questions it cannot pass. Foot and head likeness as such also shows in many ordinary books.
- **Doubtful spaces:** with words beside a doubtful space also cut (15,428 words left), 1 to 8 still pass. 2 falls from 232 to 187, so doubtful spaces feed it.
- **Survival is not meaning.** The skribe, a fake, passes 1, 2, 4, 5, 6 and 7 in the core too, in all three of its texts.

## Yardsticks, cleaned the same way
Seven manuscripts with their true lines, nine books poured into the Voynich shape, five fake programs (nine texts, three from a self-copier), and Latin in the Naibbe cipher.
- **Cleaning made an effect once** (7, one Castilian book, just over the line).
- **Cleaning killed an effect beyond thinning seven times:** 8 in three books and one skribe text, 10 in two real texts, 1 in Vienna 4135. Mostly near the line. So a loss in the core would have been weak proof of an edge effect, above all for 8.
- **3 is in none of the fakes** (0 of 10 texts, counting the cipher).
- **4 runs the other way in real texts:** long goes with short in all 16 (-.02 to -.22 in the core). Voynich +.16, skribe +.15 to +.18.

## Power
The thinned text passes 1 to 8 in every one of 40 draws, so an edge effect of full size would have been seen. A small part coming from the edges would not. For 9 and 10 the thinned text passes 0 to 5% of the time.

## Limits
- This tests whether results *depend* on edges. It does not say the edge habits are unreal.
- ZL and IT2a read the same pages. They are not two witnesses.
- The core still holds undetected misreadings, and words next to drawings that the files do not mark.

## Deviations
1. **Shuffles for 1 to 5 move words inside the page,** not whole sheets, so page flavor cannot make a result. Ranges redraw whole sheets; for 1 to 5 none of them includes zero. 6 to 8 deal whole sheets or leaves.
2. **Question 9 has no p value.** Rule used: score plus two errors must stay below the lowest real text. Its error comes from leaving out groups of sheets.
3. **Question 8 is judged on one block,** the stars, as worded.
4. **Question 10** uses mixed halves of each page's own words as the rival, as in sheetwords. Against words simply dealt to other sheets the full text shows +0.7% (p .007).
5. **Thinning** slides the core's own pattern of kept and cut words to a random place on each page. It leaves 11% fewer neighbor pairs than the core.
6. **Titles, centered and right-set lines are out of the full text too.** Sheets 85/86 and 58 fit no block and are out. A doubtful space counts as a space.
7. **Manuscripts:** no sheet plan was at hand, so four pages in a row count as a sheet and the first line of each text block as a top line. 7 and 8 mean less there.
8. **Contest fakes** exist only for A plants and stars, one text each except the skribe.
9. **A small pilot came first and showed me Voynich numbers.** After it I added the side numbers (one and three apart, front-to-back), replaced books that were too short, and fixed a rounding error in one p value. The ten measures did not change. The marking code was written after the pilot.

**Counted:** 3 text versions (ZL, IT2a, ZL without doubtful spaces) x 2 ways of counting signs x 10 questions = 60 core results, all in run.txt; 26 yardstick texts; 492 runs.

Files: core.py (cleaned text), core.txt (word counts), run.py, run.pkl, report.py, run.txt.
