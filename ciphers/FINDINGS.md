# Which readable ciphers would show up? (2026-12-24) Own runs, not attacked; they rest on the word map, which was
Rules: [PROTOCOL.md](PROTOCOL.md). Output: [run_letters.txt](run_letters.txt), [run2.txt](run2.txt), [pagekey.txt](pagekey.txt), [pagekey_voy.txt](pagekey_voy.txt). All ciphers use the Voynich's own words and can be read back, because each word belongs to one unit only. Latin, Italian and German. Main scribes (2 and 3).

| Each Voynich word stands for | repeat | groups | Shows up? |
|---|---|---|---|
| one letter | 12 to 24 | 8.7 to 17.8 | yes, 6 of 6 |
| one letter, 30% empty words | 6 to 14 | 3.5 to 7.1 | yes, 6 of 6 |
| a pair of letters | 28 to 39 | 5.3 to 16.2 | yes, 6 of 6 |
| a syllable | 21 to 38 | 5.8 to 16.2 | yes, 6 of 6 |
| one letter, new table every 1,000 words | 0.4 to 2.0 | -1.5 to 1.2 | **no** |
| one letter, new table every 250 words | -1.4 to 1.9 | -0.7 to 2.1 | **no** |
| same ciphers, message shuffled | -2.1 to 2.3 | -2.1 to 2.2 | - |
| **Voynich ZL / IT** | **1.1 / 2.5** | **0.2 / 0.4** | |

1. **One fixed table of any of these kinds is unlikely.** By the preset rule none of the four hides.
2. **A changing table hides from the map**, so a second test counted word pairs that come back *inside* a stretch. New table every 1,000 words: 6 of 6 seen (z 7.5 to 17.3). **Voynich 1.7 / 1.0: under 2, so a table kept for about 1,000 words is unlikely too.**
3. **New table every 250 words (about a page): the test is too weak** (3 of 6 at or above 3.0). The Voynich shows nothing (1.7 / -0.2), which therefore says little.
4. Self-copying texts score 4 to 9 on the second test, the Voynich does not: nothing in it repeats word pairs within a page as that program does.

**Still open:** a table changed per page or faster, heavy filler with many choices, a cipher that works across words. A book key changing on every page is late for 1404 to 1438 as far as is known, but that is no proof.
