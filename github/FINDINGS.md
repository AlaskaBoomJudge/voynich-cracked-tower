# Bystroushaak / RemoteFox, "Let's crack Voynich" (read 2026-12-23)

Source: https://github.com/Bystroushaak/lets_crack_voynich (MIT licence), companion site https://voynich.rfox.eu.
Read: README, FAKTA, fakta.toml (930 entries), NOT_A_HOAX, word-order page, "Where we are heading", the f57v overview, the EVA-errors page, the newest changes. Not read: most of the 17,000 files, the Czech logs, the code. None of their code was run.

## What matters for us
1. **They had an every-other-word pattern before us.** (Corrected later the same day: neither was first. Torsten Timm's 2016 tables have it for identical words, and Patrick Feaster described "a sharp peak at n+2" in 2020.) Their word-order page (30 Sep 2026): a word returns after one word in between (A B A) 2.6 times as often as a neighbour-by-neighbour chain gives in language B, 1.9 in A; languages 0.5 to 1.15.
   Our recount (`check_facts.py`, cruder chain, whole language): B 1.83 (ZL) and 1.67 (IT), A 1.44 and 1.28. Same direction, smaller.
2. **Ours is not only that.** With exact repeats removed (`../lists/aba.py`) likeness two apart is still +1.08 [0.71, 1.44] (ZL) and +1.27 [0.93, 1.62] (IT). Latin, German and recipes are near or below 0, Linnaeus +0.32, Apicius +0.37, the self-copying program -0.63 to -0.21.
   Exact repeats alone do not separate the Voynich (1.16 times the line's own rate; self-copying program 1.10 to 1.15; Linnaeus 2.24).
3. **EVA mistakes do not make our result.** With their rule-based sign corrections (j to d, g to m, b to n, lone c/h/I to e) the figure is +1.09. Their hand-checked pages (f49v, f58r, f66r, f85r1) were not tested separately.

## Facts of theirs re-tested on our own reading (`check_facts.txt`)
| Fact | Our recount, ZL / IT | Verdict |
|---|---|---|
| After a drawing no word opens with a bare gallows (I663, credited to MuaddibLLM) | 1 of 607 / 1 of 619; about 6% inside lines, about 9% at line starts | holds. Our own drawings work missed this |
| A line avoids opening with the same sign as the line above (I670) | 330 against 511 dealt again / 317 against 503 | holds, here for the whole book |
| In B, -n then -y, -y then qo-, qo- then -n are commoner than the reverse (I646) | 1195:740, 2247:1498, 387:191 / 1207:775, 2254:1529, 414:189 | raw counts hold; not compared with a shuffle here |

## The wheel theory (f57v is the cipher machine, f66r the example page)
- What is solid: one ring of f57v repeats a row of 17 signs four times; a few of its signs are otherwise found on f66r, whose leaf is the other half of the same sheet (their reading).
- What is not: they state that no word has been read and that no procedure tried passes their own decoding checks. Wheels with the items dealt out at random usually do as well as the real one (I182, I188, I652, I655).
- Rough keyword count of their own list: of 377 entries that mention the wheel, rings or discs, 117 are marked failed, 179 uncertain, 53 holding. Many of the 53 are firm negative results.
- That the text carries content is a starting assumption of the project, in its own words an axiom.
- This is a version of theory 3 (encrypted). It neither raises nor lowers our odds by itself.

## Worth borrowing
- Their fact list, to check whether something has been done before we test it.
- A large set of period texts and invented-language texts for comparison (check the rights of each file first).
- Their list of doubtful EVA signs with scan cut-outs, and the hand-checked pages.

**See also:** [DIRECTIONS.md](DIRECTIONS.md), all 930 facts sorted, twelve recounted, and new directions.
