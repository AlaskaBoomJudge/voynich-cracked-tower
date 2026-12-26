# Attack on the p = t alphabet (2026-12-25, Claude Opus 5.6)
**Verdict: claims 1 to 3 hold with limits. Claim 4, the lead (pch = ke), fails.**

The words the lead needs to be missing from first lines are mostly still there. A nonsense generator also gives the same 78% known words.

Material: paragraph text of scribes 1 to 3, 189 pages, 46 sheets. Two readings, ZL and IT2a (same pages, so not two confirmations). "First line" means the top line of a paragraph, without its first and last word. Lower lines of the same pages are the yardstick. Ranges are 95%, from redrawing whole sheets. p and f are counted together.

## 1. The shortfall count
If p is a plain letter dressed up, the words it was made from must be missing on first lines. ZL (IT2a in brackets):

| | Expected | Seen | Missing |
|---|---:|---:|---:|
| New words with p, f, cph, cfh | | 929 (944) | |
| of these, p + ch/sh | | 533 (539) | |
| Words with k + e | 606 (632) | 467 (487) | **139 (145)** |
| Words with t + e | 222 (231) | 281 (291) | -59 (-60), so more than expected |
| All k words | 1494 (1550) | 1152 (1171) | 342 (379) |
| All t words | 693 (716) | 813 (839) | -120 (-123) |
| Words with cth, ckh | 287 (300) | 153 (173) | 134 (127) |
| Words with no tall sign | 2579 (2554) | 1996 (1983) | **583 (571)** |

- **p+ch = k+e needs 533 missing words. Only 139 are missing [82 to 208].** To save it, first lines would also need a taste for k+e words 1.65 times as strong as other lines.
- **63% (61%) of the room comes from words with no tall sign.** A dressed k or t cannot take room from those, unless first lines also changed their taste in words.
- **Exact words, ZL.** The last column allows for all plain words being thinned evenly.

| p word (with sh form) | Surplus | Candidate plain words: expected/seen | Missing beyond even thinning |
|---|---:|---|---|
| pchedy | 19 | kedy 8/5, keedy 8/16, tedy 7/2, chedy 152/131 | +1, -9, +4, -7 |
| opchedy | 43 | okedy 18/14, okeedy 18/17, otedy 26/26 | 0, -2, -5 |
| opchey | 22 | okey 9/4, okeey 36/22, oteey 23/18 | +4, +7, +1 |
| pchor | 6 | kor 4/3, keor 1/0, chor 47/59 | 0, +1, -20 |
| opchor | 5 | okor 5/3, okeor 2/3, otor 4/8 | +1, -1, -5 |
| opar | 5 | okar 24/13, otar 27/17 | +7, +5 (both ranges touch 0) |
| opaiin | 7 | okaiin 47/18, otaiin 34/20 | **+21 [4, 45]**, +8 |
| pol | 5 | kol 6/4, ol 92/45 | +1, **+30 [11, 50]** |

par has fewer than five uses in this part of the lines, too few to judge. Single families are small; the totals above carry the weight.

## 2. Scribes differ
Share of the room for new words that comes from each kind, ZL (IT2a):

| | k words | t words | cth, ckh | no tall sign |
|---|---:|---:|---:|---:|
| Scribe 1, style A | **61% (66%)** | -14% | 19% | 35% |
| Scribe 2, style B | 27% (33%) | 10% | 17% | 47% |
| Scribe 3, style B | 25% (27%) | -28% | 10% | **94% (88%)** |

- **Scribe 1: k words really are short**, 105 beyond an even thinning [78, 137], IT2a 119. Best story there: p+ch stands for plain k, not k+e. This is a lead found by splitting, and k still covers only about 61 to 66% of the room.
- **Scribe 3: mostly words without a tall sign give way**, while t words and k/t before ch grow. His first lines seem to like tall signs in general.
- One rule for all scribes does not fit.

## 3. All rewrites, priced alike
58 rewrites for p before ch/sh, 36 for p before anything else. Each is scored on (a) whether enough plain words exist, (b) exact word frequencies on the same page, (c) the shortfall. Rates were learned on half the sheets and the shortfall judged on the other half.

- **p before ch/sh:** first is "the whole front (p, op, qop) was put before a ch/sh word" (opchedy = chedy). It was chosen on 53 of 60 random halves (IT2a 48). k+e is second (7 and 12 of 60). The gap is unsure: 336 bits [-208, +976].
- **But neither passes.** Shortfall score, where 0 = all plain words thinned alike:

| | In the book | When planted and true |
|---|---:|---:|
| k+e | **-757 [-1271, -344]** (IT2a -729) | +431 to +506 |
| k+ee | -511 | +367 to +394 |
| t+e | -958 | +215 to +238 |
| whole front added | +6 [-57, +65] (IT2a +43 [-13, +100]) | +86 to +136 |

- **p as an added mark alone** (opchedy = ochedy) fails: words in och- hardly exist (about 6 expected against 173 with opch).
- **p before other signs:** k is clearly the best partner (60 of 60 halves, both readings), then t. Its shortfall still fails (-168 [-268, -81]; planted +9 to +123).
- **Not one steady habit:** for k+e, 67% of the places at word start would be dressed, 58% after o, only 23% after qo.
- **First word of a paragraph:** here an added p fits much better than k or t. Compared with first words of other lines, the advantage over other added-looking signs (y, s, d) disappears. This matches undo/attack.

## 4. Does the count tell the three cases apart?
- **In Voynich words: yes.** Planted in stand-in first lines at the book's own amounts, five draws each: k with changed neighbor, kee, t+e, plain k, deletion. The true story won every time. Added marks were recognized as added marks each time.
- **In Latin: yes on word fit, less on shortfall.** The planted story was chosen on all 20 halves in all three cases. The shortfall alone was clear for plain t (+106 [30, 180]) but not for "te" (-2 [-30, +26], 180 words). An added mark leaves about 0, the same as words chosen freely.
- **Limit:** the plants had no separate first-line taste. The book has one, so a true dressing mixed with a strong change of taste cannot be excluded.

## 5. The fakes
| p + ch read as | Book | Skribe, two versions | Syllable program | E3 |
|---|---:|---:|---:|---:|
| ke, known word | 77% | 78, 79% | 73% | 66% |
| front dropped, known word | 81% | 81, 80% | 86% | 78% |

- **"77% known" is therefore no evidence.** Nothing is hidden behind p in these programs.
- In the skribe, k+e wins the ranking on 20 of 20 halves, more clearly than in the book. Its k words cover 71 to 73% of the new words. So it is closer to "p is a k" than the book is. The other two programs have almost no first-line p habit.

## Claim by claim
1. **Plain p=t (f=k) fails: holds.** p put back as t: 59% known (IT2a 60), real t words 76 to 77%. t words are not short on first lines at all. Plain Latin plants passed again.
2. **Deleting p works as well as swapping: holds for t, not quite for k.** t minus deleting +1.5 points [-3, +6]. k minus deleting +6.0 [0.2, 11.4], IT2a +5.4 [0.4, 10.2]. Before signs other than ch/sh, k beats deleting clearly.
3. **p is almost never followed by e, but by ch/sh: holds.** Inside first lines 0.2% e and 66% ch/sh (IT2a 0.6 and 67). Same in all three scribes: 61 to 70%. The 59% in the first report includes paragraph openers.
4. **p+ch = k+e: fails.** I get the same surface numbers (76% known, difference 34% against a floor of 35%). But dropping the whole front does better on both (80%, 28%), fakes match it, and the missing words are not there.

## Best reading
p and f are first-line signs that behave most like k, but they bring their own words. On first lines those words mostly push out ordinary words of all kinds. In scribe 1 they take the place of k words more than of others.

## Limits
- Exploratory: "whole front added" was added to the list after a first run showed that opch- words had no och- partner. The scribe split is one of several looks.
- cph and cfh words are counted as new words but not rewritten. Scribes 4, 5 and unassigned pages, and labels, are left out.
- The spelling model for rare words is rough, so bits should be compared, not read as odds.
- This says nothing about meaning.

Files: ptlib.py (method), count.py, where.py, rivals.py, claims.py, extra.py, with .txt output; rivals_ZL, _IT, _LAT, _PSEUDO, _OPEN, _SKRIBE.
