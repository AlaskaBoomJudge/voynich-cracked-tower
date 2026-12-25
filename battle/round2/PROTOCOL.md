# Battle of the fakes, round two: rules, written before any newcomer was scored
2026-12-25, Claude Opus 5.6. Not attacked yet.

**What I knew when writing this.** All round one scores. The notes of the three helpers who prepared the newcomers (copy counts and errors on the LEARNING sheets, nothing on the judged sheets). I have looked at what the outside tests say about the real halves, to see that they run. The detective was tried on scribe 2's pages only, with throwaway fakes ([pilot2.txt](pilot2.txt)).

## Matches
The four of round one, unchanged: A1, A2 (style A, scribe 1, plant pages, 12 sheets a side), B1, B2 (style B, scribe 3, star list, 3 sheets a side). 40 texts per program and match. Same layout and same amount of text for all.

## Who is ranked (11)
Round one: Markelov, Markelov + our repairs, big wheel, stream, echo wheel, drift wheel, letter chain, shuffled words. Texts are written again with the same seeds.
New: **the skribe** (Quim Quadrada), **E3** (Sebastian Beyer), **the syllable generator** (SachekDenis).

Two versions came in for each newcomer. One is ranked, so that nobody gets two tickets. Fixed now:
- Skribe: **as published** (the helper found the refit unstable). It uses our stand-in for his missing slot file.
- E3: **refitted** and Syllables: **refitted** (no judged sheets behind the settings).

The other versions, "skribe without slot check" and round one's side rows are shown, not ranked. If an unranked version does better than the ranked one, the findings must say so.

**Side match** (B1, B2, shortened alphabet): Bystroushaak's gen_e. Judged pages, learning pages and all rivals are shortened the same way and the ruler is made again.

**Finished texts, ranked apart:** W10_FINAL (BIXXEZ), Timm and Schinner's own sample, self-citation remake, Naibbe cipher. Own lines kept (Naibbe has none of its own). Five kinds of test, as in round one. W10 uses its signs in its own way: "k" there need not be our k. So it gets a second row in which its signs are renamed one for one, by a search that makes them fit the learning sheets best. That row is a gift from us and is marked so.

## Judge 1: the checklist
1. **Same 34 tests, seven kinds, marks and weights as round one.** Nothing changed.
2. **Other people's tests only.** Four lists, run unedited: Markelov (19), Quadrada (measures.py), Beyer (battery.py and mechanism/tests.py), SachekDenis (tier2_metrics.py).
   - Every number that can be computed on both real halves counts. No picking. Left out: numbers fixed by the layout (lines, words per line, paragraphs), and anything needing drawings, other sections or 100 pages.
   - Beyer's files give long tables. The numbers read off are listed in authors.py. That choice is mine, made before scoring.
   - Quadrada's two "strange word" tests and his slot test need a reference: the learning sheets, and the stand-in slot file.
   - Same marks as round one (error = how much the two real halves wobble when a sheet is left out; 1 point up to 1 error, 0 points from 4). Score of a list = mean over its tests.
   - **Board: average rank over the lists.** In a list, its author's own programs are taken out before the others are ranked, and they get no rank there. Markelov with our repairs counts as Markelov's. Our own tests are not in this board.

## Copying check, tightened
Share of words inside runs of 4 or more words that follow the learning sheets in order, one sign of slack per word, average of 8 texts.
- **Yellow card:** more than 2 points above the real unseen pages in a match.
- **Out:** yellow card, and it is truly the ORDER that is copied. To see that, the same text is counted again with its words shuffled. The part that shuffling destroys must also be more than 2 points above that of the real pages. Reason: a program that likes short common words gets chance hits without copying anything.
- Four cheaters must be caught: photocopier, line thief, snippet paster, smudged photocopier. If not, the check is no good.

## Judge 2: the detective
- **Chunks** of about 150 words: a plant page, or a third of a star page. Whole lines. Words with rare signs are hidden on both sides, because two outside programs cannot write them (a second run shows them).
- **Features:** all made by machine, about 2,000 to 4,000: signs, pairs, triples by place in the word; joins over spaces; signs by place in line and paragraph; likeness of words and lines at many distances; page sums. No list picked by hand. Seven families, equal weight.
- **Learner:** ridge logistic regression. Strength 0.3, fixed on scribe 2's pages; it hardly matters there.
- **Exam:** one fake text against the judged pages, equal amounts. Learn on all judged sheets but one, then take the sheet left out: one real and one fake chunk side by side, which is real? Neither the fake nor the detective has seen that real sheet. Repeated for every sheet and all 40 texts.
- **Score:** how often the detective is right. 50% = cannot tell. 100% = always. Lower is better for a fake. Average of four matches.
- **Hard version:** the detective studies 20 texts of the program, not one, and is examined on the other 20.
- **Controls:** the other real half in place of the fake, and real sheets dealt at random into two camps (both near 50%); shuffled words and letter chain (well above).
- **Second detective** of another make (boosted small trees) on 8 texts, to see whether the order depends on the learner.

## Is the order settled?
- Checklist: 2,000 redraws of tests inside each kind, of texts, and of judged sheets (8 of 12 or 2 of 3, 6 and 3 draws).
- Detective: 2,000 redraws of sheets and texts.
- A place counts as settled only if it holds in 95% of the redraws. Judges are not merged into one number.

## What every fake gets wrong
For every test of every list, and every match: a habit is listed if ALL ranked programs miss it by 2 or more error widths, all on the same side, in at least 3 of 4 matches, while the real other half stays within 2. Then the same question to the detective: which features point the same way for all ranked programs. "Every fake" means these 11, not all fakes that could be made.
Texts of shuffled words are included in the 11, so I also list habits that only the shuffled words get right.

## What this cannot show
A good fake shows that habits can be imitated. It does not show that the book is meaningless. Most programs here, ours too, were designed by people who had seen the whole book. Checklist and detective share the same two groups of pages.
