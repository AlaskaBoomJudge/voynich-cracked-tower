# Do endings of neighboring words match, as in Latin grammar? Hardly.
2026-12-25, Claude Opus 5.6; the owner's question. **Attacked: holds with limits** ([attack/REPORT.md](attack/REPORT.md)). Rules: [PROTOCOL.md](PROTOCOL.md). Code: [run.py](run.py). Output: [run.txt](run.txt).

![picture](endings.png)

Score: how much a word's ending helps predict a *different* ending on the next word, in thousandths of a bit per pair, on pages not used for learning. Page flavor and the known tie between the end of one word and the first sign of the next are held fixed.

| Text | Score | Strict (first two signs held) |
|---|---:|---:|
| Castilian, Italian | 221, 146 | 42, 47 |
| Latin, three books | 63 to 139 | 17 to 40 |
| German | 73 | 23 |
| **Voynich** | **14** (IT2a 11) | **5** (4.5) |
| skribe, Timm (fakes) | 6 to 13 | 0 to 1 |
| Naibbe (Latin in cipher) | 6 | 4 |

- **Plain text in these languages does not fit.** The link is roughly 4 to 15 times weaker. With longer words only and no common words, Latin still scores 21 to 58 and the Voynich 0.8 ± 2.1.
- **A small rest is real**, mostly in style B, in both readings. Most of it goes with how words join, doubtful spaces and a few common words. So "just like a fake" is too strong: the fakes give 0 to 0.5 in the strict form.
- **What would hide grammar this well** (all six practice texts fall to the Voynich level): half filler words, free word order inside the line, heavy copying (60% or more), or a cipher like Naibbe. **What would not, alone:** endings cut to short marks, 10 to 30% wrong spaces.
- **Limits:** see Astra's challenge below for texts with few endings and for lists. Filler, marks and copying were simulated.

## Astra's challenge: few endings, real lists, clipped notes (2026-12-25, repeated independently by Astra)
Astra kept 12% for ordinary language with little agreement, or compressed lists. Rules written first: [CHALLENGE.md](CHALLENGE.md). Code: challenge.py, challenge2.py, challenge3.py. Everything cut to 8,900 words, mean of six cuts (spread).

| Text | Score | 60 commonest words taken out |
|---|---:|---:|
| Plant catalog (Linnaeus) | 265 (45) | 46 (4) |
| English, 1657 | 108 (7) | **9 (2)** |
| Italian | 76 (10) | 23 (5) |
| Latin herbal | 75 (10) | 35 (5) |
| Old French | 62 (8) | 25 (2) |
| German, 1600s novel | 44 (4) | **6 (1)** |
| Turkish | 34 (17) | 27 (3) |
| **Voynich** | **12 (3)** | 3 (2) |

- **Full plain text and this list do not fit**, even with few endings. At full size (35,069 words) Turkish scores 49 against 14. In the small cuts it is 2.8 times the Voynich, just under the 3 I had set, and its cuts vary a lot.
- **Clipped notes do fit this test.** English falls to the Voynich's 12 once its 40 commonest words are gone (47% of all words), German already at 20 (26%). Which words to drop was simply "the commonest". Italian, Latin and French stay well above.
- **Against clipped notes, seen after the run:** after the cut, the 60 commonest words left cover 23% of the English and 15% of the German. In the Voynich they cover 36%. Such a note-taker would need stock words of their own. This test also says nothing about look-alike neighbors or line-edge habits, which notes would have to explain too.
- **Not tested:** a medieval list (the one here is from 1753), bare plant names (only 502 words), Hebrew (the file has no usable spaces).
- **Astra 6.3 repeated it with its own code** and got nearly the same scores (English 108, then 12 without its 40 commonest words; German 44, then 16 without 20). Two things pull the score down. Dropping the same number of words at random already brings English to 29, since many words then get new neighbors. Dropping the common ones takes it to 12. So part of the fall comes from tearing neighbors apart, not from clipping as such. A fair next test needs real notes, written short by their author.
