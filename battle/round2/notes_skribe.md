# The skribe (Quim Quadrada, "quimqu"), ready for round two
2026-12-25, Claude Opus 5.6. Program: github.com/quimqu/voynich-scribe, MIT. Not scored on the judged sheets.

## Short answer
- It runs and writes all four matches, 40 texts each. His files are used byte for byte, unedited.
- **One of his files was missing from our download: `night_generator/slots.json`, his list of allowed word shapes.** We rebuilt a stand-in from the learning sheets. So this is "the skribe with our slot file", not an exact copy.
- **His fixed settings may have seen judged sheets.** They cannot be fully refitted with the files we have.

## Three versions in texts/
| File | What it is |
|---|---|
| `skribe_as_published.*` | **Main entry.** All tables and length weights learned from the learning sheets, his settings as printed in scribe.py |
| `skribe_refitted.*` | The same, plus his five word-family strengths refitted with his own `calibrate_families.py` |
| `skribe_slots_off.*` | Side row, not a contestant: slot check switched off (length weights refitted). Shows how much the missing file matters |

The refit is shaky. His script uses one text per step and only words seen 40 times or more; with 4,000 to 5,500 words the numbers jump about (one strength ends at 12.6 in B2, 2.9 in B1). Use "as published" as his entry.

## What was learned from where
- **From the learning sheets only:** letter tables, line-end rules, one-letter changes, avoidance table, word counts, length weights (his `calibrate_length.py`), our slot file.
- **Fixed in his code:** about 50 number settings and five family strengths. His notes mark some as set "on the odd folios only"; many have no note. His odd folios include judged pages in all four matches. His scripts for those settings are not in our download. This leak favors him; its size is unknown.
- His stored length weights (`len_w.json`) were not downloaded, so none of those are used. His section offsets are switched off in his own defaults.

## The slot file
His checker reads a word left to right through a list of slots.
- First try, Zattera's published 12 slots: rejects 16 to 21% of the real learning words and makes the skribe's words too short (3.6 signs against 4.0 in A1). Not used.
- Used: Zattera's list, then entries added or removed while each one pays for itself on the learning sheets. Accepts 97 to 98% of the learning words.
- On the learning sheets, his own measures within 25% of the real text: rebuilt slots 66, 70, 64, 65 of 81 (A1, A2, B1, B2); slots off 62, 69, 66, 62. Spread of word length is right with it (1.63 against 1.59 in A1) and too wide without (1.92). The choice was made on this, never on judged sheets. Seven of his 88 measures cannot be computed on a single section.

## Is it really his program?
- Run on 90 text pages outside the battle, with his hands, sections and drawing gaps: 74 of his 88 measures within 25%, middle error 0.075. He reports 81 and 0.046 on the whole book. Two of our 14 misses cannot be computed on so few pages.
- Several misses are ones he names himself: m at the end of long lines, q on first words of paragraphs, e-words clumping by page.
- p or f followed by e: 0.5% of cases (real 0.4%; he reports 0.3%). p among p and f on top lines: 79% (he quotes 79% for the real text).
- This is good agreement, not proof. His finished texts are not on disk to compare with.

## Handicaps and limits
- **Drawing gaps:** the battle files do not mark them, so his rule for words beside a drawing never fires. The learning text has the same blind spot.
- Hand and section are the same for the whole match, so his mixing of hands does nothing. He was given them: scribe 1 / herbal / A and scribe 3 / stars / B.
- The battle counts uncertain spaces as spaces; he does not.
- Paragraph ends are taken from the layout: the line before a new paragraph, or the last line of a page.

## Checks
- **Alphabet:** his texts pass through the battle's reader and come back identical. Learning words with rare signs (@ codes, apostrophes, x, v) are dropped, as in his own loader: 0.3 to 0.9% of the words. He can never write those signs.
- **Dummy words:** filling the layout with "qqqq" or random words changes nothing, all 12 files.
- **Reprints** (first text of each file): runs of four copied words 0.0%, longest run 3. With one sign of slack: A 6.0 to 8.7%, B 2.0 to 3.6%. Real unseen pages have 5 to 7%, so watch the A matches if the slack rule is used.
- Known words 67 to 77%. Sheets and pages of the two halves do not overlap.

## Files
adapters/skribe/: prepare.py (work folders), fit_slots.py, load.py, write.py, check.py, slot_test.py, other_pages.py and its output. work_*/ hold his unedited files, his licence, the learning text and the fitted numbers. pandas is replaced by an empty file; only his whole-book loader needs it, and his own `SCRIBE_CORPUS` switch goes around that.
Order: prepare, fit_slots, his calibrate_length, his calibrate_families, write.
Not kept as a script: the side row's length weights came from his calibrate_length.py with a slot file that lets everything through.
