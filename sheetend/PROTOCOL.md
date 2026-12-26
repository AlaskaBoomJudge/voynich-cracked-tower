# Does the sheet, not the page, pick -ain or -aiin? (rules written 2026-12-26 before any count, Claude Opus 5.6)
Idea: unclebulgaria9001/voynich, Round 8: in style B each page has its own rate of -ain v -aiin.
- **Data:** ZL, 207 pages (tinyai/zl.json). Groups as in order/lib.py: same style, scribe and pictures. Main = the three B groups together (plants, bathing, stars). A groups are only shown.
- **Choice:** every word ending in exactly -ain or -aiin. x = 1 for -aiin.
- **Likeness of two words:** (x1-m)(x2-m)/(m(1-m)), m = rate of the group. Averaged over word pairs, each page pair weighted by its number of word pairs. Zero point = pairs on different sheets of the same group.
- **Five distances:** same line; same page, other line; other side of the same leaf; other leaf of the same sheet; facing pages now on different sheets.
- **Main test (sheet beyond leaf):** other leaf of the same sheet. Chance: leaves are dealt anew into sheets inside each group, 20,000 times, whole leaves kept. Counts if p < .05.
- **Second test (leaf beyond sheet):** the four pages of each sheet are dealt anew into two leaves.
- **Third (page beyond sheet):** words' lines dealt anew among the pages of one sheet, page sizes in lines kept.
- **Share of the sheet** = (other leaf) / (same page, other line). "The sheet picks" = share .8 or more. "The page picks" = share .2 or less. Between: both.
- **Stem check:** same with m replaced by the rate of the word's stem in the group (stems seen 5+ times, else group rate).
- **Is it special?** The same for four other choices: final -ar/-al, -or/-ol, k/t anywhere, ch/sh anywhere (one x per sign).
- **Power:** plant a pure sheet effect as large as the same-page likeness, 500 times: how often does the main test find it?
- **Second reading:** IT2a, same main test.
- **Order:** only if the main test counts. Stars: sheet order by letter triples with all -ain/-aiin words removed; do rates run smoothly along it (sum of squared steps, all 720 orders)?
- **My bet:** page likeness real; sheet share between .2 and .8, about .4.
