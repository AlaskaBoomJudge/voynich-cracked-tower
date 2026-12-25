# Battle of the fakes, round one: nobody is near the book, and the order is not settled
2026-12-25, Claude Opus 5.6. **Attacked: holds with limits, see the box.** Rules, written first: [PROTOCOL.md](PROTOCOL.md). All numbers: [report.txt](report.txt).

![board](round1.png)

> **CHECKED by a second agent: holds with limits. This box replaces the text below where they differ.** Details: [attack/REPORT.md](attack/REPORT.md)
>
> In our own first test, using only fakes we already had, our drift and echo wheels scored 67 of 100 and Markelov's program 58. The real book's other half got 96. The wheels also came out ahead on another reading and on other pages. But most of the tests are ours, our wheels learn from more real text, and on Markelov's own measures he wins. Without five tests that suit our wheels, it is about level on these pages. So we cannot say who has the best fake, and the best-known outside rivals have not been tested.
>
> - **The scores repeat (drift and echo 67, big wheel 62, Markelov 58, real half 96)**: Holds. Fresh texts with new seeds: drift 67.0, echo 66.3, big wheel 62.0, Markelov 59.2. On the IT2a reading: 67.0, 66.7, 62.3, 58.3.
> - **No contestant saw the judged words**: Holds. With the same layout filled with dummy words and the same seed, all eight programs wrote identical text (checked in A1 and B2). Learning and judged halves share no sheet or page. One tiny leak in A2 favors Markelov, not us.
> - **Drift wheel ahead of Markelov is just past the mark for 'not a tie' (95.5% against 95%)**: Fails as worded. Fresh texts give 91.6%, below the battle's own mark. IT2a gives 95.3%. If the kinds of test are redrawn too, it is 82%. It should be called a likely lead, not a settled one.
> - **The wheels lead on other pages too**: Holds, with limits. Drift scored above Markelov in all 15 matches I ran: 4 repeats, 4 on IT2a, 5 random deals of the sheets, 2 on scribe 2's pages (73 to 60 on average there). Echo lost one random deal, 61 to 64. The two star list deals are unfair to Markelov because his settings were fitted with another word sheet. The scribe 2 pages had been used to pick the tests.
> - **The order depends on the choice of tests**: Holds, and it is the main weakness. Without the five sign-table tests Markelov is level or slightly ahead on the battle's pages (69 to 67 with fresh texts), but still behind on scribe 2's pages (69 to 75). On his own 12 measures he wins 84 to 72. With random weights for the seven kinds, drift beats him in 85% of tries. Dropping any single test never flips the order.
> - **The comparison is fair to Markelov**: Partly. 22 of 34 tests are ours, we entered four wheels, and our wheels learn from all sheets while his words come from one. A wheel that learns from one sheet gets only 42, but his settings were tuned on more sheets, so that match is not equal either. His sign-table failures are real: they remain when he gets all learning sheets as word memory. The word sheet he was given is his best or nearly his best.
> - **The big wheel (62) beats Markelov (58)**: Not settled. It is ahead in only 68 to 75% of redraws on the battle's pages.
> - **The copying check catches cheaters**: Fails for smarter cheats. Real pages with one sign changed in every fourth word score 89.5 and pass with 0.0% copied runs. Lines pasted from three-word snippets score 60.5 and also pass. The slack count the battle already prints would catch both (100%, and 9.5 to 16%, against 5 to 7% for real pages), but it is not used to disqualify. No ranked contestant is guilty: 1 to 7% on that count.
> - **CONTESTANTS.md: skribe 73 of 88 unseen, real against real 78 of 88**: Right. Both numbers are in the skribe's public results table. Its front page still says 75.
> - **CONTESTANTS.md: E3 33 of 40, swapped 28; unfitted 28 and 24 of 31**: Right, with a note. All four are in its public report. The 33 is for learning on even sheets; our A1 direction is the one with 28.
> - **CONTESTANTS.md: syllable generator, word-pair rate 0.28 and 4.29% swapped error**: Mostly right. 0.28 and 140 merges are in the public settings file, 4.29% is on the front page. I could not confirm that the stored pairs are real Voynich words, or that the author admits looking at the test half.
> - **CONTESTANTS.md: Remote Fox's gen_e and Markelov's 19 of 19**: Right. The gen_e file's own notes give the shortened alphabet, Currier B and 25 to 30 of 36. Markelov's page gives 19 of 19 on 12 unseen sheets. His 361 starting words are not stated there; I counted them on disk.


## Short answer
- **On this scoreboard our drift wheel and echo wheel share first place** (67 of 100 each). The real book's other half gets 96, shuffled real words 43.
- **Markelov's copying program gets 58.** The drift wheel is ahead of it in all four matches, but only just past my mark for "not a tie" (95.5% against 95%). The echo wheel misses that mark (94%).
- **That order depends on which tests are used.** Five tests ask exactly which signs stand where. Leave them out and Markelov draws level (67, 67, 66). On his own measures alone he wins clearly (84 against 72). On all other measures he gets 43 against our 67 and 64.
- **He learns from much less.** His words come from one real sheet. A big wheel that learns from one sheet gets only 42.
- The strongest programs on the list (the skribe, E3) have not fought yet. They need downloads.

## The board
Average of four matches on sheets the programs had not seen: plant pages (style A) and star list (style B), each half in turn. 40 texts per program and match. 34 tests in seven kinds, each kind counting the same.

| Fake | Score | Style A | Style B | Tests passed, of 34 | Best at | Worst at |
|---|---:|---:|---:|---:|---|---|
| *Real book, other half* | *96* | *97* | *95* | *33.0* | | |
| 1= Drift wheel (ours) | 67 | 70 | 64 | 22.5 | stock of words 97 | paragraph tops 0 |
| 1= Echo wheel (ours) | 67 | 71 | 62 | 22.0 | sign chains 92 | paragraph tops 0 |
| 3 Big wheel (ours) | 62 | 64 | 60 | 21.5 | stock of words 98 | paragraph tops 0 |
| 4 Sign stream (ours) | 61 | 63 | 59 | 20.8 | sign chains 94 | paragraph tops 0 |
| 5 Markelov | 58 | 62 | 54 | 18.1 | page to page 95 | paragraph tops 30, joins 40 |
| 6 Markelov, repaired by us | 55 | 62 | 49 | 17.4 | close words alike 71 | joins 42 |
| 7 Letter chain | 54 | 56 | 53 | 17.9 | stock of words 86 | paragraph tops 0 |
| 8 Shuffled real words | 43 | 46 | 40 | 14.6 | sign chains 96 (they are real words) | paragraph tops 0, joins 19 |

Neighbors in places 3 to 7 cannot be told apart.

**Finished texts, five kinds only, not to be compared with the scores above:** self-citation text (Rozanova and Temerev's remake, not Timm's own program) 46, Naibbe cipher 39. On the same five kinds the wheels get 78 to 80, Markelov 56, shuffled words 53. The Naibbe text carries a real Latin message and was not built to win this.

## What each side has that the other lacks
- **Our wheels know which signs go together,** inside words and across spaces. Markelov's joins have about the right strength on three of four matches, but the wrong signs meet (10 to 22 error widths off).
- **Markelov's sheets and pages have their own taste, like the book.** The big wheel writes every page alike (34 of 100). A random taste per page (drift) or rewriting recent words (echo) closes most of that gap. This is why those two beat the big wheel.
- **Paragraph tops are our blind spot:** all our wheels score 0, because they have no paragraph rule. Markelov puts p and f first by a hand-made rule, but not along the rest of the top line, and he leaves out the other signs that open paragraphs.
- **Close words alike:** nobody gets it right. The echo wheel is closest among ours, at the price of too few one-off words.
- **Our repairs do not travel.** They help Markelov's program a little in the match they were tuned for (64 against 63) and hurt it elsewhere. With the new settings of the swapped matches, pages become far too self-alike. Our fault, not his.

## Copying check
- No contestant copies: in the four texts checked per match, runs of four real words in a row make up 0.0% of the words. Real unseen pages have next to none either.
- Both cheaters are caught. The photocopier would have scored 93 and the line thief 79; 96 to 100% of their words sit in copied runs.
- Words that exist on the learning sheets: unseen real pages 70 to 75%, wheels 72 to 80%, Markelov 57 to 67%, shuffled words 100%. Markelov starts from real words and changes nearly all of them.

## Human gibberish (reference only, no rank)
The 38 volunteers of Gaskell and Bowern (2022) make the next line resemble the last about as much as the book does (8.6% above far lines; book 8.7 and 7.0). Words 2 to 5 apart are less alike than in the book (2.5% against 5.9 and 7.8). They did not write in Voynich signs, so other kinds cannot be judged. People do by habit what most programs here miss.

## How fair was it?
**In our favor**
- Our wheels were designed by people looking at the whole book, judged pages included.
- We entered four of our own. The best of four has a luckier draw than one.
- 22 of the 34 tests come from this project, 12 are his. Five tests compare tables that our wheels learn directly.
- Markelov's settings for three of the four matches come from our searches, not his. In the two swapped matches the search was at most a sixth of his. In A1, with his published settings, he got 63 against 73 and 70.

**In his favor**
- He was the only one with a paragraph rule, and paragraph tops count as much as any other kind.
- His settings were tuned on many of the measures used here.

**Even for all:** same learning sheets, same judged sheets, same line lengths and paragraph places, same text file format (checked: nothing lost on the way). Tests were picked by a fixed rule on scribe 2's pages, which are not in the battle. But I already knew from earlier work how some contestants do on many of these tests.

## Limits
- One reading of the pages (ZL), two groups of pages, 24 and 6 sheets. Star list error widths rest on three sheets a side and are rough.
- The two directions of a match use the same sheets, so four matches are not four independent proofs.
- The tie check redraws tests, not pages. Many tests overlap, so real doubt is larger.
- The real other half passes the five table tests by construction.
- The drift wheel does not repeat exactly from run to run (known). Averages of 40 texts hide that.
- The checks "without these tests" were added after I saw scores.
- **A good fake shows that habits can be imitated. It does not show that the book is meaningless.**

## Next
1. A cheap gain for us: a paragraph rule. Then drift and echo in one wheel. Both must be judged as new entries, since we now know the tests.
2. Bring in the skribe and E3 (needs the owner's yes for the downloads listed in [CONTESTANTS.md](CONTESTANTS.md)).
3. Have someone attack this board, first of all the choice of tests.

## Files
[README.txt](README.txt): how to add a contestant with one text file. give/ holds what a new program may see. texts/ holds one sample per program and match. kit.py, pilot.py, ring.py, report.py, picture.py, fit_swap.py, human.py; results.json, tests.json, pilot.txt.
Markelov's program: github.com/amarcus/voynich, MIT, used unedited. Naibbe text: Michael Greshko.
