# Concept 3, "the message is what is missing". Protocol
Written 2026-12-24 before any score on the Voynich. Seen before: only page, word and paragraph counts per scribe.
Earlier work in the project: none on holes. Nearest: page vocabulary and sheet likeness (known habits), voynich GitHub list item 339 (words missing from line places, not pages).

**Text.** Paragraph text, pages of 40 words or more, kinds of page (scribe, language, picture type) with 4 or more pages. ch, sh and the benched gallows are one sign each. Scribes 1, 2, 3 singly. ZL and IT.

**Main scores (two).** For a word (the 40 commonest) or a sign or touching pair of signs (the 60 commonest), how many words of each page carry it? Fit a smooth bursty curve (beta-binomial, own rate per kind of page, own burstiness), then the same with an extra share of pages where the item is switched off. The gain in log likelihood, doubled and summed over items, is the score: S(words), S(signs). It rises only when empty pages are more than burstiness explains, not merely because pages differ.

**Chance case.** 500 made books of the same layout. Each slot is filled from a slot of the same place (paragraph top line or not; line start, middle, end) after a word with the same last sign, from the same sheet 3 times in 10, otherwise the same kind of page; then with chance c an earlier word on the same page with the same first sign is reused instead. c is set so page-to-page burstiness matches the text. This keeps joins, line places, top lines, sheet, section and page vocabulary. (Not kept: neighbouring lines avoiding a first sign; it cannot make page holes.)

**Pass mark.** Beats all 500 (p about 0.002) in ZL and IT for the same scribe, AND excess (z) above every real book measured the same way at the same page sizes. Without the second, holes are ordinary topic words.
**What kills it.** Score inside the made books or inside the real books, with a practice that shows planted holes are found.

**Practice.** Plants: on each page every one of the 40 words is banned with chance 0.25 (strong) or 0.12 (weak); for signs, one or two of the 12 commonest signs are banned per page, words with them being replaced by others from the page. Must be found (z above 3) in 8 of 10 strong plants. Must not be found: made books, seam and self-copying texts, Naibbe. Real books: reported.

**Order of the holes** (only if the pass mark is met): are holes per page more even than chance, do neighbours share or alternate them.
