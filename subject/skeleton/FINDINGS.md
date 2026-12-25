# Common-word skeletons, one section at a time (2026-12-24)

**Attacked afterwards and corrected: read [the corrected version](../SECTIONS_FINDINGS.md) first.**
Rules: [PROTOCOL.md](PROTOCOL.md). Not checked by anyone else yet.

**In short.** In real books cut to the size of one Voynich section, small grammar words can be picked out without knowing the language. In the Voynich the common words do not show that behaviour in any section beyond what made-up text shows. The bathing section is the clearest: its common words keep no measurable company at all once the spelling join is removed.

**1. Practice, picking out grammar words: passed** ([test.txt](test.txt)). Twelve subject books, 50 commonest words, scorer trained on 23 other books and never on the tested language. A grammar word outranks another word 82 to 87% of the time (luck 50%), 74 to 79% among equally common words. Words scored above 0.8 are right 83 to 90% of the time; guessing gives 55 to 62%. Loose spelling and wrong word breaks do not spoil this. What helps: how common a word is, being followed by rarer words, and many different words before it. Even spread over the pages helps hardly at all.

**2. The number of grammar-like words proves nothing.** Dealt-out words get as many as real books. The usable sign is the link: do common words stand before or after rarer words more, or less, than words with the same first and last sign in the same place in the line?

| Link, as a multiple of the join-only fake (before a rarer word / after one) | Real books, lowest to highest | Same books, spelling and word breaks spoiled | Voynich |
|---|---|---|---|
| Scribe 1 plants | 1.9-3.8 / 1.9-3.8 | 1.1-3.8 / 1.2-3.0 | 1.5 / 1.2 |
| Scribe 2 bathing | 1.4-4.2 / 1.9-4.1 | 1.1-3.2 / 1.1-2.6 | 0.9 / 1.0 |
| Scribe 2 plants | 1.1-2.3 / 1.1-2.5 | 0.7-2.2 / 0.8-1.9 | 0.9 / 1.1 |
| Scribe 3 stars | 1.6-4.7 / 1.9-5.7 | 1.1-3.6 / 1.2-3.5 | 1.3 / 1.5 |

- **No section passes** ([voynich.txt](voynich.txt)); all had to beat 200 fakes of every kind at 0.006. Nearest: scribe 1 plants (0.005 against the join-only fake, 0.010 and 0.025 with page copying added, 0.24 against hard copying) and the stars (0.010 at best).
- **How strong is this 'no'?** ([power.txt](power.txt), run after the first Voynich section was seen.) Clean books pass a like bar 10 to 12 times of 12 in the three larger sections; spoiled ones only 7 to 9 times. So: strong against plainly written text like these books, moderate against badly spelled text. In the bathing section the Voynich is below every one of the 12 books, spoiled or not.
- **Scribe 2 plants: no verdict.** Only 2,355 words, and the practice there missed its mark (9 of 12).

**3. Steady core: there is one, but it does not behave like grammar** ([core_voynich.txt](core_voynich.txt)). Nine words are in the top 50 of all four sections: daiin, aiin, okaiin, ol, or, dar, y, chey, cheol. Four Latin books on four subjects share 7 to 15, such as et, in, de, est, cum, non. The three style B sections share 19. So the overlap is normal; one scribe tradition or one word-making habit would give it too.
- In books, a word's behaviour in one section helps to tell whether it stays common in another. In the Voynich this beat the fakes in 3 of 12 pairs; 6 were needed. All three involve the star list (with scribe 1 plants both ways, and from bathing).
- Weak test: four sets of Latin books scored 6 to 8 clean, but 3 to 6 when spoiled ([corepower.txt](corepower.txt)).

**4. Matching with subject books: stopped, practice failed** ([match_test.txt](match_test.txt)). Same language, same small size: 13 to 23% of the shared common words matched rightly (luck 2%), better than expected. But the method named the right language for only 2 to 6 of 12 books (8 needed), mostly saying Castilian. Not run on the Voynich.

**What this cannot tell.** Not that the text is meaningless. A cipher, heavy abbreviation, word breaks unlike ours, a list without sentences, or a language without separate small words could all hide the signal. Only Latin, Castilian and Italian were practised. Labels by Claude, one transcription (ZL), one random stretch per book. The link numbers were chosen on the 23 practice books, after an evenness score failed there.

**Taking one section at a time did not bring out grammar words that the whole book had hidden.**

Run from the project folder: dev.py dev, dev.py test, devana.py test, ratio.py, core.py test, match.py test, voyrun.py 0 to 3, corevoy.py, power.py, corepower.py.
