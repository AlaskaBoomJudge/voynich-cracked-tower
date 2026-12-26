# Reduced alphabet: what happens to the known differences? (2026-12-25, draft, NOT attacked)
Code and output: [draft.py](draft.py), [draft.txt](draft.txt), [differ.py](differ.py), [differ.txt](differ.txt), [pbase.py](pbase.py), [pbase.txt](pbase.txt). Difference = how unlike the sign pairs inside words are. Random merges beside it. Merges are a draft until twins/ is in.

| Difference | left, twins merged | random merges | left, also p=k | random merges |
|---|---:|---:|---:|---:|
| Style A v B | 98% | 85-96 | 96% | 84-94 |
| Scribe 2 v 3 (both B) | 88% | 80-95 | 86% | 79-91 |
| Paragraph top line v others | 89% | 78-98 | **30%** | 49-92 |
| Paragraph last line v middle | 74% | 76-101 | 74% | 83-103 |
| First word of line v inner | 91% | 83-96 | 91% | 80-93 |
| Last word of line v inner | 96% | 78-98 | 96% | 83-97 |

- **A/B, scribes and line edges are not made by twin letters.** The last-line drop is just outside 12 random merges, on a very small difference (0.0045 bits).
- **The top line is mostly p and f.** Simply leaving out words with p or f leaves 34%, so much of the drop is automatic.
- **Which plain letter fits p best (f folded with it)?** k: 42% left, best of 21, in A (35%) and B (51%). Then l 55%, t 61%. In style B, l (54%) is nearly as good.
- **But k alone does not explain it.** Inner words, top line against other lines: p/f 18.6 v 1.2%, k 23.9 v 32.0%, t 17.5 v 16.2%, no tall sign 39.9 v 50.5%. The k words lost cover about half of the added p/f words; the rest come out of words with no tall sign.
- Limits: found while exploring; one reading (ZL); compares sign pairs only, no word order or meaning.

## Which tall signs pair up? (2026-12-25, [pairing.py](pairing.py), [pairing.txt](pairing.txt), NOT attacked)
Idea and first result: lit1337's evidence ledger, round 102 (their gates failed). Cost of spelling a word on unseen sheets, with the lost choice paid back; minus = the merge is a better description. p=t with f=k -0.012 (best), p=t -0.007, f=k -0.006, p=f -0.005, p=k, f=t -0.003, p=k +0.001, sh=ch +0.005, t=k +0.018, r=l +0.064; 25 random pairs middle +0.152, best +0.010. Out of 11.47 bits a word, so tiny. It means p is used like t and f like k apart from the first lines. It does not prove one letter.

## The p = t alphabet (2026-12-25, attacked: holds with limits)
> **CHECKED ([attack/REPORT.md](attack/REPORT.md)). It overrules the text below where they differ.**
> - **Stands:** p is not a dressed t. First lines are not short of t words at all (693 expected, 813 seen).
> - **Falls: "p + ch = k + e".** About 530 k+e words should be missing from first lines; 139 are [82 to 208]. The 77% known words proves nothing: a nonsense generator (skribe) gives 78 to 79%.
> - **What p does:** of plain letters it is closest to k. p words push out ordinary words of all kinds; 63% of the room comes from words with no tall sign. Scribes differ: with scribe 1, k words really run short (61 to 66% of the room), with scribe 3 it is 94% words with no tall sign. The scribe 1 lead was found by splitting and needs a fresh test.
Plan: [PT_PLAN.md](PT_PLAN.md). Output: [pt.txt](pt.txt), [pt2.txt](pt2.txt), [pt3.txt](pt3.txt).
- **Practice works:** Latin t dressed up on first lines: put back, 84% of the words are known from lower lines of other sheets (next best letter 26 to 29%), and 1% of the first-line difference is left.
- **p = t fails its plan.** p put back as k 65%, as t 63%, simply deleted 63% (real t and k words 75, 76%). First-line difference left: T 49%, K 39%, p and f both k 42%. The words without any p or f already carry 34%, so 34% is the floor, not 0.
- **No order comes out:** repeated pairs, words keeping to their page and matching endings stay inside random merges.
- **Why p is not a plain dressed t:** on first lines t and k are followed by e in 28 and 37%, p and f never in the top seven. p is followed by ch or sh in 59% (t 27, k 18).
- **Refuted (see the box):** reading p, f as k and the ch or sh after it as e (pchedy = keedy) brings the difference to the floor (33%) and makes 77% of those words known, like real k words. With t 58% is left. But ch to e is cheap after ordinary t and k too (83% against 79%), so this is a lead only.
- The merge test above favored p=t by a hair; it asks which signs are used alike, this one asks what p replaces.
