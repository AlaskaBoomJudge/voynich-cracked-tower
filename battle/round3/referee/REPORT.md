# Referee: battle round three
2026-12-26, Claude Opus 5.6. Three attackers worked apart. I reran the numbers the conclusions hang on, with my own short code. Scores rate programs, not people.

## Short answer
- **The main result holds.** Kestrel is first on all three boards. Two of the leads are settled. The lead on the 34 tests is on the line.
- **The newcomers' low places hold.** No correction moves a place.
- **One of our scores is wrong and must be replaced:** the refitted grille. The mistake is ours, not its author's. It gets **35.1, not 32.7**. Still last.
- **Two unranked versions of the line maker do better than the ranked one.** That must be said in the text.

## What I reran

| Number | In our report | Mine | Verdict |
|---|---|---|---|
| Grille refit on the 34 tests, with the author's real rules, 40 texts per match | 32.7 | **35.1** [38, 40, 31, 32] | Error confirmed |
| Same on the outside lists and detective | place 16.0, 100% | place 16.0, 100% | No change |
| Grille, published numbers | 36.2 | 36.2 | Still a point above the mended refit |
| Grille in its author's own set-up | 14 of 14 | seed 42: 14 of 14; 30 other seeds: 13.70 | His claim holds |
| Kestrel ahead of the skribe, 34 tests | 96% | **95.0%** (40,000 redraws) | On the line |
| Drift wheel on the detective | 84.3% | **84.0%** on the round three texts | Old number was for old texts |
| Line maker v2, published setting | 64.9 | 64.9, place 12.3, detective 98.7% | Beats the ranked version on all three boards |
| Line maker v3 | 61.0 | 61.0, place 9.9, detective 97.5% | Beats the ranked version on two boards |

All 16 ranked rows came out the same with my own arithmetic. ([board.txt](board.txt))

## The error in rivals.py
The author asks two things of line edges: "at least 3 times as common there as elsewhere". Our function `fit_g` turned both into "within 1 of the real value". In style B the real values are about 41 and 22. So these two rules drowned the other twelve: they made up 94 to 99% of the distance there. Our rules say we used the author's own distance. We did not.

I changed that one line and nothing else, and ran the same search again. ([rlib.py](rlib.py), [refit.txt](refit.txt))
- The settings found are the same as the attacker's. He got 35.5 with 10 texts. Use **35.1**, from 40.
- A more careful pick (top ten settings tried on 6 new seeds) gives 33.8. So refitting does not help this program at all.
- The attacker's "76 on five new seeds" should not be quoted. That distance has rare huge values. My 12 seeds give a median of 9 and a mean of 17, against 1.99 reported. The point stands: the reported fit was luck.

No error found in judge3.py. The old grille's numbers came out the same when I measured 12 texts again.

## Where the attackers seemed to disagree
- **96, 95, 94, 92 or 97% for Kestrel over the skribe?** All are honest answers to slightly different questions. By the battle's own method it is 95.0% (mine) or 95.1% (the attacker's). With larger sheet swings it is 91%. Write "about 95%, not firmly settled". Do not write 96%.
- **Is the line maker mid-table or near the bottom?** Both. It is in the middle on the 34 tests, and 14th of 16 on the other two boards. Its 7th place is not settled: the drift wheel is ahead in 84%, and it is ahead of the big wheel in 62% and of E3 in 72%.
- **Did our refit help the grille?** No. The old one hurt it by 3.5 points, the mended one by 1.
- **Are the drift wheel's texts the same as before?** No. drift_wheel.py walks through a Python set, so the seed does not fix the text. I started it with two different hash seeds and got two different texts. The other wheels gave the same text both times.

## Habits I counted again ([small.txt](small.txt))
- **Kestrel, first signs, style A:** 14% of lines start with the same sign as the line above. Real: 5 to 6%. In style B 13 to 14% against 10 to 12%, so not clear.
- **Kestrel, near-copies 2 to 5 words on:** 2.8% on average, real 3.5%. About a fifth too few, but very uneven: a third too few in A1, almost none missing in A2.
- **Line maker v2:** 11 to 16% of later words in top lines start with p or f. Real: 2 to 3%.
- **Grille:** 1 to 2% of words end in aiin. Real: 11 to 13%.

## Correct before publishing
1. **Grille row:** replace 32.7 by 35.1. Lists: 59, 54, 64, 51, 39, own list 60. Place 16.0 and 100% stay. Texts are in [texts/](texts/), settings in [fits_fixed.json](fits_fixed.json).
2. **Rules page:** add a dated note. The refit was not "a gift from us". The first refit used a changed distance by mistake.
3. **Kestrel over the skribe:** 95%, not 96%.
4. **Drift wheel:** 84.0% on the detective. Say its texts were made anew.
5. **Say in the findings** that the line maker does better unranked: published setting on all three boards, version 3 on two. Say that the published setting was fitted partly on pages we judge. Say that the grille's published numbers beat our refit by a point on the 34 tests.
6. **Do not present places 4 to 11 as an order.** Mark ties.
7. **"First on six lists":** add that adourish's list is a tie with the drift wheel (86.4 to 86.2).
8. **Real pages on the detective, 40%:** say that this belongs to this deal of sheets. Cannot tell is 50%.
9. **Kestrel's page deal must stand next to its score.** One learned page covers 62% of a fake page's words. Real pages: 33%. A detective that looks for this catches Kestrel 96.5% of the time (attacker's number).

## Safe wording for the public page
"Two programs by other people joined: adourish's line maker and lingengyuan's chained grille. Kestrel stays first on all three boards. On other people's tests and against the detective its lead is settled. On our own 34 tests it leads the skribe 88.7 to 84.1, ahead in about 95% of redraws, which is right on our line.

The line maker lands in the middle on our 34 tests (63) and near the bottom on the other two boards. We ranked version 2, refitted on our learning pages. Its published setting does a little better on all three boards, and version 3 does better on two. None comes near the top three.

The grille is last on all three boards (35). It does pass its author's own 14 checks, as he says. Those checks have wider limits and ask other questions than ours. Our first refit had a mistake of ours in it. We corrected it. The published numbers still do about as well.

Places 4 to 11 are mostly ties. Kestrel works mainly by reusing the word lists of real learned pages, and a check made for that finds it almost every time. None of this shows that the book is meaningless, or how it was made."

## Not done
- From the attackers, not rerun by me: eight other set-ups, other refits of the line maker, the second detective, the 96.5% check, the leak check, the remeasured outside lists.
- Nobody ran the outside lists on other pages. So "first on all three boards" is tested on other pages for two boards only.
- Sheets were not redrawn for the mended grille. Its last place rests on the old version's redraws (behind shuffled words in 100%) and on a gap of 7.6 points.
- Style B has three sheets a side. No method mends that.
- I changed nothing outside this folder. rivals.py, the protocol and the board still hold the old numbers.

Run order: refit.py, score.py, board.py, small.py.
