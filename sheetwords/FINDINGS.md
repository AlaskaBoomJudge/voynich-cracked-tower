# Does a sheet have its own words?

> **CHECKED ([attack/REPORT.md](attack/REPORT.md)): "not shown" stands.**
> - Spelling explains **most** of the extra sharing (about 64 to 85%), not nearly all. Copying or a shared stock of word parts would look the same.
> - About half of the extra comes from three star sheets: 104/115, 105/114, 106/113.
> - "A book-sized effect is ruled out" is too strong: good evidence against it, if the sheets were written front, back, front, back.
2026-12-26, Claude Opus 5.6. The owner's idea. Rules: [PROTOCOL.md](PROTOCOL.md). Numbers: [run.txt](run.txt). List: [private_words.csv](private_words.csv).

**Answer: not shown. The two leaves of a sheet do share more rare words than leaves of different sheets, about 26% more. But mixing the beginnings and endings of each leaf's own words gives almost as much (22%). So shared spelling is enough to explain it. A book-sized effect is ruled out; a weak one is not. Nothing here points to meaning.**

| Question 1: rare words shared by the two leaves of a sheet (1.00 = same as other leaves) | Real | Rival a, sign chain | Rival b, mixed halves | Pass? |
|---|---:|---:|---:|---|
| Voynich, ZL | 1.26 | 1.04 (p .005) | 1.22 (**p .26**) | **No** |
| Voynich, IT2a | 1.28 | 1.04 (p .005) | 1.22 (**p .14**) | **No** |
| 18 real books, pamphlet order, mean | 1.52 | | | 18 of 18 |
| 18 real books, bound order, mean | 1.03 | | | 1 of 18 |

The leaves are not paired by chance (dealing them anew: p .0002 in both readings). The question is only what they share: words, or a way of spelling.

## What fails first
1. **Rival b.** It is a strong rival for this book: it rebuilds 15% of a leaf's rare words by accident, against 2% in real books. Voynich words are short and made of common halves.
2. **Beating rival a means little.** On 40 chain texts with no memory at all, rival a was beaten 55% of the time and the full rule gave 28% false passes. It should be about 5%.
3. **The number of private words is ordinary:** 116 in ZL. Rival a gives 105, rival b 173. "Private" = used 2 to 10 times, on both leaves of one sheet, at least half of its uses there.
4. **Clearly private words** (odds under 1 in 1,000): 8 in ZL; the rivals give 1.3 and 4.4 (p .11 against b). Real books in pamphlet order have 8 to 43.
5. By picture group, only the star pages in IT2a beat both rivals (p .015). In ZL they do not (p .08). Six groups were looked at, so this is not a finding.

## Can the questions tell books from fakes? (line drawn at 80%)
21 books against 32 fakes (29 programs or versions of programs, three Timm runs), smaller layout.

| Question | Pamphlet order | Bound order | May it speak? |
|---|---:|---:|---|
| 1, private words | 87% | 50% | Only if sheets were written like pamphlets |
| 2, stand-alone words | 60% | 55% | **No** |
| 2, near-copies not crowded | 49% | 49% | **No** |
| 3, travel together on the sheet | 83% | 48% | Only for pamphlets |
| 3, travel together on any leaf | 90% | 83% | On the small layout yes; on the full one 61%, with only three fakes |

- **The 87% flatters question 1.** Most fakes have no memory of the page or sheet. Against the five kinds that do (Timm's remake, a second self-copying text, Markelov, the skribe, pen-and-paper rules) it is 76%, below the line. Two of three Timm texts pass question 1 in pamphlet order. **Copying makes private words too, without meaning.**
- **Question 3 in the Voynich: no.** On the sheet p .30 (ZL) and .03 (IT2a); on any leaf p .99 and .82. Real books pass "any leaf" 83% of the time, in either order.
- **Question 2, shown but not usable:** 83% of the private words are one sign away from a common word, and so are 84% of other rare words like them. Near-copies crowd on the same sheet (1.45 times, p .0005), but they do so in 18 of 18 books as well.
- Swapping the letters changes nothing measured; 2 of 105 yes/no answers flipped from random draws. Loose spelling: still 18 of 18 in question 1.

## Could it have been seen?
Added after the result: the 18 books were rewritten word for word in Voynich words, in pamphlet order.

| Share of words left in place | Size | Seen |
|---|---:|---:|
| 100% | 1.87 | 18 of 18 |
| 50% | 1.17 | 67% |
| 30% | 1.08 | 17% |

So against a book-like word stock with subjects running through each pamphlet: good evidence. Against a weaker effect: **cannot tell.** These rewritten books have no spelling drift of their own, so the real power is somewhat lower. If the sheets were filled as a bound book, the test would see nothing even with real words.

## The 30 clearest, for a person to look at
In [private_words.csv](private_words.csv) and at the end of run.txt, with pages, counts and nearest common word. The odds given there are for one word at a time; with thousands of rare words some low ones are expected.
- **A lone *g*** is first: seven times on sheet f18+f23, three times elsewhere. Five of the seven stand at the end of a line. That looks like a pen habit, not a noun.
- Next: *qodain* (f104, f115), *otcham* (f3, f6), *qodal* (f52, f53), *chokchol* (f49, f56). 27 of the 30 are one sign from a common word.
- 88 of the 116 are private in IT2a too.

## Deviations and choices
- **Two layouts.** The full one has 31,190 words, 44 sheets, 6 groups. The program fakes exist only for A-plants and stars, so they are judged on a smaller one (18,866 words), with sheets compared only inside the half each fake was written in. First tries without that split made a plain letter chain look as if it had private words. The Voynich gives the same answer there (ZL p .43, IT2a p .21 against b).
- Left out: f58, f85+f86 and f94+f95, because they have no second leaf or no partner sheet of the same kind.
- Books: Castilian, Italian, Latin, German, Old Turkish. "Timm" is self-copying text from Rozanova and Temerev (three runs). Timm's own finished text on disk is too short for either layout. Fakes: battle rounds 1 to 3 and Kestrel. Naibbe texts and controls made of real words are shown, not counted.
- Kestrel, Markelov and the skribe learned from real Voynich pages, so they may carry some of its sheet habits.
- A third rival, a chain leaned to leaf and sheet, was added as a check: beaten in both readings (p .02 and .025), but it has the same false-alarm problem.
- Rival texts: 199 per text, so the smallest p is .005. Yes/no rules were fixed after a trial on five known texts and before the Voynich was run.
- Count: 226 known texts, 40 false-alarm texts, 4 Voynich runs, 54 power runs; 5 yes/no measures, 3 rivals. No correction for many looks; none would turn this into a pass.
