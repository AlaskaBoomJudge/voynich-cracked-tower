# What kind of thing is the Voynich text?

A hobby-scale investigation, 19 and 20 November 2026. One laptop, no compute budget, about two days of work with Claude. The full log, with every table and every withdrawn claim, is in [PLAN.md](PLAN.md).

## In brief

I did not decode anything, and did not expect to. The question was narrower: what kind of process produced this text, and does anything in it require a hidden message?

- **Nothing measured requires a message, and nothing excludes one.**
- The text behaves like the product of a learned word-building skill: glyphs go in a fixed order, all scribes share the same rules, and each scribe's preferences wander from sheet to sheet.
- Several specific code designs are ruled out or made unlikely. A thin message hidden in an otherwise habitual text is not.
- Nobody else has checked any of this.

## Terms

| Term | Meaning |
|---|---|
| Glyph | One written character. They are written here in EVA, the standard way of spelling them in Latin letters |
| Gallows | The tall looped glyphs, written `k`, `t`, `p`, `f` |
| Bench | The glyphs written `ch` and `sh` |
| Dialect A and B | Two statistical varieties of the text, found by Currier in 1976 |
| Sheet | One piece of vellum, folded to make two leaves (four pages) |
| Wheel | My generator. A word is one pass through about a dozen slots in fixed order; each slot is skipped or filled with one of a few glyph groups |
| Bench (of tests) | 15 measurements of a text, each scored against the natural spread between two halves of the real manuscript |

## Method

The text is the Zandbergen-Landini transliteration, about 34,000 clean words. Every claim is a measurement with a chance baseline, and every pipeline was first run on texts whose nature is known: Latin, Italian and German prose, the published output of the Naibbe cipher (Greshko 2025), and the published output of the self-citation generator (Timm and Schinner 2019). Generators learn from half the pages and are scored on the other half.

The bench reproduces six published values to within 2 to 3%. The real text's own half scores 15 of 15.

## Findings

### 1. A simple slot generator gets most of the way

| Text | Passes of 15 |
|---|---|
| Real manuscript, other half | 15 |
| Wheel with page-to-page drift | 13 |
| Wheel | 12 |
| Naibbe cipher (published output) | 5 |
| Self-citation (published output) | 4 |

The step that mattered was treating the gap between words as one more written symbol, so each word starts knowing how the last one ended. What the wheel still gets wrong is word length, which the manuscript controls more tightly than any local model does.

### 2. The same statistics fit a text with a message

A wheel that carries about 0.74 Latin letters per word in its middle slots decodes exactly and also scores 12 of 15. So the standard fingerprint cannot tell "message" from "no message". Putting a full letter in every word breaks it (5 of 15).

### 3. Neighbouring words are linked, by one simple pattern

Adjacent words share about 0.05 bits, and almost nothing two words apart. Nearly all of it is one pattern: after a bench word containing `e`, the next word tends to start its middle with a gallows. All three main scribes show it. One added habit with one number reproduces about three-quarters of it. A Latin message enciphered into the same slots would leave about 0.19 bits spread over seven patterns.

### 4. Nearby text reuses words and look-alikes, through drift and not copying

- A word on the next line is identical 1.95 times as often as in distant text, and one edit away 1.43 times as often. Latin and German repeat identical words nearby (1.3 to 1.4) but not look-alikes. Latin through the Naibbe cipher shows no local reuse at all (0.86).
- Words are not copied from the word directly above (5.0% near-copies against 4.7% by chance).
- A wheel whose glyph preferences drift from page to page reproduces the reuse at every distance. A wheel that copies recent words loses the manuscript's many one-off words.

### 5. The sheet is the unit

Pages on the same sheet are as alike in glyph make-up as two sides of one leaf (0.926), and more alike than pages that face each other in the bound book (0.911). The ink agrees: pages of one sheet have closer ink than other pages of the same quire. This fits Davis and Layfield's 2026 argument that the book was written as loose sheets.

Where the page-to-page variation sits: dialect 26%, scribe 8%, section 11%, sheet 32%, page 23%.

### 6. No part of the word holds still

A slot that carried a message could not wander with the scribe, because the plaintext would fix its contents. In a control with a planted message, the message slots drift 0.3 to 0.5% against 0.6 to 2.1% for the free slots. In the manuscript the same slots drift 0.9 to 1.9%, and every slot drifts at least 0.6%. No slot is exempt.

### 7. Line openings follow a "differ from the line above" rule

The first glyph group of a line is linked to the first group of the line above by 0.124 bits, and the same opening repeats only 0.53 times as often as chance. That looks like an acrostic, but the opening is the position that drifts most between sheets (3.4%), and its profile fits neither one letter per symbol nor many. Separately, the link between a word's end and the next word's start is zero across a line break: each line starts fresh.

### 8. The ink shows one writing pass

On ten high-resolution pages (5,858 words), ink darkness fades and recovers smoothly in reading order. Words that stand out from both neighbours are rarer than chance and are ordinary words with blots or a dry pen. There is no sign of some words being written at another time.

### 9. All scribes use one set of rules

Between 98.4% and 99.6% of one scribe's word-building moves also occur in every other scribe's pages. Scribes 2 and 3 are nearly interchangeable. The large difference is dialect A against B, and about half of it is a general liking for particular glyph groups.

### 10. The generator will not shrink to a page

The wheel's table goes from 3,441 numbers to about 900 at the cost of one bench point, then collapses below about 700. That is roughly twice the Naibbe cipher's table. It is too much to follow mechanically and about right for an internalised skill.

### 11. Some glyphs are twins, and the choice between them is nearly free

`k`/`t`, `ch`/`sh`, `p`/`f` and `l`/`r` have almost identical surroundings. Swapping one twin for the other gives an existing word 71 to 82% of the time.

- The rest of the word settles only 0 to 11% of which twin is written. For pairs of real letters in Latin, German and Italian it settles 43 to 68%.
- The choice comes in runs: the same form as last time 61.5% of the time against 57.0% by chance, fading over about seven choices, with no periodic structure.
- On the page, `t` is `k` plus a second loop and `sh` is `ch` plus one plume stroke. The forms are distinct shapes (told apart from pictures 88 to 97% of the time), and scribes 2 and 3 draw them almost identically.

### 12. Text against drawings: nothing, from a weak test

110 herbal drawings were coded for nine features (root, leaf, flower and paint). No word or word part goes with any feature beyond chance. The test could only have caught a near one-to-one link, so this null is worth little.

### 13. No visible marker of a thin message (added later on 20 November)

A thin message needs something a reader can see that marks the glyphs or words that count. Seven searches, all negative:

- **Margin columns of single glyphs** (f49v, f66r, f76r, and the ring on f57v). They are not tied to the lines beside them, and a quarter of their symbols barely exist in the running text. Two of them are short series that repeat (six symbols three times, seventeen symbols four times), as item marks or a counting series would, and as a message would not.

- **Paragraph stars.** On ten recipe pages, 138 margin stars are either painted red or left plain. They alternate: neighbours match in 7 of 128 cases against 60 expected at random, and each page starts again with red. That is decoration, not a signal.

- **Variant letterforms.** About 10,000 glyph cut-outs were searched for unrecorded sub-forms. The search rediscovers the `sh` plume when the labels are hidden (83%) but not the gallows loop, and finds no new variant.
- **Space widths.** 1,360 word spaces form one smooth spread, with no wide/narrow split and no order along the line.
- **Special places.** Words in the first line of a page, the first line of a paragraph, and the first and last word of a line drift between sheets like any other words (1.3 to 1.6%), where a planted message holds still (0.2 to 0.7%).
- **Glyph shape in special places.** First-line and first-column glyphs differ from the rest only slightly, and not in letterform.
- **The first word as a seed.** Later words are no more like their own line's first word than like a neighbouring line's. Resemblance between words carries on across line breaks at full strength.

## The picture that results

The simplest account that fits everything above:

1. Words are built by a fixed-order routine that every scribe had learned.
2. Each scribe's preferences within that routine wander, sheet by sheet.
3. Lines are written fresh, in one pass, and begun unlike the line above.
4. Look-alike glyph forms are chosen freely, in drifting runs.

That is a description of how the text was produced. It does not say whether the text means anything.

## What this says about a code

| Possibility | Standing |
|---|---|
| The Naibbe cipher over a European language | Unlikely. It erases local reuse and loses the one-off words |
| Message in a fixed part of each word, about a letter per word | Unlikely. That part would hold still across sheets, and none does. With Latin underneath it would also link neighbouring words in seven patterns, not one |
| Acrostic down the line openings | Unlikely. The openings drift and follow a one-step visual rule |
| Message written first, filler added later | No support on ten pages. Same ink and pen would hide it |
| Message in the choice between twin glyphs | Open, leaning no. There is room (about 1.2 bits per word), but the choices run in habits |
| A cipher whose table changes from sheet to sheet | Open. It would look like drift |
| A thin message, well under a letter per word | Open. Nothing here could detect it |
| No message | Fits everything, proves nothing |

## New or already known

Already published: the cross-gap dependency (Parisel 2026; Smith and Ponzi 2019), skewed word pairs (Caruana and others 2022), the sheet as unit (Davis and Layfield 2026), unusual line-opening glyphs (forum, 2026), and the curve-line glyph system (Cham and Jackson 2014).

Not found in a limited search, so possibly new:

- The bench-then-gallows pattern as nearly the whole of the word-to-word link.
- The Naibbe cipher erasing local word reuse.
- Line openings avoiding the opening of the line above.
- Twin choices being almost independent of the word, set against real letter pairs.
- The slot-stability test for a message.

The search was about ten queries and many forum replies were hidden, so "not found" is weak evidence.

## Caveats

- Scribe, dialect and section are entangled: scribe 1 wrote nearly all of dialect A.
- The slot scheme and glyph shape classes are mine; other schemes might give other results.
- Control languages are Latin, Italian and German only. A language with prefixes or internal vowel changes was not tested.
- Several rules were shaped after looking at the whole text, with only their strength fitted on half.
- Ink work covers ten pages in detail and one coarse signature per page for the rest. Scribe 1's handwriting was only looked at by eye; scribes 4 and 5 not at all.
- Several first results were wrong and were withdrawn in the log, including an inflated link figure, a "directional" link that was drift along the line, and two ink effects that were scan shading.

## Files

| What | Where |
|---|---|
| Full log with all tables | [PLAN.md](PLAN.md) |
| Overnight report (reuse, drift, sheets) | [REPORT.md](REPORT.md) |
| The compact generator as a written procedure | [RECIPE.md](RECIPE.md) |
| Drawing codes and protocol | `option_c/` |
| Scripts | `src/` (text scripts need only Python; ink scripts need Pillow and NumPy) |
| Results and picture sheets | `results/`, `results/ink/` |

## Main sources

- [Rozanova and Temerev 2026, benchmark and control texts](https://arxiv.org/abs/2608.17096)
- [Greshko 2025, Naibbe cipher](https://tandfonline.com/doi/full/10.1080/01611194.2025.2566408)
- [Timm 2014, self-citation](https://arxiv.org/pdf/1407.6639)
- [Parisel 2026, positional and directional constraints](https://arxiv.org/abs/2604.19762)
- [Davis and Layfield 2026, binding order (coverage)](https://www.livescience.com/archaeology/undeciphered-voynich-manuscript-may-have-been-bound-out-of-order-study-finds)
- [voynich.nu transliteration files](https://www.voynich.nu/transcr.html)
