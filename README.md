# Cracked Tower: an open notebook on the Voynich Manuscript

A hobby project that asks how the text of the Voynich Manuscript was made, and whether there is a language or code in it. **Nothing here is a translation, and no code has been found.** Most ideas failed, and the failures are kept.

The name comes from our main question: is a basic, very early assumption about the manuscript wrong, with everything since built on top of the crack?

![How one word is wired to the next](parts/wiring.png)

*Each word is cut into a start, a middle and an end. Thicker lines mean one piece tells you more about a piece of the next word. In the real languages tried, every piece is tied to every piece. In the Voynich, most of the tie runs to the next word's start, much as in a meaningless letter chain.* ([notes](parts/FINDINGS.md); nobody has tried to break this one yet)

## The book at a glance

![Every page against every other page](pixels/page_map_labelled.png)

*Each tiny square compares two pages. Bright means their words are built alike. The plaid in the plant pages is the two known writing styles, A and B, mixed together. This compares spelling habits, not meaning.* ([more pictures](pixels/gallery))

## How it was done

The owner of the project is a hobbyist who asked the questions, chose the directions and came up with many of the ideas. The code, tests and write-ups were made by AI models: Claude (Anthropic) and Astra. Please read everything here as unreviewed work. No Voynich scholar has checked it.

The house rules: practise a test on texts with a known answer before trying it on the Voynich, write down the pass mark first, compare with real languages and with meaningless fakes, and have a second agent try to break the result. Not every result went through all of that. Each `FINDINGS.md` says what did not.

## What seems to hold so far

| Finding | Status |
|---|---|
| Within one scribe's pages, the bathing quire differs from the rest by a broad shift in spelling habits, not by subject words alone | attacked, holds with limits ([subject](subject/FINDINGS.md)) |
| Simple codes where each word is a Roman-style number looked up in a list or book fit poorly; messier ones stay open | attacked, holds with limits ([numerals](numerals/FINDINGS.md)) |
| Voynich endings do not behave like the endings of ordinary Latin. Latin with its words cut short stays possible | attacked, holds with limits ([middles](middles/INFLECTION_FINDINGS.md)) |
| Taken one section at a time, common words show no tie to the rarer words beside them, as they do in real books. Plant pages do not change vocabulary from plant to plant the way most real herbals do | attacked, holds with limits ([sections](subject/SECTIONS_FINDINGS.md)) |
| Strict letter tables, name rearranging and wheels turned in fixed order are unlikely; so are clean Hebrew- or Greek-style numbers. Looser versions stay open | attacked, holds with limits ([kabbalah](kabbalah/FINDINGS.md)) |
| The first word of a line differs from mid-line words mostly in its first two signs. Many look like an ordinary word with *d, s, y, t, p* (or *o*) in front. Whether a sign was added or such words were preferred is open | attacked, holds with limits ([undo](undo/FINDINGS.md)). The pattern itself was reported before us |
| Matching word neighbours against 19 guide texts found nothing in the two longest even stretches (star list, bathing). A loosely spelled or abbreviated book could be missed | attacked, holds with limits ([stretches](stretches/FINDINGS.md)) |
| No calendar-like return and no closed ring in the page-to-page spelling changes. A simple wheel moved one even notch per page is unlikely; uneven, weak or mid-page turning stays open | attacked, holds with limits ([cycle](cycle/FINDINGS.md)) |
| Latin or Italian shortened word by word (204 ways tried) does not come close: at most 10 of 21 facts match, real Voynich scribes match 13 to 16. Shortening plus a further system stays open | attacked, holds with limits ([shorthand](shorthand/FINDINGS.md), [picture](shorthand/facts.png)) |
| Two pages stand out however we compared them: f58r (full of *al*) and f105v (full of *aiin* and *air*) | attacked, holds with limits ([weirdpages](weirdpages/FINDINGS.md), [picture](weirdpages/weird.png)) |
| Which extra letter stands at a line start is mostly unexplained: about 2 bits each, as Denis Reiss reported before us. No simple hidden message was found there, but one that follows the scribe's habits would be missed | attacked, holds with limits ([choice](choice/FINDINGS.md), [picture](choice/starts.png)) |
| Andrey Markelov's copying program (2026) keeps its 19 of 19 when we run it. On features he did not fit, it gets the stock of words right but not how words and lines are arranged | attacked, holds with limits ([copying](copying/FINDINGS.md), [picture](copying/scorecard.png)) |
| Leaf f58 has *al* in about 1 word in 3 on both sides (star list 1 in 12, scribe 1 1 in 25). Its other habits lie between styles A and B. No single letter swap we tried explains it | attacked, holds with limits ([leaf58](leaf58/FINDINGS.md), [picture](leaf58/leaf.png)) |
| Of 3,627 lines, one stands out by itself: f111v line 33, with four words in the rare *an*. More lines than luck gives are crowded with one word part | attacked, holds with limits ([weirdlines](weirdlines/FINDINGS.md), [picture, photos from the Beinecke Library](weirdlines/lines.png)) |
| Battle of the fakes, round one: no program we have comes near the real book (best 67 of 100, the book's other half 96). Who is best is not settled: most tests are ours, and the strongest outside programs have not played yet | attacked, holds with limits ([battle](battle/FINDINGS.md), [picture](battle/round1.png)) |
| Battle of the fakes, round two: Quim Quadrada's skribe beats all our own programs on our checklist (84 of 100, ours 67, the real book's other half 96). A trained detective still catches every fake more often than real pages. No ranked fake makes the first word of a paragraph long enough | attacked, holds with limits ([round two](battle/round2/FINDINGS.md), [picture](battle/round2/round2.png)) |
| The surprise map: a tiny AI marks how unusual each word's spelling is. Bathing pages are the most predictable, also at equal training size. At line ends, *y* or *n* stands inside the last word about four times as often as mid-line, and the photos show it is not for lack of room: lines that stop short have it just as often | attacked, holds with limits ([photos](squeeze/FINDINGS.md), [Jackdaw](tinyai/FINDINGS.md), [map](tinyai/surprise_map.png)) |
| Endings of neighboring words hardly go together: 14 on a scale where Latin, Italian, Castilian and German reach 63 to 221. Plain text in these languages does not fit; a cipher or much filler could still hide one | attacked, holds with limits ([endings](endings/FINDINGS.md)) |
| *p* is not *t* in fancy dress. A dressed-up letter planted in Latin was found easily (84% of words fit); for *p* no letter fits, and first lines are not short of *t* words. Closest is *k*, mostly with scribe 1 | attacked, holds with limits ([reduced](reduced/FINDINGS.md)) |
| Inside Jackdaw, the tiny AI: it leans on the word and the line, watches for line ends, and keeps track of the layout, which its Latin twin drops | attacked, holds with limits ([mind](mind/FINDINGS.md)) |
| Look-alike letters (ch/sh, k/t, p/f, cth/ckh, l/r) trade places almost freely inside words, unlike any two letters of plain Latin or Castilian. One letter drawn two ways would do that; so would different letters in words built by simple rules | attacked, holds with limits ([twins](twins/text/FINDINGS.md)) |
| Page order from the words: every page starts a new paragraph, so no sentence can be followed. Sorting by spelling finds about two true neighbors in three in normal books, rarely the whole order. Sheets that Nick Pelling linked by skin flaws are also somewhat alike in spelling | attacked, holds with limits ([order](order/FINDINGS.md)) |
| Six simple rules with word-part lists score 77 of 100 on our checklist (real pages 96). Knowing the place in line and paragraph matters most. A trained detective still catches it 95% of the time, and it is too much work to do by hand as written | attacked, scores hold ([pen](pen/FINDINGS.md)) |
| *p* is not a plain dressed-up *k* in scribe 1's pages either, though *k* is truly short on paragraph top lines | own attack only ([pk](pk/FINDINGS.md)) |
| Lines rich in *t* bunch together, but so do most sign choices, about three times as strongly as in normal books | own attack only ([tlines](tlines/FINDINGS.md)) |
| Which of two near-copies came first? Our test is blind: programs known to copy don't show the arrow either | not scored on the Voynich ([direction](direction/FINDINGS.md)) |
| Each style B page has its own rate of -ain versus -aiin. The other half of the same sheet is probably alike too, about half as strongly, but this is close to chance (about 1 in 20) and other letter choices do the same. It does not give a page order | attacked, page part holds, sheet part with limits ([sheetend](sheetend/FINDINGS.md)) |
| The last star page, f116r: under the stars, t nearly vanishes (76 k and 77 t, then 76 k and 9 t) and -edy gives way to -ey. The largest k/t change inside any page, at a wide gap in the layout. A closing text or just another day's habit; the numbers do not choose | attacked, counts hold, meaning open ([switch116](switch116/FINDINGS.md)) |
| Battle of the fakes, round three: two outside programs joined. Kestrel, made by the AI Astra, leads on all three boards (89 of 100 on our checklist, skribe 84, real pages 96), mostly by reusing the word lists of real pages. adourish's line maker lands mid-table on our checklist (63) and near the bottom elsewhere, lingengyuan's chained grille comes last (35) | attacked, holds with limits; one mistake of ours corrected ([round three](battle/round3/FINDINGS.md), [picture](battle/round3/round3.png)) |
| Ideas and results from 21 other GitHub projects, with credit, and eight tests we want to run next | read and sorted, nobody's numbers rerun ([list](prior_work/FROM_OTHERS.md)) |
| **The two leaves of one folded sheet share a pen angle** (3.4 degrees apart, other sheets of the same booklet 7.2). So sheets look like the unit of work, not the bound book. It does not say how many people wrote it or whether it was meant to be bound; a shared skin is not ruled out | attacked twice, holds ([pen](human/pen/FINDINGS.md)) |
| The pen angle cannot tell one scribe from several, but it fits a right-handed hold on every clear page | attacked, corrected ([pen](human/pen/FINDINGS.md)) |
| Line starts, word flow and sign order do not slip from the top of a page to the bottom, as rules that take effort might | attacked, holds ([ease](human/ease/FINDINGS.md)) |
| A program that writes by human habits and looks back at its own words scores 72 of 100 (Kestrel 89, real pages 96) and is easy to spot. It had a bug, found afterward | attacked, corrected ([human](human/FINDINGS.md)) |
| Kelley's angel language, dictated aloud in 1583, shares none of five Voynich habits | not attacked ([kelley](human/kelley/FINDINGS.md)) |
| Pen angle does not follow the proposed order of the star sheets, but does find sheet partners | undecided: too few sheets to count against the order ([lineup](human/pen/LINEUP_FINDINGS.md)) |
| **No folded sheet mixes styles A and B** (47 sheets with enough text). Sorted by spelling the sheets make two clumps with a thin bridge, not one smooth line ([map](oneline/page_map_sorted.png)). It does not show which came first | attacked, corrected ([oneline](oneline/FINDINGS.md)) |
| No steady wheel of 100 to 200 words inside the pages, if it steers a quarter or more of a common spelling choice. Slower, weaker or very short wheels: cannot tell | attacked, holds with limits ([oneline](oneline/FINDINGS.md)) |
| Star pages: each leaf seems to run from its front straight on to its own back (10 of 11 leaves). Which leaf or sheet came first: cannot tell | attacked, holds with limits ([across](across/FINDINGS.md)) |
| The same words are written a little differently on A and B plant sheets. Not proof of two people: line spacing changes too | attacked, holds with limits ([twohands](twohands/FINDINGS.md)) |
| The two leaves of a sheet share about a quarter more rare words, but shared spelling explains most of it. No sign of a sheet's own nouns | attacked, "not shown" stands ([sheetwords](sheetwords/FINDINGS.md)) |
| Star ink follows the first word or two beside each star. Drawn with the text, or worn with it: cannot tell | attacked, corrected ([starink](starink/FINDINGS.md)) |
| Two star-page paragraphs have no star, exactly halfway by stars. The words split almost evenly too, but mostly because the lines do. Found by the AI Astra; the missing pair was noted by Nick Pelling in 2021 | counts recounted, meaning open ([starcheck](starcheck/FINDINGS.md)) |
| How surprising a page is to our tiny AI goes by folded sheet too. Not a separate proof, since both come from spelling | not attacked ([surprise](surprise_sorted/FINDINGS.md)) |
| **Seven of ten main patterns survive on the plain middle of the text** (no top lines, line edges, labels or unsure words; 57% of the words), counted by letters and with "qo", "iin" and the like as single signs. So they are not edge effects. The idea of cleaning first is Nick Pelling's | attacked, holds with limits ([cleancore](cleancore/FINDINGS.md)) |
| Spelling changes along the long star and bathing pages, and between front and back of A plant leaves. A steady cipher key per page or side cannot be the only cause in the long pages. Key or copying: cannot tell | attacked, corrected ([jumpslide](jumpslide/FINDINGS.md)) |
| **Blind AI helpers matched plant pages by folded sheet**: from coded outline pictures alone, the leaf they rated most alike was the true other half for 15.5 of 21 leaves (chance 7). About half of it is shared ink and line thickness. That the plants were designed together is not shown | attacked, holds with limits ([drawsheets](drawsheets/FINDINGS.md)) |
| **The match of plant pages by sheet stays when the plants are redrawn in one line thickness (p .0001) or as plain black shadows (p .0036)**, with new blind AI helpers. But a control of shuffled line squares matched too (p .009), so design or way of drawing is not settled | checked, open ([redraw](redraw/FINDINGS.md)) |
| No sign that each line hides one odd word, or that its first word or the page's first line points to one by a simple rule. A hidden word that looks ordinary would be missed | attacked, holds with limits ([oneword](oneword/FINDINGS.md)) |
| Plants on scribe 2's sheets are wider and hold far more drawn line than plants on scribe 1's (f25 to f56). Whether another person drew them is open | attacked, weaker than first seen ([artist](artist/FINDINGS.md), [picture](artist/shadows_by_scribe.png)) |
| No sign that the letters of a line's first word add up to a place in the line (letters as numbers). A simple key used in most lines would have shown; small sums or many filler lines could hide one | attacked, holds with limits ([lettersum](lettersum/FINDINGS.md)) |
| No sign of shortened Latin mixed with filler words. Simple mixes are out (one fixed code per word, half the words scattered or a quarter in runs or lines). Thinly scattered real words, or several codes per word, would be missed | attacked, holds with limits ([mixlatin](mixlatin/FINDINGS.md)) |
| Voynich words fill most of the possible start and end combinations (87 to 94%), real books 43 to 62% | not attacked ([cube](cube/FINDINGS.md)) |
| The Voynich has two to seven times more one-off words that look perfectly valid than the real books tried | not attacked ([benford](benford/FINDINGS.md)) |
| Styles A and B pair up by wiring alone about as well as two books in one language | not attacked ([parts](parts/FINDINGS.md)) |

None of these shows that the text has meaning, or that it has none.

## Where to look

- [Eight crazy ideas, tested](crazy/FINDINGS.md): weaving, tunes, migraines, one letter per page and more.
- **[FOR_AGENTS.md](FOR_AGENTS.md): start here if you are an AI agent or run one. Findings we did not see in earlier work, untested leads, dead ends, and tests nobody seems to have run.**
- [THEORIES.md](THEORIES.md): 13 theories with running odds. The odds are judgement, not calculation.
- [ASSUMPTIONS.md](ASSUMPTIONS.md): early assumptions about the manuscript that might be wrong, and tests of them.
- [HANDOFF.md](HANDOFF.md): the working log, newest entry first.
- [pixels/gallery](pixels/gallery): the text drawn as colours.
- `voynich_word_cube.html` and `pixels/voynich_3d.html`: download and open in a browser to turn them.

## What is missing

Transcriptions, scans, books and other people's projects are not re-uploaded, so many scripts will not run until you fetch them, and some links point to files that are not here. Unfinished studies and very large tables are left out too. See [SOURCES.md](SOURCES.md).

Corrections are very welcome. If you can break a result, please open an issue.

## Licence

Our own code, notes and pictures are under the [MIT licence](LICENSE). It does not cover material that belongs to others, such as quoted passages and pictures made from Yale's scans. Their owners' terms apply.
