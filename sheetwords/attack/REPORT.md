# Attack on "Does a sheet have its own words?"
2026-12-26, Claude Opus 5.6, own code. Scripts: a.py (output main.txt), b.py (output b.txt).

**Verdict: "not shown" stands. "Spelling explains nearly all of it" is too strong: say "most of it", because the share depends on which rival is used. No sign of meaning.**

| Rival, all words | ZL (real 1.26) | IT2a (real 1.28) |
|---|---:|---:|
| Mixed halves, as claimed | 1.22, p .22 | 1.22, p .14 |
| Mixed, words cut at any place | 1.17, p .095 | 1.18, p .062 |
| Mixed halves, may not give back the leaf's own rare words | 1.21, p .16 | 1.21, p .08 |
| Sign chain, two back, group only | 1.00, p .007 | 1.00, p .007 |
| Sign chain, three back, light lean to leaf and sheet (3, 3) | 1.26, p .46 | 1.25, p .27 |
| Sign chain, three back, heavier lean (10, 10) | 1.96, p 1.0 | 1.96, p 1.0 |

## What fails first
1. **The size of the "explained" part.** Mixed halves explain about 64 to 85% of the surplus. Chains explain from 0% to more than all of it, depending on how much they memorize; I did not tune those weights, so they prove little alone.
2. **The word "spelling".** Mixed halves reuse the leaf's own word parts. Copying, or a shared stock of word parts, would look the same.
3. **The list of private words is private only in the pages read.** Over the whole ZL file *opal* has 4 of 10 uses on its sheet and *qodal* 3 of 7, both under the "at least half" rule.

## What holds
- **Not chance, and not just the quire:** dealing leaves only inside their quire gives p .0015 (ZL) and .0017 (IT2a). The claimed shuffle ignored quires.
- **Page tops, line edges, words by drawings, unsure signs and spaces, titles, very short words:** each dropped in turn, then the first five together. ZL never beats mixed halves (p .12 to .42). IT2a does once in 8 (no top lines, p .027; ZL .115). One hit in 20 mixing runs is what chance gives.
- **Likeness check, another method:** spelling likeness from common words only, plus quire and distance. Left over: 1.04 in both readings, p .10 and .16. This check gives too many false alarms (25% instead of 5%), so its miss counts for more.

## Who carries it
Three of the six star sheets, T2 (f104+f115), T3 and T4, hold 54% of the surplus in ZL and 61% in IT2a. Without them: ZL 1.20 against 1.18 (p .39), IT2a 1.14 against 1.19 (p .82). The stars beat mixed halves in IT2a (p .01) but not in ZL (p .15). Six groups were looked at.

## Could it have been seen?
New words planted twice each, once per leaf, in mixed-halves texts that keep the Voynich's spelling drift. 24 texts per line.

| Planted | Seen by mixed halves |
|---:|---:|
| 0 | 4% |
| 20 | 42% |
| 40 | 62% |
| 80 | 100% |
| 160 | 100% |

So about 80 such words, two per sheet, would very likely have been seen. 20 to 40 could have been missed. This is only for this kind of word.

## By hand, first 14 on the list, in ZL3b-n.txt
All 14 are there and the counts are right for the pages read.
- ***g*:** 5 of 7 end a line, as claimed. But 3 of the 7 follow an unsure space, and IT2a joins one of them to its word (*daing*). Elsewhere it stands at least 6 times, not 3, once other pages are counted.
- ***dchom*:** one of its two uses is *dch[o:a]m*, an unsure sign.
- ZL and IT2a share 222 of about 295 rare words found on both leaves of a sheet. They read the same pages, so they are not two independent tests.

## Reporting slips
- known.pkl holds 207 known texts, not 226.
- "18 of 18 books pass" is for pamphlet order, one start point per book.
- "Book-sized effect ruled out" depends on the planted model and on pamphlet order. Say "good evidence against".

## Count
50 runs in a.py: 16 dealing runs, 16 mixed-halves runs, 4 with other mixes, 14 chains; in b.py 2 likeness checks, 6 runs with sheets left out, 120 planted texts. No correction for many looks. I did not rebuild the fakes or questions 2 and 3; I only reread their saved results.
