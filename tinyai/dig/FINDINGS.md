# Digging where Jackdaw was surprised (2026-12-25, NOT attacked)

> **Later, on the photos (2026-12-25):** the extra *y* or *n* inside last words is not squeezing for lack of room. Lines that stop short have it just as often. See [squeeze](../../squeeze/FINDINGS.md).

Claude Opus 5.6. Exploratory: the questions were set beforehand, the exact tests were not. ZL3b reading, 35,069 words, checked against IT2a. Both are readings of the same pages, so agreement is not a second confirmation.

**Short answer.** Most of the surprise is dull. One plain habit of the text is worth attacking: **at line ends, words are run together about four times as often as in the middle of lines.** A few pages also change spelling partway down, but ordinary texts do that too. No hidden message, no foreign passage, no reading.

## How dull is the map?
- Word length, odd or doubtful signs, style, scribe, picture kind, place in line, paragraph top, drawing gaps and position on the page explain **30%** of the differences between words.
- Adding how often the word occurs on other sheets brings it to **69%**. The map is mostly a map of rare spellings.
- A simple letter chain that sees one word at a time gives nearly the same ranking (link 0.85).

## 1. Clusters: real but tiny
- Neighboring words share leftover surprise (link +0.03, shuffled inside the page -0.01, z about 7). With word rarity also removed: +0.015, z 3.6.
- The most surprising 5%: 71 pairs side by side, 62 by luck (+-7). Nothing you would see on the map.
- Straight above each other: no clear effect (z 1.4 one line up, with the dull reasons out). Across the line end: none.
- Doubtful spaces are not the cause; the effect stays without them.

## 2. Pages that change partway down
- **By surprise: nothing survives.** 167 pages searched, best p .003, which is worthless after the search. The top hits include short scraps such as the end of f75r.
- **By plain sign counts:** 37% of pages change in some run of lines (5% by luck). But a Latin herbal poured into the same pages gives 26%, a self-copying program 50%, a Naibbe cipher text 3%. **So this is ordinary for a book and for a copying program; it speaks only against text with no drift inside the page.**
- Five pages pass after correcting for 167 pages and the search for the best run, with the same lines in IT2a:

| Page, lines of running text | Share of words inside the run / rest of the page | corrected p |
|---|---|---:|
| f107r, 2-10 of 51 | ending *dy* 23 / 8%, with *ee* 30 / 11%, with *l* 19 / 38% | .008 |
| f116r, 3-28 of 50 | with *t* 22 / 3%, ending *dy* 23 / 5% | .008 |
| f76v, 26-40 of 41 | ending *in* 24 / 5%, ending *dy* 26 / 46% | .008 |
| f86v3, 3-8 of 36 | ending *in* 40 / 17%, ending *dy* 5 / 27% | .017 |
| f81v, 2-9 of 27 | ending *in* 32 / 5%, with *t* 1 / 12% | .033 |

- The first three p values are the smallest that 20,000 shuffles can give. The edges of such runs do not fall on paragraph starts more than luck (9 of 94, luck 14).

## 3. Last words of lines
Last words cost 0.30 bits per sign more than middle ones (clean words only; range over sheets 0.26 to 0.34).

| Held equal | what is left |
|---|---:|
| length, style, paragraph top | 0.24 |
| also the final sign | 0.13 |
| also the final two signs | 0.02 (-0.01 to 0.07) |
| the whole word | -0.09 |

- **It is which words stand there, mostly their endings.** The same word is not more surprising at a line end. Paragraph tops behave the same; they are just harder everywhere.
- Final *m*: 15.6% of last words, 0.8% of middle words. Long known.
- **Not only *m*:** at five signs, 22% of last words without *m* are found on no other sheet, against 10% of middle words.

### The clue: words run together at line ends
Jackdaw's near-certain misses pointed here. Then plain counts, no model:

| | middle | last word | before a drawing |
|---|---:|---:|---:|
| ZL: *y* inside the word, per 1,000 words | 7.9 | 27.8 | 33.7 |
| IT2a: the same | 7.8 | 23.7 | 22.1 |
| ZL: one sign stuck on after a final *y* or *n* | 0.8 | 11.9 | 14.7 |
| IT2a: the same | 1.1 | 10.8 | 12.8 |

- Against middle words of the same length, last words have an inner *y* or *n* **4.1 times** as often (range over sheets 3.1 to 5.4); IT2a 3.9 (2.9 to 5.2). Seen with scribes 1, 2 and 3.
- *n* before the end of a word (*aiiny*, *daiinol*, *olainy*): 43 of 4,104 last words, 22 of all 30,939 others. IT2a: 27 of 4,090 and 25 of 30,373.
- **Likely dull cause:** tight spacing at an edge, so readers see no space. Fits: it also happens before drawings, and ZL marks 12% of final spaces as doubtful against 7 to 8% elsewhere. Does not fit: these lines hold no more letters than the page's other lines (-0.3 +-0.9). Extra signs added at the end stay possible.
- It explains about a fifth of the extra never-elsewhere last words (4 to 8 signs), *m* about a third. **About half is unexplained.**
- We found no earlier report in our own notes; we did not search the web.

## 4. Where a near-certain sign is missing
- 29,293 spots at 95% or more; 662 misses, 459 expected if the odds are honest.
- **378 of the 662 are a missing space.** In the 267 cases with two or more signs after it, both halves are known words 78% of the time; other words cut at the same place 27%.
- Others: *daiiin* for *daiin* type (55), *r* for final *n* (45), *qe* for *qo* (57), *q* straight before a tall sign (about 40). These are known rare spellings, spread over pages and scribes.
- *qe* before a tall sign (33 words) becomes a known word in 88% of cases with *o* put in. That fits a badly closed *o*, but leaving out *qe* does just as well, so it proves nothing.
- **Mostly not reader doubt:** at missed real signs IT2a differs in 5.3%, against 0.6% where the same signs were expected. So doubt is 8 times higher there, yet 95% stand in both readings. IT2a has the expected sign in only 8 of 32 disagreements.
- **Useful by-product:** the more surprising a sign, the more the two readings differ (0.4% rising to 6.8%). Where they differ, Jackdaw, though taught on ZL, prefers IT2a's sign 45% of the time (19% for the same pairs where both agree). Mostly *a/o* and *r/s*. Worth a look on the photos: f79r.42 *okaio* (*okain*?), f78v.17 *qar*, f76r.12 *qa*, f53v.4 *daiio*.

## 5. The most surprising pages
- f24v, f27v, f87v and f17r are short plant pages by scribe 1. f67r2 is a circle page by scribe 4 and drops to rank 23 of 202 once dull reasons are out.
- **What the four share:** few words ending in *n* (0 to 9% against 16% for a typical style A page), so few of the easy words like *daiin*. Over 114 style A pages the link is -0.58. Partly just arithmetic; their other words are surprising too (ranks 1, 3, 6, 7), but the link then falls to -0.27.
- Their favorite signs differ (f24v *o, m*; f27v *ch, sh*; f87v *e, s, cth*; f17r *p, d, m*). No common odd vocabulary.
- f27v has **no word ending in *n*** in either reading (61 and 58 words). It is the only page of 50 words or more like that; next is f90r1 with 1 of 69. Noticed after looking.
- Pages of one sheet share leftover surprise (0.31, p .001). Expected: Jackdaw never studied that sheet, and sheets have habits of their own.

## How much was looked at
32 neighbor links, 501 page scans, 7 match levels, about 35 kinds of swap, 30 page-trait links, five pages. Some p values near .01 are bound to be luck. Only the line-end result and the five pages would survive this.

## Limits
One small model, one training run per sheet group. Rare correct spellings and slips look the same to it. The planted-word check says it hardly notices a wrong but ordinary word (64%). Run-together words were counted from transcriptions, not measured on photos.

**Next:** measure the gaps on the photos at the line ends listed by `tails.py`, blind, against mid-line gaps; run the same count on real manuscripts with line breaks; have it attacked.

Code: `base.py` (dull reasons), `tables.py`, `clusters.py`, `halfway*.py`, `lastword.py`, `together.py`, `tails.py`, `sure.py`, `more.py`, `pages.py`, `last_checks.py`.
