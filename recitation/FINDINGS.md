# Writing by ear

[Open the offline generator](generator.html) · [Methods and reproduction](METHODS.md) · [Shared pairs and page references](shared_pairs.csv) · [Back to the research notes](../START_HERE.md)

**Different scribal habits can preserve the same sound cue.** I built a working example in which adding a prefix at a drawing changes the visible word while the cue underneath stays the same. In the manuscript itself I found little support for the two simplest Latin sound models I could test. The same experiments also show how easily a convincing imitation can arise without any sound input.

## Try changing a single gap

In the generator, choose **Syllable cues** and **Hand 1 model**, enter `Aqua et terra, aqua et terra.`, set ten tokens per line, put the gap after token four and keep seed 47. Change the interruption from narrow to wide.

| Setting | Synthetic EVA |
|---|---|
| Hand 1, narrow | daiin otaiin edy ker │ **chaiin** daiin ytaiin edy ker chaiin |
| Hand 1, wide | daiin otaiin edy ker │ **dchaiin** daiin ytaiin edy ker chaiin |
| Hand 2, wide | daiin otaiin edy oker │ **chaiin** aiin ytaiin edy ker chaiin |

Select a word to see its construction. In each line the program recovers the same ten cues from the output alone. The fifth stands for `ra` in `terra`. Both chaiin and dchaiin give that cue **in this invented system only**. The program merges multiple consonants into the same class, so it cannot recover the original sentence uniquely. The playback button gives the five vowel classes five audible pitches. It is an aid for comparing patterns. We have no historical pitch or pronunciation assignments.

Try **Fixed rule by hand** to remove randomness. Under **No source text**, the generator makes words from learned glyph sequences, with optional reuse of recent stems. Under **Vowel changes**, it stores changes relative to the previous vowel. The **Vowels only** experiment gives the writer more freedom over the rest of the spelling.

## The direction test

Suppose one syllable always has one underlying written form. Relabeling all syllables leaves a remarkably useful piece of information intact. When A B comes back, it either comes back as A B or as B A. We can measure this before guessing even one glyph’s sound.

I kept neighboring pairs of *different* forms that occur exactly twice, counting both directions together. Their two appearances must lie on different rows. I excluded contacts across drawings and line ends. In the main comparison I removed candidate prefixes and one closing y in specified contexts. Latin control streams were divided into pieces of the same lengths as the actual manuscript fragments.

| Sample | Same order on second appearance | Share |
|---|---:|---:|
| Hand 1, reduced | 228/383 | 59.5% |
| Hand 2, reduced | 253/410 | 61.7% |
| Hand 3, reduced | 308/499 | 61.7% |
| Pliny, approximate syllables | 3,243/3,805 | 85.2% |
| Caesar, approximate syllables | 2,133/2,434 | 87.6% |
| Pliny, whole words | 796/1,011 | 78.7% |
| Pliny, seven onset classes × five vowels × five closings | 2,250/3,078 | 73.1% |

Latin entries pool nonoverlapping blocks using the Hand 1 layout. The two texts have different lengths and contribute different numbers of blocks. The unedited manuscript gives 64.1%, 65.1% and 62.4% for Hands 1–3. Restricting both members to a frequency of 10–150 in the sample still gives 64.3% for Hand 1 versus 82.4% for Pliny syllables. Shuffling the tokens within their own fragments gives about 50%.

As a more unusual control, reading alternate Latin rows backward took Pliny down to 48.8%. That overshoots the reduction. The manuscript retains a real directional preference. These figures weigh against a fixed, one-for-one reading like the two Latin samples. They cannot exclude multiple spellings per syllable, different languages, abbreviation, mixtures of units or a system that records only selected features of speech.

[Direct counts](twice.txt) · [Individual blocks and checks](twice.csv) · [Additional ordering measures](order.csv)

## How close did the generators get?

Each row below uses the same 10,059 token positions on pages assigned to Hand 2. The generators learned writing habits only from Hand 1. I gave them the line lengths, paragraph openings, drawing positions and a rough narrow or wide category where measured. The figures for generated material are medians of eight runs.

| Source of content | Different visible forms | Different reduced forms | Adjacent words identical | Pairs in same order after stripping |
|---|---:|---:|---:|---:|
| Manuscript, Hand 2 | 2,272 | 1,814 | 1.01% | 61.7% |
| Pliny syllable cues | 531 | 172 | 0.50% | 73.2% |
| Changes between vowels | 567 | 175 | 0.53% | 67.1% |
| Keep only a vowel in each ending | 2,742 | 2,157 | 0.69% | 51.9% |
| Same vowels, scrambled | 2,766 | 2,173 | 0.75% | 53.9% |
| Learned writing habits alone | 2,830 | 2,237 | 0.63% | 53.7% |
| Writing habits with some deliberate reuse | 2,698 | 2,035 | 1.36% | 53.1% |

The three-part table can only ever supply 175 reduced forms. That is far too small under the chosen stripping rules. The free model yields a much richer vocabulary without a stored list of words. Deliberate reuse helps explain why adjacent words can repeat, but the 12% reuse setting overshoots and still misses the directional preference. None of these procedures reproduces the full set of measurements.

One particularly deceptive success came from the **Vowels only** model. Among eligible ch/sh starts it produced a d/s/y prefix after 22.95% of drawing interruptions, near Hand 2’s 25.93%. Shuffling the vowels gave 25.19%, and removing the input completely gave 25.01%. We supplied the layout and taught it the spelling habit. Matching this feature tells us almost nothing about a message.

[Generated passages](samples.txt) · [All 288 simulations and four reference rows](benchmark.csv) · [Summary including reverse transfer and separate sheet halves](benchmark.txt)

## Can we detect Latin in the endings?

I tried every one of the 120 assignments of five ending categories to a, e, i, o and u. I scored how closely the resulting sequences followed the vowel transitions in Latin, after subtracting the expected score from shuffling inside each fragment.

One result looked exciting at first. On Hand 2, using Pliny as the reference, none of 999 shuffled trials matched the real best score, even though each trial also got to search all 120 assignments. **Then I gave the same challenge to a generator with no Latin input.** In 34 of 80 runs, its best score equaled or exceeded the manuscript’s. Hand 1 yielded 38 of 80 and Hand 3 yielded 15 of 80.

The best assignments also change between hands and between the two Latin reference works. In another test I gave the Latin model the manuscript’s own ending frequencies for free. The best of 120 mappings still lost to independent endings in five of the six hand-by-reference comparisons. The same test on actual Latin from the other author beat the independent model in all six.

This tells us why a search can appear to find a hidden language. Simple shuffling destroys writing habits as well as language. A stronger control has to imitate the writing habits.

[Assignment search](vowels.txt) · [No-input comparison and transfer between hands](specificity.txt)

## What the scribes appear to share

Among all neighboring pairs of reduced forms observed in two hands, I asked which order each hand preferred. Each pair gets one vote and a tie in either hand earns half a point. The strict shuffle exchanges tokens within the same page, position category and pair of initial and final glyphs. It keeps the glyphs at every join in place.

| Attributed hands | Shared pairs | Observed agreement | After strict shuffle |
|---|---:|---:|---:|
| 1 and 2 | 443 | 58.9% | 55.1% |
| 1 and 3 | 457 | 54.7% | 54.7% |
| 2 and 3 | 1,050 | 60.8% | 57.5% |

Hands 2 and 3 give the most consistent remaining signal. For instance, Hand 2 uses reduced `or aiin` 25 times against three reversals. Hand 3 has 18 against two. There are opposing examples. Hand 2 has `shedy keedy` 18 times against four reversals and Hand 3 has three against four. Look up the [examples and exact readings](shared_pairs.csv). A space near `aiin` might mark only a division within a larger unit.

The remaining difference for Hands 2 and 3 is about three percentage points, also visible in IT2a and RF1b. The controls leave some tokens with no exchange partner. Shared subject matter, a common source or a finer spelling convention could all contribute. The preference is worth following, though it does not identify a shared language.

[Shuffle comparisons](shared.txt) · [Counts with outer words and short forms removed](examples.txt)

## Latin, sound and shared training

[Lisa Fagin Davis’s work summarized by Yale](https://library.yale.edu/news/alumna-joins-long-search-unlock-enigmatic-15th-century-manuscript) proposes five scribes. [Katie Painter and Claire Bowern’s study of glyph shapes](https://ceur-ws.org/Vol-3313/paper11.pdf) compares selected forms with Latin-script traditions. It finds similarities, with no clear assignment to one tradition. Familiarity with Latin script is plausible. We cannot infer how many pages each person had written in the Latin language or whether Latin supplied the content here.

One alternative I find interesting is **a reminder for something already learned**. Early musical neumes could help singers recall a melody, as [Utrecht University’s account of chant transmission](https://www.uu.nl/en/special-collections/collections/manuscripts/other-medieval/antiphonary-st-pauls-abbey-fragments) describes. That is a historical analogy only. A Voynich entry might cue a sequence of actions or speech known to a trained reader. Such a system could be highly consistent yet leave information out that an outsider would need.

A testable consequence would be short, stable cue sequences at equivalent places in a procedure across different hands, with greater freedom in the intervening material. The useful next comparison is whether such sequences recur across related illustrations more often than in texts preserving each hand’s vocabulary and spacing habits. Shared practice, copying, meaningful text and deliberate invention all remain possible.
