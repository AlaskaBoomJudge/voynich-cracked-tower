# Do lines rich in t sit next to lines rich in t? Rules
2026-12-25, Claude Opus 5.6. Written before any computing in this folder. The clue itself was found earlier on the same text (mind/attack), so the book cannot give a fresh test of "is there anything"; the t/(t+k) form, the comparison with books and the breaking tests are new.

## Measure
**Link** of a choice x/y (main: plain t against plain k). Draw one x-or-y sign from each of two lines. For each sign take 1 or 0, minus the share of x on that page (own share for paragraph-top lines and for other lines). Average the product over all sign pairs in all line pairs, divided by share*(1-share). 0 = no likeness, 1 = always the same sign.
**Main number:** link of neighboring lines (same page, same paragraph, neither one a paragraph top) minus the mean link after shuffling. That mean is the likeness of any two such lines on the page, so farther lines are the yardstick.
**Chance:** shuffle the non-top lines within each page, 2,000 times; tops only trade places with tops. One-sided p, z from the shuffles. A second, stricter shuffle stays inside the paragraph.
**In plain words:** share of t among t+k in the line after a t-rich and after a t-poor line (against the rest of the page).

## Questions and pass marks
1. **Real:** p < .01 in both shuffles, and positive in both halves of the sheets (odd/even sheet order) and both styles, each p < .05.
2. **Specific to t:** same shuffles for all choices at once: t/k, T/K, p/f, dressed/plain tall, o/a, ch/sh, r/l, n after ii / n after i, e/ee, qo/o at word start, y/other at word end, d/l, s/r. Allowance for many looks: compare with the largest z in each shuffle. "Only t" needs t/k corrected p < .05 and no other choice corrected p < .05. Second family: each single sign against all other signs (rate); "t and not k" needs the difference t minus k p < .05.
3. **Not word copying:** still p < .01 and at least half the size when (a) a word is counted once per line, (b) words found in both lines are removed from that pair, (c) also words one sign apart are removed, (d) each sign is compared with what its word frame (the word with t/k hidden) usually takes on other sheets in the same style.
4. **Reach:** distances 1, 2, 3, 4, 5+ within paragraphs; across a paragraph border.
5. **By scribe and style.** Scribe 3 "differs" only if the difference beats page redraws (95%).
6. **Normal books:** each book poured, in order, into the Voynich pages and lines (word counts), same test. All letter pairs in which both letters are at least 1% of the text, and the rarer one at least a quarter of the two. "Unusual" needs the t/k main number above 95% of the book pairs; also after removal of shared words.
7. **Fakes:** same test per program, against the real text on the same pages.

## Trying to break it
Lines near drifts down the page (shuffle only inside blocks of up to 4 neighboring lines); first and last word dropped; q words; pages with the most weight removed; the other reading (IT2a); line length; line-position habits (line number in the paragraph).
Everything tried is counted. Changes after this point are marked.

**Note, still before computing here:** after writing the above I saw the attack's own printout (mind/attack/text2.txt). It already had t among t+k at +0.086 (z 3.5), weaker on half the sheets (p .06) and in style A (p .13), and also a runs of d, *ed* and a/(a+o). The pass marks stay as written. **Added:** real medieval manuscripts in their own pages and lines (data/raw/scribal), as a second kind of normal book.

**Added after the first results (post hoc):** t/k passed, but nearly every sign choice in the book bunches, and on average about three times as strongly as in books. So after.py asks: (1) which single signs bunch most, relative to how common they are; (2) does the general surplus over books hold in each style, scribe and the IT2a reading, at each distance, and with the paragraph and block shuffles, books treated the same; (3) does it hold if books get shorter "words" or are cut by sign count; (4) does t/k stand out once each line's general word mix is known (leftover test: regress each line's t surplus on the other signs of the same line).
