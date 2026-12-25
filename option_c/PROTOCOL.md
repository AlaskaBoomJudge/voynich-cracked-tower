# Option C protocol: does the text know what is in the picture?

Written 2026-11-19, before any drawing was coded and before any text-picture statistic was computed.

## Scope

110 herbal pages in folios 1-57 (no foldouts, one plant per page). 85 are Currier A by hand 1, 20 are B by hand 2, 5 are B by hand 5. Images are the medium-size page images from the archive.org scan.

## Coding rules

- Claude codes each drawing from the image alone, in page order.
- No per-page text statistic is looked at until all 110 pages are coded and the codes file is frozen.
- When a feature cannot be judged, the code is `unclear`. Unclear codes are treated as missing for that feature.
- Codes describe what is drawn, not what plant it might be.

## Codebook

| Feature | Values |
|---|---|
| root | `fibrous` (many thin strands), `tap` (one main root), `bulb` (round or swollen body), `thick` (several thick or woody branches), `flat` (horizontal bar, platform or rhizome), `odd` (animal-like or object-like), `unclear` |
| leaf_shape | `entire` (smooth simple outline), `lobed` (lobed or hand-shaped), `divided` (feathery, many leaflets, deeply cut), `toothed` (spiky or serrated outline dominant), `round` (disc or shield), `linear` (grass-like), `unclear` |
| leaf_place | `basal` (from the base), `stem` (along the stem), `both` |
| flowers | `none`, `one`, `several` |
| flower_colour | `blue`, `red`, `pale` (white or unpainted), `yellowbrown`, `mixed`, `none` |
| stems | `one`, `several` |
| root_paint | `painted` (brown or red fill), `plain` |
| blue_paint | `yes`, `no` (any blue anywhere on the plant) |
| red_paint | `yes`, `no` (any red anywhere on the plant) |

Binary variables for testing: root is fibrous; root is tap; root is bulb; leaf is entire; leaf is lobed; leaf is divided; leaves are basal only; flowers present; flowers several; flower is blue; flower is red; stems several; root painted; blue paint; red paint.

## Text variables

All clean word tokens on the page, from the Zandbergen-Landini transliteration (paragraph text and labels).

- Word-type set per page.
- Counts of prefix, core and tail signatures per page (the wheel's word parts).

## Tests

A stratum is a (Currier language, hand) pair. Pages are compared only within a stratum.

**P1. Similar drawings, similar text?** Over all page pairs within a stratum: correlation between drawing similarity (number of features with the same code) and text similarity (Jaccard overlap of word-type sets). Also run with cosine similarity of word-part counts.

**P1b. Nearest neighbours.** For each page, the mean drawing similarity to its three most text-similar pages in the stratum, averaged over pages.

*Amended before coding began: P1b was added because the pipeline check showed the correlation in P1 misses the case where only a page's closest text neighbours share its drawing features.*

**P2. More word-feature links than chance?** In the A / hand 1 stratum only (the others are too small). For each binary variable with at least 8 pages in each state, and each word type present on at least 6 and absent from at least 6 pages: z-score of the co-occurrence count. Two statistics: the number of pairs with |z| >= 3 (finds many weak links), and the largest |z| (finds one strong link). Repeated with core signatures in place of words.

*Amended before coding began (only f13r and f57r had been viewed, to check the page mapping): the largest-|z| statistic was added because the count alone cannot detect a single strong link among thousands of pairs.*

**Nulls, both required:**

- Permutation: drawing codes shuffled among pages within the stratum, 2,000 times.
- Rotation: drawing codes rotated along page order within the stratum, every offset. This keeps any tendency for neighbouring pages to have similar drawings.

**A positive result** is p < 0.01 under both nulls for P1 or P2. Individual word-feature pairs are listed only if P2 is positive, and then only as candidates.

**Pipeline check before the real run:** the same code must (a) find a planted link, a fake feature that follows one mid-frequency word 80% of the time, and (b) find nothing with random codes.

## Known limits

- 85 pages in the main stratum is a small sample. A null result is weak evidence.
- One coder. A consistency check on a subset is planned but is not a substitute for a second human coder.
- Pages on the same sheet share vocabulary and may share a painter's habits; the rotation null addresses only part of this.
