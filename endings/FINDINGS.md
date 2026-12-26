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
- **Limits:** languages without agreeing endings were not tested. Filler, marks and copying were simulated.
