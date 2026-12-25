# Battle of the fakes, round two: the skribe wins the checklist, but the detective still spots every fake
2026-12-25, Claude Opus 5.6. **Attacked: holds with limits, see the box.** Rules, written first: [PROTOCOL.md](PROTOCOL.md). All numbers: [report2.txt](report2.txt), [wrong.txt](wrong.txt), [wrong2.txt](wrong2.txt).

![board](round2.png)

> **CHECKED by a second agent: holds with limits. This box replaces the text below where they differ.** Details: [attack/REPORT.md](attack/REPORT.md)
>
> Quim Quadrada's skribe has the best score on our 34-test checklist: 84 of 100, against 67 for our best wheels and 96 for the real book's other half. It also came first on fresh texts, another reading and other pages. Most of its lead comes from paragraph openings, which our wheels do not try to copy. On other people's tests and with a trained detective the top places are too close to call. The detective spotted the best fakes about 75 to 97% of the time, depending on the pages, and always more often than real pages. No program we ranked makes the first word of a paragraph long enough. This does not show that the book is meaningless.
>
> - **The skribe clearly wins the 34-test checklist (84 against 67, real half 96)**: Holds, but most of the lead is one kind of test. He is first in every set-up I ran: fresh texts 84 to 68, IT2a reading 84 to 69, two random deals of the sheets 82 to 66 and 80 to 61, scribe 2's bathing pages 76 to 71 (he loses one direction there). Paragraph tops give 13 of the 17 points, because our wheels have no paragraph rule. Without them it is 83 to 79, ahead in 90% of redraws, below the battle's own 95% mark. On scribe 2's pages the echo wheel then leads, 78 to 76.
> - **The detective picks out the real page at least 84% of the time against every fake**: Fails as worded. The battle's own second detective gives 80% for the skribe. On scribe 2's pages the first one gives 75%, on a random deal 80%. The numbers depend on which sheets are dealt: the real other half gets 40% in the battle, but 8%, 16% and 84% in my other set-ups. What does hold: inside each deal, every fake tested is caught more often than the real half, by 13 points or more.
> - **The top places with the detective are too close to call**: Holds. The battle's detective favors the drift wheel in two of my set-ups and the skribe in three. A detective I wrote anew favors drift on the battle's matches (85 against 91%). The battle's second one favors the skribe.
> - **The detective is fair: controls, page length, layout, rare signs**: Holds, with a loose yardstick. Hiding the same word places on both sides changes nothing (skribe 87%, drift 85%). Line and page shapes are identical by design, and the judged pages have no ? marks. But star list results rest on three sheets a side.
> - **On other people's tests there is no settled winner**: Holds. The order hangs on one weak list (SachekDenis), which gives shuffled real words 88 and the skribe 77. Without it the average places are drift 2.2, big wheel 2.6, skribe 2.7. I re-weighed the saved numbers; I did not run these lists on new texts.
> - **The outside programs ran as their authors meant**: Holds, near enough. Run the authors' way, scores barely move: E3 62 and 63 instead of 61 and 62, syllables 49 and 45 instead of 50 and 49, skribe with drawing gaps put back 84. The skribe's files are byte for byte the author's, but his own slot file is still missing. E3 and the syllable program learn from far less text than their authors used.
> - **No judged words leaked into any contestant**: Holds. From folders that hold only the learning file and a layout of x's, the ranked newcomers and E3 as published came out letter for letter the same (first two texts, all four matches). In all my matches every program, ours included, got dummy words instead of the judged ones, and scores did not drop.
> - **The skribe's settings had seen judged pages, effect unknown**: The effect is small. With his hand-set numbers changed at random by about 30%, a new set for every text, he still scores 82.
> - **The contest is not tilted toward our own programs**: Mostly holds. 22 of 34 tests and four of the 11 programs are ours, yet an outsider wins. The copying rule was softened after copy counts on learning sheets were known. By round one's stricter advice the skribe would be out in one match (9.0 against a limit of 8.6). My own count finds no real copying by him.
> - **The strict search came back empty, and 10 tests are passed by no program in all four matches**: Holds. My own recount gives 0 of 210 and the same 10 tests.
> - **No program makes a paragraph's first word long enough**: Holds, the strongest of the habits. My count: book 1.27 to 1.41 times inner words, all 11 fakes 0.99 to 1.23, and gen_e 0.96 to 0.98. Only 4 of 704 single fake texts reach the book, all from Markelov's program or our repaired version. It also shows on scribe 1's jar pages (1.32) and scribe 2's pages. Much of it is the added tall sign: without it the book falls to 1.09 to 1.20, and our wheels get 1.02 to 1.18.
> - **Below the top line, last words almost never have p**: Likely on the star list, fails on the plant pages. On plant pages it is only 2 of 508 and 3 of 534 words. In one plant match half of the skribe's texts are as low as the book.
> - **The second word of a line likes sh and avoids t (star list)**: Holds on the star list. sh: 17% against 4 to 11% in fakes, also on scribe 2's pages and scribe 1's jar pages. It fails on one half of the plant pages (9%, most fakes 10 to 12%). t: 5 and 7% against 12 to 20%, weaker on other pages.
> - **No program gets it right that the next line resembles the line above, or that words two apart look alike**: Holds for the 11 ranked, not for all programs. Bystroushaak's gen_e as published gets the next-line habit right on the star list, by the battle's measure and mine. Words two apart depend on the measure: gen_e passes mine and fails the battle's, and the skribe has 6 to 7% by mine, not 4%.
> - **The skribe has too few one-off words**: Holds. 61 to 63% of his different words, against 70 to 73% in the book.


## Short answer
- **Checklist (the 34 tests of round one): Quim Quadrada's skribe wins clearly, 84 of 100.** Our drift wheel gets 67, the real book's other half 96. The skribe came first in all 2,000 redraws.
- **Tests written by other people only: no settled winner.** Our big wheel (average place 2.2), drift wheel (2.7) and sign stream (3.6) lead the skribe (4.7), but the raw scores are 83, 83, 82 and 82.
- **Detective: a tie at the top.** It picks the real page 84% of the time against our drift wheel and 87% against the skribe. 50% would mean it cannot tell. A second detective, built another way, says the opposite: skribe 80%, drift wheel 89%.
- **So there is no single champion.** The skribe has the best case: first on one board, near the top on the others. It is also the only top program with rules for paragraph tops.
- **No fake passes for the book.** Even the best one is found out more than four times in five.

## The boards
Average of four matches on sheets no program had learned from. 40 texts per program and match.

| Fake | Checklist, 34 tests | Other people's tests, average place | Detective right |
|---|---:|---:|---:|
| *Real book, other half* | *96* | | *40%* |
| **Skribe** (Quadrada) | **84** | 4.7 | 87% |
| Drift wheel (ours) | 67 | 2.7 | **84%** |
| Echo wheel (ours) | 67 | 5.0 | 91% |
| Big wheel (ours) | 62 | **2.2** | 96% |
| Sign stream (ours) | 61 | 3.6 | 96% |
| E3 (Beyer) | 61 | 6.4 | 98% |
| Copying scribe (Markelov) | 58 | 9.9 | 99.7% |
| Copying scribe, repaired by us | 55 | 11.0 | 99.9% |
| Letter chain | 54 | 6.8 | 99% |
| Syllables (SachekDenis) | 50 | 8.4 | 99% |
| Shuffled real words | 43 | 7.9 | 98% |

**Is the order settled?**
- Checklist: only first place is. Drift and echo wheel cannot be told apart. Places 4 to 9 are loose.
- Other people's tests: the big wheel is first in 41% of redraws, the drift wheel in 41%, the stream in 15%. The big wheel is ahead of the skribe in 94%, just under our mark of 95%.
- Detective: the drift wheel is ahead of the skribe in 91%. Both are ahead of the big wheel, E3 and everything below.

**What makes the skribe better:** paragraph tops (92 of 100, where our wheels get 0) and pages with their own taste (93). Without the paragraph tests it still leads, 83 to 79. Its lead survives dropping any one of the seven kinds of test, and dropping the five sign-table tests.

## Side matches
- **gen_e by Bystroushaak ("Remote Fox"), star list, shortened alphabet:** second of twelve programs on the checklist, 70 refitted and 68 as published. The skribe gets 81, our echo wheel 64. The detective spots it 96 to 97% of the time. It is the only other program with good paragraph tops (78).
- **Finished texts, five kinds of test only:** self-citation remake 45, W10_FINAL (BIXXEZ) 41, Timm and Schinner's own sample 41, Naibbe cipher 39. The detective is right 100% of the time on all four. They were not made for these pages, so this is a hard match for them. W10 uses its signs in its own way; renaming them to fit did not help (39).

## What every fake still gets wrong
**The strict search came back empty.** I had asked for tests that all 11 programs miss by a wide margin, on the same side, in at least three matches. Of 210 tests there is none. Each habit on the lists is roughly met by at least one program.

I then looked at the detective's own clues and at tests nobody passes in all four matches. **These are leads found after the fact, not proven results.** They need a test on other pages, set up in advance.

| Habit of the real book | Book | All 11 fakes |
|---|---:|---:|
| **The first word of a paragraph is long.** Its length against inner words | 1.37 to 1.44 times | 1.00 to 1.23 times |
| Below a paragraph's top line, the last word almost never has a p. Plant pages | 0.4 and 0.6% | 0.7 to 3.3% |
| The same, star list | 0.3 and 1.6% | 2.8 to 5.9% |
| **The second word of a line likes to begin with sh.** Star list (inner words 8%) | 17 and 17% | 5 to 11% |
| The second word of a line avoids t. Star list (inner words 13 and 16%) | 5 and 7% | 13 to 19% |
| Words two apart in a line look alike, above chance. Star list | 10 and 13% | 0 to 4% |

- **The long first word is the strongest.** It holds against every program in every match. Scribe 2's pages, which were not in the battle, show it too (1.33 and 1.39 times). The usual idea is that an extra p or t is put in front of a normal word. One added sign may explain much of it, but the programs that do add a sign still fall short. That is worth a proper look.
- **The sh habit also shows on scribe 2's pages** (20% against 13% inside lines; 13% against 7%). On scribe 1's plant pages it is weak.
- The t habit is weaker on scribe 2's pages (10 against 13%, 7 against 10%).
- The p habit is mostly one we know: p lives in the top line. The skribe gets it right inside lines, but not at line ends.

**Nobody gets these right in all four matches, though some come close:**
- The next line resembles the line above: 7 to 9% above far lines. Skribe 2.5 to 7%. Our wheels 0 to 1%, except the echo wheel.
- How much spelling changes from page to page. The skribe changes too little, our drift wheel too much on the star list.
- Long words stand next to long words (0.10 on plant pages, 0.18 to 0.22 on the star list). Skribe right on the star list, too strong on the plant pages.
- How much the middles of neighboring words depend on each other.

**What the skribe still misses:** too few one-off words (62% of its different words, book 69 to 72%) and about half as many odd words (46 to 56 per 1,000, book 86 to 102).

## Copying check, tightened
- No ranked program is out. All four cheaters are caught, also the smudged photocopier and the snippet paster that slipped through in round one.
- The skribe gets a yellow card in one match (A2: 9.0% near-copied runs, real pages 6.6%). Most of that comes from liking short common words, not from copying the order, so by the rule it stays in.
- **The unranked "as published" version of the syllable generator is out** in A2 (8.8%). It stores real word pairs. Its ranked, refitted version is fine.

## Can the judges be trusted?
- **Detective against real pages:** 45% on plant pages and 34% on the star list, instead of 50%. With real sheets dealt at random many times it averages 52% and 46%, so there is no lasting tilt. But a single deal swings a lot, above all on the star list with three sheets a side (spread 32 points). Small gaps between programs mean little.
- It catches shuffled words (98%) and the letter chain (99%), as it should. A reprint of real pages gets 41%, like real pages. **So the detective cannot see copying.** The copying check must.
- **Do not use the "hard version" numbers** in report2.txt. There the detective studies 20 texts of a program. It then also spots reprinted real pages 86% of the time, so it learns "seen before", not "fake".
- Without any line or paragraph clues, the drift wheel is caught 80% and the skribe 87% of the time.
- The first two boards agree less with each other (0.74, where 1 is full agreement) than each does with the detective (0.82 and 0.87).

## How fair was it?
**To the skribe's benefit:** about 50 of its number settings were set by its author on pages that include judged ones. Size unknown. **Against it:** its list of allowed word shapes was missing from our download, so we rebuilt it. Without that list it scores about the same (83), so this matters little. Our files do not mark drawing gaps either.

**E3:** gets only word counts per line, while it was built for letter counts. That costs it a little. It learned from far less text than its author used.

**Syllable generator:** the refit is ours, on little text. It picked very short pieces. As published it does no better (49).

**Markelov:** his words come from one sheet, by his design. On his own 19 tests he is level with our drift wheel (83 each); the skribe gets 87. In round one he won on 12 of these tests, weighted by kind; here every test counts the same.

**Ours:** four of the 11 are our wheels, and they are alike. In a ranking by places they push others down. With one program per author the skribe is second (3.0), behind any one of our wheels (1.3 to 2.2). 22 of the 34 checklist tests are ours too, and the skribe beats us there anyway.

**The other people's lists** have weak spots. SachekDenis's list gives shuffled real words 88 of 100, as good as anyone, because it mostly looks at words, not at their order.

The other versions of each newcomer did not change the picture: skribe refitted 84 and 87%, E3 as published 62 and 96%. **E3 as published did slightly better on two boards than the ranked version,** but worse on other people's tests.

## Changes to the rules along the way
- One of Quadrada's tests divides by zero when a fake has no case of a habit. I let it say "no value" instead, which counts 0 points. His file is unchanged.
- One small helper file of Beyer's (a text reader, loaded but never used here) I read only after the run. It is harmless.
- Unranked rows on the checklist rest on 20 texts, not 40. Finished texts gave 1 to 10 texts per match.
- Added after scores were seen: the detective without line clues, one program per author, dropping kinds of tests, and the plain counts behind the table above.

## Limits
- Two groups of pages, 24 and 6 sheets. The two directions of a match use the same sheets.
- Most programs, ours too, were designed by people who had seen the whole book.
- The detective's clues come from about 12,000 features, so some will be luck. That is why I ask for all 11 programs and both halves to agree, and why they still need a fresh test.
- **A good fake shows that habits can be imitated. It does not show that the book is meaningless.**

## Next
1. Have someone attack this round.
2. Test the long first word and the sh habit on pages not used here, with rules written first.
3. Give our drift wheel a paragraph rule. That is its biggest hole.
4. Get the skribe's own missing file (needs the owner's yes).

## Files
store.py (rebuilds all texts into cache/, which was deleted to save space), authors.py (other people's tests), judge1.py, detective.py, judge2.py, sidematch.py, extra.py, report2.py, later.py, wrong.py, wrong2.py, picture2.py. Results: copying.txt, judge2.txt, finished.txt, short.txt, extra.txt, later.txt, pilot2.txt, board.json, judge*.pkl. Run from the main folder with PYTHONPATH="battle/round2;battle": store, judge1 copy, judge1 main, judge1 redraw, judge2 deals, judge2 main, judge2 rare, report2.

Programs: Quim Quadrada (github.com/quimqu/voynich-scribe, MIT), Sebastian Beyer (beyse/voynich, CC0), SachekDenis (voynich-fingerprint, MIT), Bystroushaak (lets_crack_voynich, MIT), Andrey Markelov (amarcus/voynich, MIT), BIXXEZ (voynich-analysis, MIT), Torsten Timm and Andreas Schinner (SelfCitationTextgenerator, MIT), Rozanova and Temerev (self-citation remake), Michael Greshko (Naibbe).
