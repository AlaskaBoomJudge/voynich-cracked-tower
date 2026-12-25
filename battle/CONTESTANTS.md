# Battle of the fakes: the contestants
2026-12-25, Claude Opus 5.6. Merged from four scouts' reports, then the leading claims were checked on the authors' public pages. **Update, same day: round one has been run with the fakes on disk, see [FINDINGS.md](FINDINGS.md).** When this list was written: **No battle had been run yet. Nothing has been downloaded and no outside code was run.**

## Short answer
- **Do we have a generator?** Yes. Our best is the "big wheel".
- **Is Markelov's better?** On his own ground, yes: he matches 19 of his 19 features, our wheel 15. On 21 tests he did not aim for, they are level (13 and 14), but our wheel learned from twelve sheets and he copies from one. Given one sheet each, he wins clearly.
- **Who has the best one?** On paper, Quim Quadrada (quimqu) with "the skribe". It is the only one here that writes the whole book, learned on one half, was scored on the other, and has the real book scored the same way. Real text: 78 of 88. The skribe: 73 of 88. That is close, not equal.
- **Does Remote Fox have one?** Yes, four of them, set aside in an archive folder. The best is `gen_e`, "the scribe's manual". There is a catch, see below.
- The scores come from different tests, so they cannot be compared. Only one shared test can settle it.

## The eight contestants
The order is my guess before the battle.

| # | Name | Kind of fake | Learns from | Licence allows running it? | Ready here? |
|---|---|---|---|---|---|
| 1 | The skribe (quimqu) | Sign-by-sign rules plus copying from the page | Sign tables of the training pages | Yes, MIT | Needs 6 small files |
| 2 | E3 (Sebastian Beyer) | Letter chain where the space is just another sign, plus a fading memory | Letter tables of the training sheets | Yes, CC0 | Needs 12 small files |
| 3 | Copying scribe (Andrey Markelov) | Copies real words and changes them | One real sheet, 361 words | Yes, MIT | **Yes** |
| 4 | Big wheel (ours) | 12 slots in fixed order | Odds of sign groups | Yes, ours | **Yes** |
| 5 | Syllable generator (SachekDenis) | 140 learned word pieces | Pieces, **and real words and word pairs** | Yes, MIT | Needs 7 small files |
| 6 | The scribe's manual, `gen_e` (Bystroushaak, "Remote Fox") | Opening + core + ending from tables | All of Currier B | Yes, MIT | Needs 3 small files and a small adapter we write |
| 7 | W10_FINAL (BIXXEZ) | Hand-set rules, no Voynich words stored | Hand-set numbers and the real page layout | Yes, MIT | Needs 1 finished text |
| 8 | Self-citation (Timm and Schinner) | The original "copy yourself and change a little" | One starting line and hand-made rules | Yes, MIT | Needs 1 finished text |

**Yardsticks, not contestants:** the other half of the real book (the ceiling), a simple letter chain (the floor), and Greshko's Naibbe cipher text (a real cipher). All are on disk.

## What the checks showed

**1. The skribe.** [Code](https://github.com/quimqu/voynich-scribe)
- The code, the licence and five finished books exist. The finished texts are free to use (CC0).
- Held-out score in the current table: 73 of 88 (median error 0.074). Real odd pages against real even pages: 78 of 88 (0.047). The better-known 75 is older, and 81 is for the whole book, not unseen pages.
- It does not hand out real words. It does use the real layout of the pages it writes on.
- Weak spots: odd and even pages often share a sheet, so it had seen half of most test sheets. It has 56 number settings. The author marks some as set on the odd pages only; many have no note.
- The five finished books date from 25 October. The program was improved until 13 November, so a fresh run is fairer.

**2. E3.** [Code](https://github.com/beyse/voynich)
- 33 of 40 on unseen sheets, or 28 of 40 with the halves swapped. Of the features it was not fitted to: 28 of 31, or 24 of 31. This is the cleanest split of all, because it goes by whole sheets.
- I found no score for the real text on the same 40.
- Four features fail in every version. It uses the line lengths of the test pages.

**3. Markelov's copying scribe.** [Code](https://github.com/amarcus/voynich)
- 19 of 19 on 12 unseen sheets. We have repeated that ourselves.
- Our outside tests: 13 of 21, where the book's own other half gets 21 (see `copying/FINDINGS.md`).
- The published settings cover only scribe 1's plant pages. We already have refitted settings for four page groups in `copying/`.

**4. Our big wheel.** `src/generators.py`
- 12 of 15 on our own bench, where the real half gets 15.
- It takes its word joins straight from the book. It has no rule for p and f at paragraph starts.
- Do not enter the "drift wheel" on its old 13 of 15. It gave 11 on a rerun.

**5. Syllable generator.** [Code](https://github.com/SachekDenis/voynich-fingerprint)
- Error 3.73% on unseen leaves, 4.29% with the halves swapped. The author admits that the settings behind 3.73% were chosen while looking at the test half. The 4.29% is the honest figure.
- No real-against-real score is given.
- **New finding:** the code stores real common words and real word pairs, and its settings file sets the word-pair rate at 0.28. So some of its words come straight from the book. That needs its own label in the battle.

**6. Remote Fox's `gen_e`.** [Code](https://github.com/Bystroushaak/lets_crack_voynich/blob/main/scripts/archive/gen_e.py)
- It learns from all of Currier B and was judged on Currier B, so its good score (25 to 30 of 36) is not on unseen pages. One half of real B against the other gets about 21 to 28. That comes from a scout; I did not recheck it.
- **The catch:** it writes in a shortened alphabet. t is written as k, f as p, sh as ch, and aiin as ain. It cannot face the others directly. It needs a side match in which the real book and all rivals are shortened the same way.
- It does not run as it stands. One helper (`repeats.py`) was missing from both places I looked. That helper is needed only for scoring, not for writing.

**7. W10_FINAL.** [Code](https://github.com/BIXXEZ/voynich-analysis)
- The author reports 40 of 56 on hidden pages in an outside contest. An audit file in the same repository gives 38 of 51 on public pages, and warns that page tags of the hidden pages were used. In that audit the real text passed 17 of 19 spot checks and W10 passed 15.
- Only 1.7% of its different words exist in the real book. It is the one to watch for "right numbers, wrong words".

**8. Self-citation.** [Code](https://github.com/TorstenTimm/SelfCitationTextgenerator)
- The published sample has 1,200 lines. Its own header says about 70% of its words exist in the Voynich.
- The program needs Java, which is not on this computer, so use the finished sample. The three "self-citation" texts we already have are someone else's remake. Label them so.

## Exact downloads needed
**All of this needs the owner's yes first.** Total about 0.67 MB. No whole repositories.

| For | Files | Size in bytes |
|---|---|---|
| Skribe | [scribe.py](https://raw.githubusercontent.com/quimqu/voynich-scribe/HEAD/scribe/scribe.py), [measures.py](https://raw.githubusercontent.com/quimqu/voynich-scribe/HEAD/scribe/measures.py), [calibrate_families.py](https://raw.githubusercontent.com/quimqu/voynich-scribe/HEAD/scribe/calibrate_families.py), [calibrate_length.py](https://raw.githubusercontent.com/quimqu/voynich-scribe/HEAD/scribe/calibrate_length.py), [calibrate_section_e.py](https://raw.githubusercontent.com/quimqu/voynich-scribe/HEAD/scribe/calibrate_section_e.py), [LICENSE](https://raw.githubusercontent.com/quimqu/voynich-scribe/HEAD/LICENSE) | 39,500 + 23,255 + 1,225 + 1,537 + 2,148 + 1,920 |
| E3 | From `https://raw.githubusercontent.com/beyse/voynich/HEAD/`: `voynich/` `__init__.py`, `ivtff.py`, `stats.py`, `battery.py`; `mechanism/` `__init__.py`, `corpus.py`, `tests.py`, `e1.py`, `e2.py`, `e3.py`; `results/mechanism/e3/fits.json`; `LICENSE` | 124,674 together |
| Syllables | From `https://raw.githubusercontent.com/SachekDenis/voynich-fingerprint/HEAD/`: `analysis/` `voynich_lib.py`, `voynich_generator.py`, `voynich_artgen.py`, `tier2_metrics.py`, `section_transfer.py`; `frozen/FROZEN_CONFIG.json`; `LICENSE` | 65,268 together |
| Remote Fox | [gen_e.py](https://raw.githubusercontent.com/Bystroushaak/lets_crack_voynich/HEAD/scripts/archive/gen_e.py), [word_parts.py](https://raw.githubusercontent.com/Bystroushaak/lets_crack_voynich/HEAD/scripts/word_parts.py), [LICENSE](https://raw.githubusercontent.com/Bystroushaak/lets_crack_voynich/HEAD/LICENSE) | 19,488 + 1,136 + about 1,000 |
| W10 | [w10_final_eva.txt](https://raw.githubusercontent.com/BIXXEZ/voynich-analysis/main/analysis/wave10_final/corpora/w10_final_eva.txt), [LICENSE](https://raw.githubusercontent.com/BIXXEZ/voynich-analysis/HEAD/LICENSE) | 328,290 + about 1,000 |
| Timm | [generated_text.txt](https://raw.githubusercontent.com/TorstenTimm/SelfCitationTextgenerator/master/executable/generate/generated_text.txt), [LICENSE](https://raw.githubusercontent.com/TorstenTimm/SelfCitationTextgenerator/HEAD/LICENSE) | 62,795 + 1,069 |

Optional: one finished skribe book, [scribe_seed1.txt](https://raw.githubusercontent.com/quimqu/voynich-scribe/HEAD/scribe/manuscript_out/scribe_seed1.txt), 295,003 bytes. It lets us check that we read its format correctly. It learned from the whole book, so it must not count in the main match.

**If only two are allowed:** the skribe and E3 programs.

**They run with** Python 3.12, numpy and scipy, all installed. The skribe also imports pandas, which is not installed, but only to read its own table. We can feed it our transcription as a JSON file and leave pandas out. The Voynich transcriptions they need (ZL3b and IT2a) are already on disk. Source code from strangers should be read before it is run.

## Rules for a fair battle
1. **Same lesson for everyone.** Learn on odd-numbered sheets, judge on even-numbered sheets, then swap. Split by whole sheets, never by odd and even pages. E3 already has settings for this split.
2. **Two classes.** Class A: programs we can retrain (skribe, E3, Markelov, our wheel, syllables). Class B: finished or fixed texts (W10, Timm). Never mix the two rankings.
3. **Remote Fox gets a side match** on Currier B in his shortened alphabet, with everyone shortened alike. His tables must be learned from the training sheets only.
4. **Same layout for all in class A.** Class B texts keep their own lines. Re-pouring them into other lines destroys their line habits.
5. **Same text length, 40 or more texts per program,** and separate results for scribes 1, 2 and 3. For class B, cut the real book to the same length. One finished text gives no spread of its own, so say so.
6. **Tests fixed beforehand from several sources:** Markelov's 19, our 21, and tests by others. Leave out tests already known to be poor, such as "o and qo take turns". Report each source separately, because everyone has a home ground.
7. **The real other half is the ceiling, a letter chain the floor.** Without both, a score means nothing.
8. **A plagiarism meter beside every score:** the share of words that exist in the training sheets, the longest copied run, and the count of real words stored in the program.
9. **Note head starts.** Our wheel, the skribe and W10 were all designed by people looking at the whole book. No split fully removes that.
10. **Round-trip check of the signs** for every contestant before scoring. An earlier duel went wrong exactly there.
11. A gap of one or two tests is a tie. Winning shows a good imitation. It does not show that the book is meaningless.

## Not worth entering
- **S6-Z1b (MisterQokedy):** 20.8 of 24 on unseen sheets sounds good, but no finished text is stored, it needs a hand-built work folder, and the author chose the 24 tests and tuned to them.
- **isaoooo's "no Voynich words" machine:** an interesting idea, and first reserve for W10 (one 36,073-byte file, `src/exp54_compact_17gate_adversarial_rematch.py`, needs trimming). Its benchmark page does not say that the 18 of 19 was on unseen pages.
- **voynichizzatore and kirillvy:** they hand out real Voynich words from lists.
- **Chained grille (voynich-bench):** 14 of 14 on the tests it was built for. More useful as a referee.
- **eo777:** many finished texts, but steered sheet by sheet by the real book, and no licence.
- **tatzio's 37 of 37:** no unseen pages shown.
- **Tessio22's "11 of 12":** collected from different settings. It does not hold for any single one.
- **Schwartz:** no code published.
- **Takashi-Izumo:** 87 GB and no licence.
- **Remote Fox's other three (`gen_a`, `gen_c`, `gen_d`):** weaker or tuned on their own tests.

These come from the scouts' reports. I rechecked only MisterQokedy and isaoooo.

## What I could not open or confirm
- I read the pages through a tool that summarizes them. File sizes come from GitHub's own listings, but details about code are second-hand until we read the files ourselves.
- I did not open the outside contest's site for W10. A scout found it did not answer.
- I found no real-against-real score for E3, the syllable generator or W10's hidden pages.
- Some very long file lists were cut off.
- The file lists above come from reading the import lines. One more small helper file may turn out to be missing.
- One project was left out because its licence bars this use. No Reddit pages were used.
