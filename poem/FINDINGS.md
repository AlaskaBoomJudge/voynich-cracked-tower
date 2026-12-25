# Is it a poem? (2026-12-24) The user's idea. Quick looks, no rules fixed beforehand, not attacked by others
Output: [run.txt](run.txt), [cue.txt](cue.txt), [cue2.txt](cue2.txt). Practice verse: Macer Floridus (herbs, Latin hexameters), Aegidius of Corbeil (medicines, Latin hexameters), Yunus Emre (rhymed Turkish hymns).

**1. No rhyme.** Same last two signs on neighbouring lines, against shuffled line ends: Turkish hymns 1.6 to 2.9 times luck; Voynich scribes 1, 2, 3: 1.02, 1.01, 1.05. Neighbouring words inside a line share an ending 1.1 times luck. The Latin poems do not rhyme either (1.3, and 1.3 in the same poem re-wrapped), so this speaks only against rhymed verse.

**2. (Partly WITHDRAWN 2026-12-24: Vergil and Ovid also have a spread of 0.07, so line length does not separate verse from prose. The short last lines still count.) The layout looks like prose for scribe 3.** Spread of line length: poems 0.15 to 0.22, prose wrapped by computer 0.05 to 0.06, scribe 3 0.07 (scribes 1 and 2, 0.20, but their text runs round drawings). The last line of a paragraph is 0.6 of the usual length for all three, as when prose runs out.

**3. But one kind of verse has the Voynich's strangest habit.** How much a word's last sign settles the next word's first sign:

| Text | inside lines | over line ends |
|---|---:|---:|
| **Macer, herbal in verse** | **6.3%** | **0.2%** |
| Aegidius, verse | 3.5% | 0.1% |
| Turkish hymns, verse | 2.5% | 0.7% |
| Latin prose, two books | 1.1, 1.2% | 0.8% (one book) |
| Italian, German | 1.8 to 3.6% | 3.3% (one Italian book) |
| **Voynich, scribes 1, 2, 3** | **4.2, 8.3, 7.7%** | **-0.2, 0.4, 0.0%** |

It survives equal lengths, fixed place in the line and leaving out the 100 commonest words. Re-wrapped as prose, Macer keeps the tie over the new line ends (3.7 inside, 3.1 over), so the break comes from the verse line itself.

**Why Macer does it:** Latin poets avoid a vowel before a vowel. Of 11,744 neighbour pairs only 58 have both. In the Voynich, *y* is avoided before *a* (35 seen, 258 expected) and favoured before *q* (1,557 against 925). So a rule about which sounds may meet is a possible reading of the tie, with *q* as a sound put between *y* and *o*. That is a guess.

**Meaning.** Two facts we counted against any language (a strong tie, gone at the line end) also occur in one real medieval herbal, so they count only against ordinary prose. Verse is still not a good fit: weak word order, repeated words, short last lines and even right margins are not explained. The GitHub project Tessio22/voynich-statistical-tests had already reported the line-end break in Macer and Dante.

**Next:** does unrhymed verse, put through one-to-one signs, match the rest of the Voynich profile (total order, share of the join, pair repeats)? Does *q* behave like a sound put in between two others, as in French *a-t-il*?

## Added the same day: trying to kill it ([profile.txt](profile.txt))
**Point 3 above stands, but the poem as a whole does not fit.** In pieces of equal length, the same word pair comes back 13 times luck in Macer, 8 in Aegidius, 38 in the hymns; 1.8 to 2.3 in the Voynich. Doubled words: 0.2, 0.1 and 1.3 against 1.2 to 1.4. So metre can explain the tie and its stop at the line end, not the weak word order or the stutter. "Next" above is therefore partly answered: ordinary verse with one form per word fails. Pairs coming back depends on the subject and on set phrases, so the size of the gap matters more than the exact figures.

---
# Second round, 2026-12-24: rhyme by sound, vowels, line keys, first words (attacked by three agents, wording corrected)
Rules: `PROTOCOL2.md` (two amendments to C, both made before the Voynich was scored on C). Own code: `four.py`, `practice.py`, `voynich.py` (ZL), `voynich_it.py` (IT), `vowels.py`, `vowels2.py`, `key2.py`, `key3.py`. The agents' code and output: `attack/`, all verdicts in `attack/verdicts.json`. New poems: `../data/raw/latin_verse/`. No odds moved.

**A. No regular rhyme at the written line ends.** The test asks whether endings go together, not whether they look alike. Cut to the Voynich's page sizes, three rhymed poems are still found in 90 to 100% of runs with 200 lines. In the Voynich's own line ends, planted couplets are found once about 20% of the possible rhymes are there (half of them if the rhyme is badly hidden, or if only every second pair rhymes). Voynich: -1.3 to 1.8, mark 4. This says nothing about verse written on as prose: there the test is blind (0 of 240 runs).

**A2. No verse beat inside the running text either, with limits.** A new test looks for equal endings that come back after a steady number of letters. It finds rhymed poems written on as prose (5.7 to 19.7) and also unrhymed hexameters (5 to 19 in 10,000-word pieces); prose stays at 3.5 or below. So it detects verse, not rhyme as such. Voynich: -0.9 to 1.1 in ZL and IT, all scribes. That counts against verse with a steady length and frequent rhyme, in plain or simple one-to-one signs. Still open: loose verse lengths, rare rhymes, only every second pair rhyming, and ciphers with three or more variants per sign or with letters of different sign length.

**The Latin-verse resemblance does not support verse.** In poems the tie between words does stop at the verse end, but only when each verse has its own written line. In the Voynich the tie also nearly stops at a drawing in the MIDDLE of a line (0.9 against 5.6 for ordinary neighbours; IT 1.0 against 4.6), where a verse would simply run on. The break seems to follow the physical gap, not a verse end. This rests mostly on scribe 1.

**Withdraw:** 'poems have uneven lines (0.15 to 0.22), scribe 3 does not'. Vergil and Ovid have 0.07 too.

**B. Vowels: cannot be read off, and the comparison is mostly inconclusive, not negative.** In four Latin poems in classical metre and the Archpoet's songs, the signs at word meetings split into two groups that are mostly vowels and consonants, explaining 55 to 77% of the tie against about 20% for random tables. This does not work in the Turkish poem or in prose. In the Voynich two groups explain 37 to 55%, not reliably more than random tables (p 0.08 to 0.56). But the Voynich's few, very unevenly used signs make this a weak test: Latin verse given the same sign counts and frequencies passes 78 to 94% of the time if one letter is one sign, and only 38 to 65% if letters are merged at random. So a simple one-letter-one-sign verse rule is somewhat less likely for scribe 1, and the rest stays open. Taking a, o, y, e as vowels explains only 6 to 14% of the tie, weakly, and mostly because of y. Splitting signs into curved and straight strokes explains 26 to 42% and fits better than chance, but it depends largely on y (y avoids a, y likes q) and has clear exceptions (s before a, l before k). The shape classes were written after the groups had been seen. We can say what y does at word meetings; we cannot say it is a vowel.

C. Line key: if the first sign of a line picked one of about five whole-word tables for most of the line, we would have seen it (about 70% of words or more: found in 85 to 100% of practice runs). The Voynich shows nothing (-1.0 to 0.7). A key touching half the words or fewer could be missed, especially in scribes 2+3. Letter-swapping keys chosen by the first sign, and word tables used in turn every 2 to 10 lines, also show no trace. A word table chosen by the whole first word cannot be tested with this amount of text.

D. First words as the message: one fixed written word per hidden word is out. Two to four spellings per word, or about 20 to 30% fillers, could often hide below our mark, depending on the language, so those versions stay open. The first words of scribes 2+3 score 2.8 to 3.1 (p about 0.005, one of many numbers looked at). This comes mainly from scribe 2, and partly from the habit of not starting neighbouring lines with the same sign; allowing for that leaves about 2. It is not evidence for a message. ZL and IT are two readings of the same pages, not two confirmations.

The rest of a line is not visibly built from its first word: later words resemble their own first word barely more than the first words of neighbouring lines, and words 2 and 4 do about the same. Copying the first word with one sign changed, in as few as 2% of later words, would have shown.

**Not ours first.** That the tie stops at line ends in verse too was found before us by the GitHub projects Tessio22/voynich-statistical-tests and elenuvarova/voynich-analysis. Mark Perakh raised verse earlier still.

**Best next test.** The gap beside a drawing: do words just before and after it behave like line ends and line starts? This is ideas 3 and 6 in `../prior_work/META_ANALYSIS.md`.
