# Are ee and aiin single letters? (2026-12-23, corrected the same day)
Rules in [PROTOCOL.md](PROTOCOL.md).

**Verdict: both undecided.** The first version said ii is "very unlikely to be the letter i written twice". An independent agent refuted that, and its main evidence was confirmed with separate code ([medieval.py](medieval.py), [medieval.txt](medieval.txt)). **Withdrawn.**

1. **Counting test (does not work as proof).** In the first six files (four works: Latin, Italian, German; edited or modern spelling) no double outnumbered its single. In medieval recipe manuscripts copied as the scribes wrote them, ff outnumbers f in four of 16: b4 1.66, gr1 1.5, br1 1.41, h3 1.08. That is one letter really written twice. The test also missed 24 of 68 planted letters.

| Voynich double / single | scribe 1 | scribe 2 | scribe 3 |
|---|---|---|---|
| i, all | 3.6 | 1.3 | 1.3 |
| i, before n | 5.7 | 1.6 | 1.8 |
| i, anywhere else | 0.47 | 0.19 | 0.22 |
| e | 0.36 | 0.35 | 0.59 |

   So ii wins only before n; elsewhere i behaves like an ordinary letter. ee lies well inside the range of real letters. The "after k" excess of ee was one position picked after looking.
2. **What is left.** (a) ii is unusual for such a common letter: medieval f has 3 to 5 runs in 100 words, Voynich i about 20. (b) **Triples:** iii is 2.4 to 3.5% of i-runs and eee 1.4 to 3.4% of e-runs. The highest for any common letter in the manuscripts is 0.3%, and that is i, which is also a numeral. So e and i do not behave like ordinary doubled letters. This was noticed after seeing the data, so it is a lead. It does not say what the groups are.
3. **Gap test: too weak.** No gap was found inside ee, ii or in (one or none), but only 0 to 4 were expected. Ordinary pairs such as ke and ed also show too few.
4. **Company and swap tests: failed the proof.** They could not tell planted letters from real pairs such as ll and qu (proof.txt), so they were not run on the Voynich.
5. **What it changes.** Joining the groups makes the next sign less guessable: from 2.0-2.3 to 2.2-2.5 bits. Languages here: 3.2-3.4. So it closes only a small part of the gap. It changes nothing about word order.
