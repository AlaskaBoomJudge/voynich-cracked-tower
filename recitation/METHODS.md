# Writing by ear · Methods and reproducibility

[Research findings](FINDINGS.md) · [Open the generator](generator.html)

## Inputs

These scripts reuse the project’s [ZL3b transcription](../data/raw/zl/ZL3b-n.txt), [IT2a and RF1b readers](../replication/readers.py), physical sheet assignments and [matched drawing widths](../interruptions/scaling.csv). See [interruption methods](../interruptions/METHODS.md) for the coordinate source and alignment. Page labels for the hands are attributions, and differences in material, layout and attributed hand are confounded. The studies use Hands 1, 2 and 3 because each has thousands of readable running-text tokens. No model in the application represents Hand 4 or 5.

Only complete readable P0 and P1 lines with nonempty fragments are used. The primary reading splits uncertain spaces. A token pair is adjacent only inside a continuous fragment. The order tests also use joined uncertain spaces and the alternative readings. Different readings of the same pages are sensitivity tests. The three main samples contain 9,689, 10,059 and 11,168 tokens. Word, syllable and cue denote different objects in these experiments.

The Latin controls are the local Tesserae texts of Caesar’s Gallic War and Pliny’s Natural History books 21–25 from the project’s [existing research archive](../data/raw/rt2026/README.md). I removed angle-bracket references and used the retained order of words. Syllable estimates are inspired by the [Allen and Greenough rules at Dickinson College](https://dcc.dickinson.edu/ro/grammar/latin/syllables). The code groups qu, ph, th, ch and the letter pairs ae, oe and au. Initial i before a vowel becomes j. Between nuclei a single consonant goes with the next vowel, as does a stop or f followed by l/r. Other clusters split before their last unit. Vowelless tokens are omitted. This misses exceptions, alternative pronunciations, elision, stress and vowel quantity. It is an orthographic approximation. It cannot identify a medieval spoken language.

## Fixed sound experiment

The cue uses the first letter of the onset and last of the closing consonants. The first class is blank, K for c/g/k/q, T for d/t, S for s/x/z, P for b/p/f/v, N for m/n or R for the remainder. The five closing classes are blank, N for m/n, R for r/l, S for s/x and T for other consonants. The middle is a, e, i, o or u. Ae and oe join e, au joins o, y joins i. The software maps a cue to an invented EVA form by concatenating two pieces. This is deliberately lossy. Only the class labels are reversible.

| Onset class | Blank | K | T | S | P | N | R |
|---|---|---|---|---|---|---|---|
| EVA contribution | empty | t | k | kch | sh | cth | ch |

| Closing class | a | e | i | o | u |
|---|---|---|---|---|---|
| Open | aiin | ey | ol | y | eey |
| N | an | en | ain | oin | iin |
| R | ar | er | ir | or | eor |
| S | as | es | is | os | eos |
| T | al | edy | eol | ody | eedy |

The table was invented after inspecting frequent pieces of Voynichese. Its 175 distinct forms stay distinct when the experimental spelling marks are removed. The relative variant replaces the middle class by its change modulo five from the previous class, with an initial reference of a. The vowel-only variant encodes a/e/i/o/u by a stem ending n/l/y/r/other. It samples from the generator until a compatible stem appears, using one of five fixed fallback forms after 64 unsuccessful draws. These methods are demonstrations. The labels, pitch choices and sound values have no status as readings of the manuscript.

The stripped form is [the earlier prefix removal](../vocabulary/lexicon.py) at level four, followed by removal of one final y after l/r/s. This strips the d of da, qo/o/y before k/t/p/f, the q of other qo and d/s/y before ch/sh. The same operation is used when reading back the synthetic text. Real words could lose distinctions unrelated to layout. The unmodified reading is a separate control.

## Learned generator

[learn.py](learn.py) counts first grouped glyphs given position and previous last character. Inside each stem it counts transitions from the previous two grouped glyphs, backing off to one. Ending position distinguishes true line ends, pre-drawing stops and ordinary words. Sampling starts from the more specific distribution and backs off with probability proportional to a small fixed pseudocount. A stem stops at a learned end symbol or ten grouped glyphs. Newly assembled stems that would be further stripped are retried. This can generate implausible strings as well as familiar ones.

The next pass chooses optional prefixes for the four eligible families, based on line or drawing position and the previous ending in uninterrupted text. It samples the closing y separately. Gap-specific counts use a split at one median word width when available. Hand 3 has little measured interruption material. The algorithm uses counts of pieces and transitions, with no dictionary of full manuscript words. The optional reuse process has a 12% chance to reuse one of up to 24 recent generated stems in the paragraph. The parameter is illustrative. The fixed hand rule is separate and deterministic. All operations are in [machine.js](machine.js).

[benchmark.py](benchmark.py) supplies layout only to [batch.cjs](batch.cjs) for generation. The output of the actual JavaScript engine is scored against the reference lines in Python. Cases 1to2 and 2to1 use one attributed hand to predict the other. Cases 1split and 2split train separately on the other half of the sheets for each held-out portion of a single hand. These latter outputs concatenate the two held-out groups and restart the stream at the second group. The training and test sheets for each fit are disjoint. The styles bundled with the interactive application use the full sample of the selected hand to give the user all available examples.

There are eight runs per case per condition. Each successive sound run takes another nonoverlapping block of Pliny cues for that layout. The same blocks feed the scrambled controls. The two text-free modes use different seeds across runs. Synthetic evidence is conditional on the supplied layout. The model never has to plan a line or place a drawing. Percentages for prefix and bare starts use only eligible tokens on paragraph continuation lines. The d-match score uses a or da after r/s or a non-singleton y ending. The paired-direction counts below and general vocabulary totals include all retained lines. A median count can be a half integer. The findings round those counts to the nearest whole form.

## Order statistics

[test_order.py](test_order.py) takes up to six nonoverlapping blocks of each input stream, filling identical token slots and excluding the same joins in each layout. The order of each comparison is measured before a spelling assignment. A one-to-one renaming of the units preserves equality and order recurrence. The script includes word, approximate syllable, nucleus-only, consecutive two-syllable, compressed and other control streams. They are deliberately different hypotheses. The data columns use percentages and percentage-point differences. A one-way pair here is one seen at least twice, always in the same direction.

[twice.py](twice.py) is the stricter comparison reported in the main text. It drops identical neighbors and requires an unordered pair to appear exactly twice in the sample, once on each of two different lines. The second appearance either agrees or disagrees with the first. Pooled Latin results sum the numerator and denominator across separate blocks. A pair can count once in each block. Every shuffle reselects qualifying pairs after exchanges within each fragment. Each block gets 12 random control draws, with 120 on primary manuscript samples. The code also reports different pages, the 10–150 frequency range and the same-page subset. The alternate-direction control reverses the Latin sequence assigned to every second manuscript row before scoring. These are diagnostic comparisons with two particular texts.

[shared.py](shared.py) compares directions across disjoint sets of sheets for the three hands. Take every unordered pair of distinct neighbors appearing at least once in both hands. The majority direction is compared, giving half credit if either hand ties. For each of 399 primary shuffles or 99 per sensitivity sample, randomly exchange tokens in the indicated groups and recompute the intersection of shared pairs. The strictest groups fix page, first and last grouped glyphs of the original token, and position category. Positions distinguish paragraph opening, line opening, restart, pre-drawing, final, second and internal, in that priority order. Some tokens are effectively fixed. Results test a particular conditional arrangement and do not adjust for exploring different categories. [shared_pairs.csv](shared_pairs.csv) lists the reduced pair a,b. Columns f1 and r1 give Hand 1 counts of a then b and b then a respectively. Sample locations use page.locus#token, counted from one in the entire row.

## Search and negative controls

[vowels.py](vowels.py) trains a 5 × 5 transition score on the sequence of vowel estimates in either Latin source. The score is the log base two ratio between a joint probability and its independent expectation, adding one count per cell. For each target, subtract the exact expected score under within-fragment permutations. A fragment of length n with class counts c contributes cᵢ(cⱼ − 1[i=j])/n expected ordered joins. All 120 label assignments are evaluated and the maximum is compared with a new maximum obtained after each shuffle. The primary test uses 999 shuffles. Other tests use 199. A low shuffle tail fraction here identifies structure relative to a shuffle, not Latin.

[specificity.py](specificity.py) repeats the maximization on 80 sequences generated without an input text per hand, using the other sheet half to generate each portion. It also compares the assignments across hands. In a separate check, iterative row and column scaling gives the Latin transition matrix the target join marginals before testing improvement against the independent joint distribution. The best mapping sees the target data. Scores are therefore generous in-sample descriptions. Positive controls use the other Latin author as the target. These studies can detect only the specified terminal categories. There is no claim that a negative result excludes phonetic systems generally.

## Reproduction

Use Python 3.12, NumPy, SciPy and Node.js from the repository root. No network connection is required for the application or tests. [Verify the saved results](verify.py) with `python -B recitation/verify.py`. To regenerate results, run these scripts in sequence with `python -B recitation/` followed by the file name.

| Files | Main output |
|---|---|
| [learn.py](learn.py), [build.py](build.py) | [Profiles](styles.js) and [standalone generator](generator.html) |
| [test_order.py](test_order.py), [twice.py](twice.py) | [Order statistics](order.csv) and [twice-only comparison](twice.csv) |
| [benchmark.py](benchmark.py) | [Simulation results](benchmark.csv) and [samples](samples.txt) |
| [vowels.py](vowels.py), [specificity.py](specificity.py) | [Search](vowels.csv) and [controls](specificity.csv) |
| [shared.py](shared.py), [examples.py](examples.py) | Console results saved in [shared.txt](shared.txt) and [sample references](shared_pairs.csv) |

The [browser test](check.cjs) additionally needs Playwright and Microsoft Edge. Run `node recitation/check.cjs` with the optional path to the Playwright module. The playback check verifies the browser’s playback state and timing controls. Pitch assignments are synthetic. The local generator is self-contained. Its research-notes link requires this directory.
