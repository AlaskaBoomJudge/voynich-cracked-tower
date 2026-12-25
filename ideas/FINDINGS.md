# Five odd ideas, each given a way to fail

2026-12-23, Claude Opus 5.6. Exploratory, on the ZL3b reading, except where stated. The first idea's prediction was stated in chat before the test was run. The others were tested directly, without a written plan.

> **Corrected later the same day.** Idea 3 is weaker than this page says: [real magic words](../magic/FINDINGS.md) echo several times more strongly than the Voynich. People inventing words do make look-alike runs once their commonest words are set aside, and a plant catalogue is reported to do so too ([details](../handmade/FINDINGS.md)).

| Idea | Prediction | Result | Standing |
|---|---|---|---|
| 1. Speech written as it sounded, with pauses | Labels start like words after a drawing and end like words before one | Ends match, starts only partly | Damaged |
| 2. Something sung | Refrains, rhymes, lines as breaths | None of the three | Simple version fails |
| 3. Magic speech | Neighbours vary each other's sound | Yes, unlike the real languages and the cipher; one fake-text run matches it | Best of the five |
| 4. Category language | Labels for one kind of thing share a sign | No more than ordinary words do | Simple version fails |
| 5. Numbers as words | Zodiac labels repeat from sign to sign, or count | Neither | Simple version fails |

## 1. Speech with pauses ([pause.txt](pause.txt))

706 labels. Each position is described by how it departs from running text in the same section. 1 means two positions depart in the same direction, 0 unrelated.

- **Ends:** labels against words before a drawing +0.84 [0.72, 0.89], against line ends +0.85 [0.77, 0.89].
- **Starts:** labels against words after a drawing +0.62 [0.51, 0.68], against line starts +0.21 [0.16, 0.28]. Half of labels (51%) start `o`+tall, against 17% after a drawing and 6% at line starts.
- Four places that should all follow a pause start in four different ways. After a drawing and at a paragraph start they depart in opposite directions (−0.30).
- **Lines are wrapped to the page.** Inside paragraphs only 5.8% of lines fall below three quarters of the page's usual length, against 72% of last lines. A speaker would not pause at the parchment's edge, yet line edges have the strongest spelling effects.

The endings do show a shared "nothing follows" form. That could come from speech or from writing.

## 2. Song ([song_charm.txt](song_charm.txt))

- Words inside a repeated three-word phrase: 2.6%, against 7.3% in the Latin herbal and 10.4% in German. No repeated phrase of five words.
- Neighbouring line ends match no more than chance: 382 against 377 ± 16.
- Lines are page-width, as above, not breaths.

Notation of a kind that does not repeat or rhyme is untested.

## 3. Magic speech ([controls.txt](controls.txt), [controls_more.txt](controls_more.txt))

Neighbouring words that are identical or one sign apart, against the same page's words in random order:

| Text | Ratio to chance | Runs of three or more, found / expected |
|---|---:|---:|
| **Voynich, own pages and lines** | **1.33** | **100 / 49** |
| Voynich, cut into the same blocks as the controls | 1.25 | 73 / 44 |
| Latin herbal | 0.30 | 0 / 9 |
| German | 0.44 | 1 / 11 |
| Italian | 0.22 | 1 / 13 |
| Latin in the Naibbe cipher, two texts | 0.78, 0.72 | 8 / 15, 9 / 15 |
| Self-copying program, three runs | 1.21, 0.95, 1.28 | 40 / 36, 64 / 66, 54 / 40 |

The other transcriptions agree (IT2a 1.34, RF1b 1.31), as do both dialects (A 1.45, B 1.28).

These three languages avoid putting look-alikes together. The Voynich seeks them out. The fair comparison is the second row: one run of the self-copying program reaches the same ratio, though all three have fewer long runs. The change can fall at the start, middle or end of the word.

[Gaskell and Bowern (2022)](https://ceur-ws.org/Vol-3313/paper4.pdf) had 42 people write invented text by hand. It plausibly matched the manuscript on 41 of 42 measures (real texts, 38 of 42), and many writers said they reused and altered their own earlier words. It did not match how strictly signs keep to places inside a word. The samples were too short to test pages or sections. The authors do not claim proof, and their [companion paper](https://ceur-ws.org/Vol-3313/paper6.pdf) shows some ciphers also give the manuscript's predictability.

This supports text shaped by sound or look. It does not separate a chant that meant something to its writer from invented filler.

## 4. Category language ([category_number.txt](category_number.txt), [zodiac_starts.txt](zodiac_starts.txt))

- Pharmacy and bath labels on one page agree with each other about as much as ordinary words there do.
- Zodiac labels do agree more within a panel. Much of that is the a/e change Astra found between panels seven and eight. Most of the rest is one panel, f72r3, where 13 of 20 labels start with plain `o`.

A scheme in which every page mixes categories is not excluded.

## 5. Numbers ([category_number.txt](category_number.txt))

- 252 one-word zodiac labels give 218 different words. None occurs in half the panels, and seven repeat inside a panel. Degrees 1 to 30 would return in every sign.
- Neighbours around a ring share no more signs than shuffled ones (all |z| ≤ 1.0), so they do not count.
- Two strokes `ii` (4,051) outnumber one `i` (2,400), which is unlike a tally.
- Code numbers standing for words would keep a language's word order and its avoidance of doubles. The [earlier test](../drawings/FINDINGS.md) does not show that.

## Reproduce

From the project root: `python -B ideas/pause.py`, `song_charm.py`, `category_number.py`, `controls.py`, `controls_more.py`, `zodiac_starts.py`. Python 3.12, no packages.

## Shorthand and sounds, added later

[shorthand.txt](shorthand.txt), [sounds.txt](sounds.txt), [shorthand_sounds.txt](shorthand_sounds.txt), as corrected by [the agents](../handmade/attack_verdicts.txt).

- No squeezing of Latin or German tried here puts doubled or look-alike words together more than chance. Word order does not rule shorthand out: consonant-only German scores 1.39, the same as the Voynich in its own lines. The 1.26 in `shorthand.txt` came from re-cutting the Voynich's lines.
- An agent matched order, doubling and look-alikes together by adding a few echo words and fillers to squeezed text, tuned by hand. That text still failed on word length, long look-alike runs and how tied signs are to places.
- Voynich signs are about 2.5 to 3.5 times as tied to a place in the word as Latin, German or Italian letters, once word length is matched.
- Sukhotin's vowel finder picks `o a e y`. It picks the same four for Latin in the Naibbe cipher, where they are not vowels.
- The sign `y` sits first 10%, middle 3%, last 88%. The "9" mark in a crude shorthand Latin I made sits 23%, 0%, 77%. The likeness to the medieval mark is long known.
- Crude shorthand makes the next sign slightly harder to guess (3.34 to 3.41 bits). The Voynich is far easier (2.21).
