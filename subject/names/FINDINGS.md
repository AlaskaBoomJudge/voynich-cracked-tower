# Special words and names, one section at a time (2026-12-24)

**Attacked afterwards and corrected: read [the corrected version](../SECTIONS_FINDINGS.md) first.**
Rules: [PROTOCOL.md](PROTOCOL.md). Voynich: [voynich.txt](voynich.txt). Practice: [borders.txt](borders.txt), practice_*.txt. Later checks: [checks.txt](checks.txt), [bands.txt](bands.txt), [second.txt](second.txt).

**No plant, bath or star names found.** Real books on these subjects keep their rare words inside their own entries, and the test sees it clearly even at Voynich size. The Voynich does this weakly or not at all.

**The test.** Two uses of a rare word close together (40 words or fewer apart, 20 for paragraphs): how often does a page border fall between them, against borders put at random places? Below 1 = rare words stay on their own page. Pass mark: chance 0.008 or less (six views).

| Section | Voynich ZL (chance) | Voynich IT (chance) | Books cut to the same size |
|---|---|---|---|
| Plants, scribe 1 A, 95 pages | 0.80 (.041) | 0.73 (.009) | 0.09 to 0.65, all pass |
| Bathing, scribe 2 B, 19 pages | 0.36 (.006), **passes** | 0.48 (.030) | 0.06 to 0.34 pass; Latin Macer 0.86 fails; baths too few |
| Bathing, by paragraph | 0.81 (.23) | 0.82 (.26) | 0 to 0.44 pass; star book too short |
| Plants, scribe 2 B, 20 pages | 0.63 (.14) | 0.81 (.37) | 0.07 to 0.37 pass; Crescenzi and Castilian Macer miss |
| Star list, 272 paragraphs | 0.88 (.18) | 0.79 (.037) | 0.05 to 0.41 pass; Latin Macer and star book miss |
| Star list, 22 pages | 1.02 (.57) | 1.02 (.59) | 0.08 to 0.20 pass; both Macers too few entries, miss |

**Practice**
- Dealt words, copying from nearby text, letter chains, a page's own taste in signs, and running text without entries: none passed.
- Loose spelling (two odd spellings of every word) does not hide the effect.
- **A copier that looks only at its own page passes too.** So a pass would not prove names. The extra measures (start of page, number of special words) do not separate the two reliably, least of all in small sections.
- The strongest special word is the plant's name on only about 30 to 50% of the herbal pages that have one. Other topic words win the rest.
- Many herbals use the name just once or twice in the first 85 words. The test works in books because the whole subject changes between entries, not only the name.
- In books the name words lean strongly to the start of the entry.

**Voynich**
- **Plants, scribe 1:** a slight pull of words to their own page, not enough to pass. It is missing from the rarest words (0.96; books 0.19 to 0.51), where names should be strongest. Made-up names planted on these pages three times each were seen in 10 of 12 trials with 30% of pages named, and in 12 of 12 with 60%. Used twice each, they were seen only when every page had one.
- **Bathing:** passes by page in ZL, misses in IT, and fades when paragraph openings are removed (.064). It is no stronger in rare words than in common ones, does not show between paragraphs, and special words do not sit at the page start. That does not look like bath names. Page habits or copying within a page are simpler.
- **Star list:** nothing by paragraph. Names used twice in 60% of the paragraphs would have been seen in 12 of 12 trials. Names used once per star cannot be seen by any test of this kind.
- **Plants, scribe 2:** too little text. Only names used four times on every page would show.
- In no section do special words begin near the top of the page more than luck (0.5 to 0.95 times; books with entries mostly 1.5 to 3).

**One lead, not names.** Star pages have favourite words: f108r has 16 of the 32 uses of *okedy*, f111r 12 of 29 *lkeedy*, f116r 7 of 14 *rain*. The page scores beat the same text slid along the borders (chance .001 in ZL, .0005 in IT). They are spread through many paragraphs of the page and the border test sees nothing there, so this looks like habits that change from page to page. It leans partly on f111r (without it, .027).

**Limits**
- Names used once a page, names replaced by the picture, or a name written differently each time are invisible here. Word endings and first signs were cut as a check; that did not help.
- The Egerton herbal is the only book large enough for the 95-page and 272-paragraph sizes; the others gave fewer entries. Bath and star books are small: 32 baths, 13 star figures. The Viterbo baths were too short to use.
- Books were cut to the start of each entry, which makes borders sharper than in running text.
- Planting could not measure sensitivity for bathing pages (they already pass) or star pages (blind even to four uses on every page).
- The border practice covered all sizes before the Voynich was scored; some of the fuller shape practice (scribe 2 plants, star-paragraph fakes) finished afterwards, and the last star-paragraph fakes did not finish. The IT, distance, band and favourite-word checks came after seeing the result.

**Meaning.** This counts against scribe 1's plant pages being an ordinary herbal copied word for word with steady names used three or more times, and against star paragraphs that repeat their star's name. It does not say the text is meaningless.

Run: `python -W ignore -X utf8 -B subject/names/borders.py`, then practice.py (section numbers), voynich.py, checks.py, bands.py, second.py.
