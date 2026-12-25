# Two contestants made ready: the syllable generator and gen_e
2026-12-25, Claude Opus 5.6. Not scored against the judged sheets.

## Short answer
- **Syllable generator (SachekDenis, MIT): ready for all four matches,** in two versions, 40 texts each.
- **gen_e (Bystroushaak, MIT): ready for a side match only,** B1 and B2, in its own shortened alphabet, two versions, 40 texts each.
- All tables are learned from the learning file. The authors' settings were chosen on the whole book or on pages that include judged sheets, so "as published" has a small leak. "Refitted" does not.
- The refit is ours. Neither download holds the author's own complete fitting code.
- **Watch out:** `syllable_as_published` in A2 has 8.7% of its words in copied runs when one sign may differ. Real pages have 5.4%. The stricter copying rule proposed in attack/REPORT.md (real pages plus 2) would put it out there. The rule now in force does not.

## Files
- `texts/syllable_as_published.*.txt`, `texts/syllable_refitted.*.txt`
- `texts/side_match_short_alphabet/gen_e_as_published.*.txt`, `gen_e_refitted.*.txt`. **Never score these with the normal ruler.**
- `adapters/syllable_gen_e/`: programs, settings found (`*.json`), search logs, checks with their outputs. The originals are untouched.
- Seeds 9000 to 9039. Run again: `syllable.py write frozen|refit`, `gen_e_side.py write best|refit`.

## Syllable generator
**How it writes:** it joins learned word pieces, matches word length and ending, sometimes changes an earlier word, and with chance 0.28 takes the next word from a stored real word pair. So it does hand out real words: 85 to 89% of its words are on the learning sheets as published, 70 to 76% refitted (real unseen pages 70 to 75%).

**What we changed**
1. His program picks its own lines. Ours gets lines and words per line from the layout. The letter room of a line is drawn from learning lines with about as many words.
2. His code reads the share of tall signs at line starts **from the test pages**. We take it from the learning sheets.
3. Rare signs such as {cto} travel as one sign.

**Is it still his program?** On his own kind of split (whole book, even leaves to odd leaves, and back) his unedited code gives 4.2% and 5.6% error on 27 of his structural features, our version 3.8% and 4.6%. With our stand-in for his missing first group of features: 3.4% and 3.5%, ours 3.3% and 2.9%. He reports 3.73% and 4.29%. Close, but not the same sum: his `tune_artgen.py` was not in the download. Part of our edge is that our version is given the real line shapes. This check read judged sheets too; nothing from it went into the contestants.

**Leak in the published settings:** eight or so numbers (`FROZEN_CONFIG.json`) chosen on the whole book in another reading. No words or tables are stored.

**Refit:** seven settings, learned on one half of the learning leaves and compared with the other half, both ways, with his feature list plus eight simple ones rebuilt from his library. Error on fresh seeds:

| | A1 | A2 | B1 | B2 |
|---|---:|---:|---:|---:|
| Published settings | 11.9 | 11.9 | 11.4 | 11.0 |
| Refitted | 7.1 | 7.1 | 7.5 | 7.6 |

The main change is far fewer joined pieces (10 to 30 instead of 140). He set 140 for about 17,000 words; here there are 3,900 to 5,500. The search learned from only half of that, so it may lean too low. In A2 it chose 10, the smallest value on offer, which makes it close to a plain letter chain. The first search stopped at 60 and hit its edge, so we widened it once.

## gen_e
**How it writes:** beginning + core + ending from counted tables, with reuse of recent words and tastes that change over time.

**Alphabet, read from the source:** t as k, f as p, sh as ch, cth as ckh, cfh as cph, and aiin as ain.
- The source names only aiin. We shorten every run of i before n, and leave others (aiir) alone. **Our reading; his loader was not in the download.**
- Shortening merges real differences on purpose: 1,705 different words become 1,424 in B1. After that nothing is lost: all 44,046 test words read back sign for sign.
- The referee must shorten judged pages, learning pages and rivals alike: `gen_e_side.py shorten IN OUT`. Lines, pages and word counts stay the same. The ruler must be made again for this alphabet.

**What we changed**
1. Tables come from the learning sheets, line shapes from the layout. He uses all of Currier B for both.
2. He sometimes glues two words, which would leave a line short. We add a word to keep the count.
3. Three missing helper files are replaced by stand-ins. Writing does not need them.

With gluing off, our version writes exactly what his does, sign for sign (6 seeds). With gluing on, his own checks give nearly the same numbers.

**Leak in the published settings:** six settings (`BEST`), and fixed numbers and rules inside the code, were set while looking at all of Currier B, judged sheets included. The refit cures only the six.

**Refit:** his 21 facts were not in the download, so his claimed 25 to 30 of 36 could not be checked. We used four of his own small checks plus two of ours (one-off words, stock of words). The settings are compared with the same sheets the tables come from, which is weaker than for the syllable program. Error on fresh seeds fell from 0.29 to 0.14 (B1) and 0.22 to 0.19 (B2). As published it writes too few one-off words: 10 to 11% against 19 to 21% on the learning sheets; refitted 17 and 13%.

## Checks, all passed
- Dummy words in the layout leave the output the same, and the same seed gives the same text (2 seeds per file).
- Sheets, pages, lines and word counts match the layout in all 40 texts; files survive the kit's reader unchanged.
- Copied runs of four or more real words: at most 1.2% on average (limit 2.0).
- gen_e with one sign of slack: 7 to 12%. There is no figure for real pages in the short alphabet yet, so this says nothing until the referee makes one.
