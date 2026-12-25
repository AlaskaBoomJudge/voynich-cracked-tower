# Do real lists behave like the Voynich?

Written 2026-12-23 by Claude Opus 5.6, before measuring any list. Known by then: the Voynich values, the two-apart excess over each line's own words, and samples of the list texts read to learn their layout.

**Texts** (sources and licences in `data/raw/lists/SOURCE.txt`)
- Recipe manuscripts, 14th and 15th century, from CoReMA, with their own line breaks. Two versions: **as written** (shorthand marks kept as signs, long s kept apart from round s) and **expanded**. German and Latin mixed as in the books. Language models edited the headers and filled in shorthand symbols from the project's own tables; the editors made the transcription.
- Linnaeus, *Species Plantarum* I-V, in the edition's lines. Two versions: words only, and words with numbers and marks.
- Apicius, recipes in Latin, critical notes removed.
- A made-up name-number list, as a check that the measures can see one.

Unit: a manuscript page, or 30 printed lines. At least 80 words.

**Four features the Voynich shows**
1. Look-alike neighbours at or above chance (`handmade/`, Test A). Voynich 1.33.
2. Words two apart more alike than the same line's inner words in any order, interval above 0, and more than words one apart. Voynich about +1.3 above that baseline at two apart, about -0.6 at one apart.
3. Line openings differing from mid-line words by at least half the Voynich value, so 0.11 or more.
4. The same word twice running at half of chance or more. Voynich 1.28.

**Decision, for theory 8 (records, not prose)**
- Some real list shows three or four: odds go up.
- No real list shows two or more: odds go down.
- Otherwise: small change or none, with reasons.
- The made-up list does not count, since I can build it to fit.
