# Attack on "odd pages" (2026-12-24)
**Verdict: holds with limits.** The counts are right and the study's own code gives the same list again. But the exact ranking depends on the measure, and two conclusions were never really tested: "no more strange than old books" and "no shared trait". I knew the study's answer when I wrote my marks ([PROTOCOL.md](PROTOCOL.md)).

| Check | Result |
|---|---|
| Study's code, new random seed | All ten survivors in the top 12. Fine |
| Same code without line edges and layout | All ten stay in the top 24. Pass (T3) |
| My own four text measures | **Fail (T1).** 4 of the ten in my top ten and 8 in my top 30 (marks 5 and 8). IT2a: 3 and 7. Overall link between the two rankings 0.43 |
| Three choices of comparison pages, my measure (T2) | Top 30 every time, both readings: only **f58r and f105v** of the ten. f96v and f70r2 hold in ZL only, f116r in IT2a only. Outside the ten, f27v, f86v4 and f68r2 also hold |
| "Beats all 12 own drift copies" (T4) | **Fail.** 94 of 207 pages do this, and 42% of the pages ranked below 30. The study's file shows 45%, but FINDINGS.md leaves it out. With the fakes' middle page lined up with the Voynich's, 34 pages still pass, among them the same five of the ten |
| Can the top-ten score see extra strangeness? (T5) | **Not in the range used.** Ten Voynich pages rewritten in a foreign spelling raise it from 2.14 to 3.47. That is still inside the book range, 1.95 to 3.81 |
| Shared traits (T6) | **Nearly blind.** All ten pages would have to share a scribe to pass. For style and picture kind even ten of ten would not pass. Quire needs six |
| "Nearly every page has its own character" (T7) | 79% of pages for spelling, 39% for word choice; 21% for spelling in one drift fake. "Most pages", not "nearly every" |
| Recounts (T8) | All named counts agree within small reading differences |

## What matters most
1. **"No more than old books" is not shown.** The score divides by the book's own typical spread, so a book full of odd pages looks calm. Plain drift fakes score 2.74 to 3.51, *above* the Voynich (2.31). The table in FINDINGS.md does not show this. When both rankings are averaged the Voynich (1.66) is below all 13 book texts (2.0 to 3.5). Safe: "we saw no sign of extra strangeness, with a test that would miss ten foreign pages".
2. **The same-kind list is partly a list of badly fitting groups.** Seven of its ten pages are late scribe 1 plants or pages with few or no true peers. Such pages are 43 of 207 (p 0.0008, noticed after looking). f76r is the clearest case. So there is a shared trait, but it belongs to the grouping, not to the pages.
3. **f58r's "ed 2 against 67" only says that it is style A.** Its expected count came from scribe 3's style B pages. Against style A, ed is 2 against 1. Its *al* is truly odd either way: 136 against 36 (scribe 3) or 18 (style A).
4. **"Seen against expected" sounds stronger than it is.** Of 154 pages that could be checked, 103 have some word at four or more times its expected count. f111r, an unlisted page, has *lkeedy* 12 against 1.1.
5. **Whole-book list:** weak. My version agrees only 0.30 with it, and the bathing pages do not lead mine. f33v is 2nd there and 50th in mine; it rests mostly on short words.

## Page by page
- **f58r:** firm on text. No true peers, but odd against everything tried.
- **f105v:** firm. The best ordinary case: 22 peers, holds in all my rankings and both readings.
- **f70r2:** first of all when compared with its 20 nearest pages, in both readings. Its layout score is at the limit, but it stays 7th without it. Few peers.
- **f116r:** fair. Ranks 16 to 31, mostly from word lengths and *ain*.
- **f24r:** borderline (12 to 34). **f93r:** borderline (23 to 66) once layout is left out.
- **f96v:** first in ZL, but 6th to 37th in IT2a. 56 words and doubtful readings.
- **f76r, f90r1, f33v:** agree with the study's own dull explanations.

## Scans
Opened f58r, f96v, f33v, f116r, f93r, f24r, f90r and f105v. The descriptions fit: three stars, arrow-shaped leaves and red berries, two big flower heads that cut the lines, stains and holes on f116r, brown stain and narrow column on f93r. The scan named f90r shows the text of f90v2, so f90r1 was not seen, as the study says. I did not open f76r. No scan of f70r2 is on disk.

## Picture
Mostly right and readable. To change: the last line ("Real books have about as many odd pages") should go; orange "odd for its kind" gives f24r, f33v, f93r and f96v the same standing as f58r and f105v; f24r's words end in -m, not only -am (four of 11 are -om or -em); say that very low bars are cut off at zero; mark that rank order is rough.

## Not tested
The twins, the ring and label table, the books with their own real page breaks, and my measure under other settings. My measure is not better than theirs: with 60% swapped words it found 6 to 8 in 10, about the same. Its disagreement shows that ranks are soft, not that theirs are wrong. The planted-page test (T5) was run once per kind.

Files: own.py, own.txt, check.py, check.txt, own.json, scans.jpg.
