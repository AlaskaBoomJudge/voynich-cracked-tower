# Leaf f58: plan (written 2026-12-25 before any count of this study)

Seen before writing: the quick counts in the task (al 34% / 31% of words; aly 6%), weirdpages/FINDINGS.md and its attack, the transliteration lines of f58, and the scans of f58r, f58v, f65v, f111r.

**Text.** Paragraph text, ZL3b. IT2a repeats the main results (second reading of the same pages, not a confirmation). Words with an unreadable sign are left out. ch, sh and benched tall signs count as one sign.
**Groups.** A1 = scribe 1, style A. S3 = scribe 3 star list (f58 left out). Also B2 herbs, B2 baths, scribe 5, scribe 3 plants.
**Fair samples.** f58r has 378 words, f58v 375. Each group is cut into runs of about 370 words of neighbouring pages ("blocks"). A block is never in its own reference.
**Distance.** Jensen-Shannon distance (bits) between a sample and a reference, once for sign pairs (with word edges), once for words.

1. **What differs.** Rates per 100 words for whole words, sign pairs, first/last two signs. "Firm" = BOTH sides of the leaf lie beyond EVERY block of the reference group, same direction, in ZL and IT. Chance level: run the same rule on pairs of neighbouring real blocks. Steadiness: chi-square over paragraphs, lines (index of dispersion), slope along the leaf, front v back, place in line (first, second, middle, last), top line of paragraph; 5,000 word shuffles. 8 tests, so p under 0.006 counts.
2. **Swap.** Undo rule = change a share f (0 to 1) of a source pair into X, in a place (anywhere, word end, not word end). X from the 40 commonest pairs plus o a e y l, nothing, aiin ain air edy eey. Rule fitted on one side by sign-pair distance to the target (A1 or S3), judged on the other side.
   Controls: (a) the same search on pairs of neighbouring ordinary blocks, source = the block's own most overused pair; (b) fake with NO swap: al-words simply used more often (al-words of the reference drawn more, up to the leaf's rate); (c) planted swaps ol, ar, or, ed, od, ai to al in ordinary blocks, up to the leaf's rate or as far as the source lasts.
   Marks. The search is usable if it names the right X in 80% of plants whose rate reaches at least half the leaf's. "A simple swap explains the leaf" needs all of: same X from both sides; the judged side then lies within the 90th percentile of ordinary blocks of the target, in pairs AND words; the shortage of X covers at least 70% of the al excess; the judged gain fits the plants better than the no-swap fakes.
3. **A-B map.** Average log odds of A against B per token, pairs and words apart, 0 = middle of B, 100 = middle of A, each block left out of its own fit. Also without al-words, and without al- and ed-words. "In between" = outside the range of all A blocks and all B blocks. "Third kind" = distance to the best mixture of A and B above the 95th percentile of ordinary blocks; repeated with al-words removed.
4. **Nearest.** Gain per sign pair when a page is predicted from the leaf rather than from the whole book (no page-length bias), all pages and label/ring units of 30 words or more; with and without al-words. Same al habit: sliding windows of 40 and 100 words over all text; chance = highest window after shuffling words inside scribe x style x picture groups, 1,000 times; "same habit" = window at or above the lowest window of the leaf, and above the 95th percentile of that chance level.
5. **Words found nowhere else.** Share of such words with al that become known after the swap; controls: other Xs, same swap on other pages' unknown al-words, and unknown words without al given equally common pair changes.
6. **Scans.** Line pitch, ink darkness and colour against the parchment, for f58, star pages, f57, f66, plus a look by eye. Different lighting and camera distance cannot be fully removed; no date or pen claims.
7. **Simplest account.** Only from the above.

Anything added later is listed below.

## Added after looking
- Counting al, ar, ol, or as one family of small units ("L-units"), and words holding two or more of them. Idea came from the balance sheet: the al excess has no matching shortage.
- Joint undo rules (al+ar to ol+or; drop one unit from words with two; drop any al), because one rule left the leaf outside the ordinary range.
- Front-to-back distance against other long leaves; map without ar-words and without ed-words.
- Mixture distance repeated with ordinary blocks thinned to the leaf's word count, because dropping al-words shrinks the leaf (to 249 and 259 words) more than the blocks, and small samples look farther away. This replaces the first version in map.txt.
- "Any mix of swaps": al may turn back into any blend of the X list at once, weights fitted on one side and judged on the other; also with ar freed as well; also against a half A, half star-list target.
- Blend fit repeated on fakes with no swap and on planted one- and two-source swaps (blend2.py), since a wide blend may repair anything.
- Are the al-words of the leaf ordinary al-words, only more of them? (alwords.py)
