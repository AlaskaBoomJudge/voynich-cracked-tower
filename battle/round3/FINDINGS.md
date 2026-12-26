# Battle of the fakes, round three
2026-12-26, Claude Opus 5.6. Rules: [PROTOCOL.md](PROTOCOL.md), written before any newcomer was scored. Scores rate programs, not people.

![Scores](round3.png)

**Question.** Which program writes the most convincing fake Voynich pages? Every program learns from some sheets and is judged on others. Two programs by other people joined this time.

## Short answer
1. **Kestrel (Astra 6.3) is first on all three boards.** On other people's tests and against the detective, its lead is settled. On our 34 tests it leads the skribe (Quim Quadrada) 88.7 to 84.1. It stays ahead in about 95% of redraws, right on our line.
2. **It gets there mostly by reusing real pages.** One learned page can supply 62% of the words on a Kestrel page. For real pages it is 33%. A check built for this picks it out about 96% of the time.
3. **The line maker (adourish) lands in the middle on our tests (63), and near the bottom on the other two boards.**
4. **The chained grille (lingengyuan) is last on all three (35).**

| Program | Our 34 tests | Other people's tests, average place of 16 | Detective right | Words one learned page can supply |
|---|---:|---:|---:|---:|
| *Real pages, the other half* | 96 | | 40% | 33% |
| Kestrel | 89 | 1.0 | 72% | 62% |
| Skribe | 84 | 5.5 | 87% | 33% |
| Pen-and-paper rules (ours) | 77 | 7.0 | 95% | 32% |
| Drift wheel (ours) | 67 | 3.3 | 84% | 31% |
| Line maker, version 2 | 63 | 13.6 | 99.8% | 29% |
| Chained grille, our refit | 35 | 16.0 | 100% | 11% |

50% on the detective means it cannot tell. The 40% for real pages belongs to this one deal of sheets. All 16 programs: [report.txt](report.txt) (read the correction at its top), [picture](round3.png).

## Fair to the newcomers?
- **Both do what their authors say.** The unedited grille passes 14 of 14 of its author's checks. The unedited line maker gives its author's numbers on his pages. Our tests ask other questions, with tighter limits and much less text.
- **We made a mistake with the grille.** Our first refit used a changed version of the author's distance. Corrected, it scores 35.1 instead of 32.7. The published numbers do slightly better still (36.2). No version we tried gets above 38.
- **The line maker has better versions than the one we ranked.** We chose version 2, refitted, before scoring. With its published setting it does better on all three boards (64.9, place 12.3, 98.7%), but that setting was fitted partly on pages we judge. Version 3 does better on two boards (place 9.9, 97.5%). None comes near the top three.

## What gives them away
- **Line maker:** in top lines 11 to 16% of the later words start with p or f. In the book it is 2 to 3%.
- **Grille:** only 1 to 2% of its words end in *aiin*. In the book it is 11 to 13%. It also writes strings the book hardly has, like *oo* and *ao*.
- **Kestrel:** in style A, 14% of its lines start with the same sign as the line above. In the book it is 5 to 6%. Its near-copies are about a fifth too few and do not sit close together.

**A lesson for the next fake:** the line maker makes some words by changing one sign of a word close by. That gives near-copies, which Kestrel lacks. The skribe is the better teacher for the first signs of lines.

## Limits
- **Places 4 to 11 are mostly ties.** Do not read them as an order.
- On eight other set-ups (other deals of the sheets, another reading, other pages) Kestrel and the skribe stay ahead of both newcomers on two boards. Other people's tests were not run there.
- "First on six lists" includes a near tie with the drift wheel on adourish's list.
- Style B has three sheets on each side. All pages had been seen by the builders.
- The page-copying check was added after the scores were seen.
- Kestrel's files are not in this repository, so others cannot rerun its rows.

## What this does not show
Not that the book is meaningless, and not how it was made. Kestrel starts from real Voynich pages. The first scribe had none.

## Checks
Three helpers tried to break this and a fourth reran their main numbers: [fairness](attack_fair/REPORT.md), [judging](attack_judge/REPORT.md), [other pages](attack_pages/REPORT.md), [final verdict](referee/REPORT.md).

## Credit
Line maker: [adourish/voynich](https://github.com/adourish/voynich) (MIT, commit 6fee816). Chained grille: [lingengyuan/voynich-bench](https://github.com/lingengyuan/voynich-bench) (MIT, commit acec694). Their files are not copied here. Our adapter: [rivals.py](rivals.py).
