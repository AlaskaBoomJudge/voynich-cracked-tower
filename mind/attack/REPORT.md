# Attack on "How does Jackdaw think?"
2026-12-25, second agent (Claude Opus 5.6). **Verdict: holds with limits.** The measurements repeat. Several explanations attached to them do not.

**In short.** Jackdaw guesses mostly from the current word and line. Earlier lines help by about 0.08 bits per sign, not 0.14. It is told where paragraphs begin, by a mark in its input; it keeps that mark in mind. Its "line" and "page" heads were built that way. It barely copies, but neither did the same design when a third of its text really was copied, so this says nothing about the manuscript.

## 1. How far back it looks: order holds, sizes change
Putting shutters on a finished model is unfair to it. I trained new models that had the short view from the start (sheet groups 0 and 3, one seed). For "last sign only" I used plain pair counts.

| It may see | Shutters | Fair test |
|---|---:|---:|
| last sign | 2.43 | 2.29 |
| word so far | 2.14 | 2.06 |
| line so far | 1.99 | 1.93 |
| earlier lines too | 1.85 | 1.85 |

- Earlier lines are worth 0.07 (group 0) and 0.09 (group 3), against 0.15 and 0.14 with shutters. Four full-view copies of group 0 differ by only 0.01.
- The published 2.49, 2.21, 2.05, 1.91 are averages over all 8 groups, so compare the steps, not the levels.

## 2. The 12 heads: grouping was built in, and h0.1 is for line ends
- Each head has a fixed fade with distance. That fade alone, with no learning, gives nearly the same shares. In 11 of 12 heads training moved at most 6% of the attention.
- The exception is h0.1 (15% moved). It puts 29% of its attention on the mark that opens the current line; the fade alone would give 2%.
- Without h0.1, guesses get worse by 0.82 bits at line and paragraph ends, but only 0.008 at ordinary spaces. The original test lumped these together as "word ends".
- "Near and line heads matter most" holds for single knock-outs. Layers 2 and 3 have page heads that match some line heads.

## 3. What it knows about layout: true, but it is told, and the guessing line is wrong
Every paragraph ends with its own sign, `=`, and an ordinary line with another. So the start of each first line is marked in the input (738 of 740 cases; the other 2 open a page).

| Reader's score, each class counted equally | First line of paragraph | Word number in line |
|---|---:|---:|
| Pure guessing | 50% | 10% |
| **Untrained** network, Voynich | 74 to 82% | 24 to 28% |
| Jackdaw, 8 main copies | 96% | 34% |
| Jackdaw, the 2 copies in the picture | 99% | 38% |
| Main copies, `=` hidden | 71% | 35% |
| Main copies, p and f hidden | 96% | 34% |
| Main copies, both hidden | 68% | 35% |
| Untrained network, Latin | 62 to 77% | 23 to 25% |
| Monedula (Latin) | 51% | 12% |
| Latin with a planted first-line habit | 93% | 21% |

- No leak through shared pages: the reader is tested on other sheets. p and f are not the source. The `=` mark is.
- Word number: good only for the first word (92%) and the tenth or later (77%); 14 to 27% for the third to ninth.
- Latin: the untrained network still carries the layout. Training made Monedula drop it, as expected when it is useless. When I planted a habit (half of all t written k in first lines), the Latin model kept track (93%). So the contrast is real: **layout helps to predict Voynich spelling and not this Latin.** The Latin was poured in without regard to lines, so this is not a comparison with a real book's own layout.
- Style A or B: "often" is fair, but uneven: 66 to 92% in the main copies, few sheets each.

## 4. Copying: a limit of the model, not a fact about the text
How much easier the same words are than other words of the page:

| Judged words, words in between | Jackdaw | Monedula |
|---|---:|---:|
| 5, none | 9.0% | |
| 10, none | 6.9% | 1.0% |
| 30, none | 1.6% | 0.2% |
| 10, 20 | 1.5% | 0.2% |
| 10, 40 | 0.7% | |

- The 2% repeats, but it belongs to 30-word passages. Shorter and closer repeats help more. Shuffling the repeated words gives most of the same help, so it is a fading taste for recent words, not copying in order. A larger Latin model does little better (3.4% at 10 words).
- **Practice text with a known answer:** I rewrote the Voynich so 36% of its words sit in passages said again 10 to 40 words later. The same design, trained on it, did not learn to copy: 1.94 bits on the copies, 1.92 on the rest. On 30-word repeats it gained 2.2%. A milder practice text (23% single words copied from the lines above) gave the same answer.
- One seed and one sheet group each, with the usual early stop. Longer training or another design might learn it.
- Counting the text directly: three words in a row return on the same page only 14 times in 35,069 words (Latin 270). Long exact copying is rare in the book. That comes from counting, not from Jackdaw.

## 5. Which signs gain from earlier lines: the list mostly fails
Fair test, groups 0 and 3, range over pages:
- **Holds:** line ends +0.87 [0.64, 1.13] and paragraph ends +0.77. Jackdaw sees how long earlier lines were. m +0.31 [0.02, 0.67]; d +0.10 [0.02, 0.17].
- **Not supported:** ckh -0.05, cth +0.08, sh +0.05; all ranges include zero.
- **Missed:** e, +0.28 [0.19, 0.33], is 38% of the whole gain. Line and paragraph ends are 23%.
- **"Hurts p and f" fails:** p -0.08 [-0.25, 0.06], f +0.26 [-0.01, 0.48].

## The picture
Clear and readable; bars start at zero. Fix before showing it:
1. Part 4: the black line should be the untrained network (about 78% and 26%), or say so. "Without being told" is wrong for first lines. The score is an average over classes, from the best of three layers.
2. Parts 1 to 3 and part 4 use different copies of Jackdaw. Say so, or use the 8 main copies (96% and 34%).
3. Part 2: use the fair numbers.
4. Part 3: say that the near, line and page ranges were built in. Name h0.1 the line-end eye.
5. Part 1 skips the line's first word, where it did badly (3 of 8 first guesses right, against 10 of 18 shown).

## What follows for the manuscript itself
Only this: spelling is tied to the layout, to first lines and line edges above all. That was known from counting. The rest describes the model.

### Clue to test by plain counting: runs of t
Lines rich in t stand next to lines rich in t **inside the same paragraph**. Body lines only, last word of each line left out, 2,000 shuffles of lines inside the paragraph:
- t: link +0.10, z 4.1, p .0005 (the smallest possible). k: +0.03, z 1.2.
- Both halves of the sheets (z 3.5 and 2.3), both styles (2.9 and 3.1), scribes 1 and 2 (3.2 and 3.6), not scribe 3 (0.3). The IT2a reading gives z 3.7, but it reads the same pages.
- Gone two lines away (+0.01). Not caused by words shared by the two lines (z 4.2) or first words (z 4.5).
- In words: 16.1% of words have t after a t-rich line, 12.4% after a t-poor one; shuffled 14.9 and 13.6%.
- **Caution:** t was picked after looking at about 20 signs, and Latin t and d show a weaker link (z 2.1 and 2.3). It may be vocabulary. Next: fix the rule now, then compare with several real books in their own lines and with the copying programs, and ask whether t sits below t.

## Three changes most likely to help Jackdaw
Untested judgments. The first two overlap with ideas already on the list. Tune on learning pages only, and use new sheets for the next match.
1. **Tell it the layout at every sign:** first line or not, line number, word number, words left. It now knows the word number only 34% of the time and spends its best line head on finding line ends.
2. **Give it a copying part:** a direct view of the words in the last three lines, with a learned chance of reusing or slightly changing one. It could not learn this alone, and neighboring lines do share words (995 against 875 when lines are shuffled within the page).
3. **Plan the page first:** pick style, scribe, picture kind and the page's favorite words, and feed that in throughout. Then write several versions of each line and keep the one whose likeness to its neighbors matches the learning pages.

## Not done
Fair short views cover 2 of 8 groups. I stopped my remaining queue: models told the page kind, groups 5, and a line-only model for the mild copying text. So how much of the earlier-line gain is just page style stays open.

Files: `view.py` and `queue.sh` (training), `views.txt`, `last_sign.txt`, `heads.txt`, `probes.txt`, `copytest.txt`, `practice.txt`, `pairs.txt`, `text.txt`, `text2.txt`, `trun.txt`, `trun_it.txt`; each has a script of nearly the same name.
