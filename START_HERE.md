# Voynich research notes

## What does the charm on f116v tell us about the writer?

[Compare the Latin endings and multispectral images](marginalia/charm.html) · [The two words on the last line](marginalia/compare.html) · [Handwriting test](marginalia/hand-tests.csv) · [Method and code](marginalia/hand_check.py)

The Heidelberg text supports three disputed final s readings in the Latin line. The next line has broad parallels in other charm collections, but a shared continuation remains unverified. One marginal writer may have worked on both f17r and f116v. The geometry of a single final y gave no reliable attribution to a numbered scribe.

## Does the pen repeat a movement across words?

[Findings](rhythm/FINDINGS.md) · [Inspect the strokes](rhythm/inspect.html) · [Results by hand](rhythm/results.csv) · [Method](rhythm/METHODS.md)

Among 1,016 neighboring pairs with different spellings, the early sweep of y differs about 9% less than usual on that page. A short-range resemblance is clearest in Hand 2. Gradual changes across the page explain much of the resemblance between lines. Evidence for a distinct rhythm for each hand remains weak.

## Do y tails swing left over blank parchment?

[Results](tails/FINDINGS.md) · [Inspect the photographs](tails/inspect.html) · [All eight comparisons](tails/counts.csv) · [Methods](tails/METHODS.md)

Both hands make broad sweeps in empty space. Among 201 clear-space comparisons, the unusual feature in two of the eight earlier exceptions is how soon the tail turns. One has close neighbors on f116r doing much the same thing. The other, on f103r, has an unusually steep early segment, with a narrow lead over other examples on the page.

## Do the scribes aim for existing ink?

[Results](aim/FINDINGS.md) · [Move the reference shapes](aim/inspect.html) · [All predictions](aim/prediction.csv) · [Methods](aim/METHODS.md)

At known positions, other examples of the same letter shapes predict 106 of 118 left or right contacts. Borrowing the other hand’s shapes gives 105. Of 100 places where one direction makes contact more likely, the lower uprights lean that way 47 times. Shuffling the leans gives about 48. A possible difference between Hands 2 and 3 in the closest rows needs a fresh test.

## What happens when the strokes touch?

[When ink meets ink](touch/FINDINGS.md) · [Compare 561 photographs](touch/inspect.html) · [Readings](touch/readings.csv) · [Methods](touch/METHODS.md)

At 194 of 407 projected encounters with a tall letter, visual inspection and an ink path both support contact. On f108r a fine line continues between the two uprights of the `t` in `otal`. On f80r the same spelling, `qokain`, has a contact and a gap on consecutive lines. In both major hands the rows connect much less often near a short `l`, though a `q` can reach even that loop. The new study also corrects a disputed reading on f107v, line 6.

## Does l come last when there is no room to shift?

[Letter choice and available space](room/FINDINGS.md) · [Compare 61 groups in the photographs](room/inspect.html) · [Matched counts](room/checks.csv) · [Methods](room/METHODS.md)

After o and qo, l is more common under a projected descending stroke. Among already exposed positions, it occurs 31% of the time when every small shift is covered and 27% when some opening remains. The difference is uncertain. Only two exact spelling groups distinguish the two trial shifts, and they disagree. Hands 2 and 3 share a more specific tendency to favor k over t when a stroke above lies on the left, where the extra loop of t would rise. The new photographic work also corrects an alignment error on f115v.

## Does a repeated word move or get squeezed?

[Fitting repeated words](fit/FINDINGS.md) · [Align the photographs](fit/inspect.html) · [All ruler readings](fit/ruler.csv) · [Methods](fit/METHODS.md)

On f75v the two adjacent copies of `qokeey` measure about 39 pixels from word start to the tall strokes. The gap before them changes from 21 to 9 pixels. In 52 same-page comparisons, 35 go in the predicted direction, 16 reverse and one ties. Another set of words shows a smaller internal adjustment. Hands 2 and 3 have similar overall tendencies. The new study also corrects the scan alignment on some faces, which matters for earlier measurements of individual strokes.

## Where does a tall letter fit?

[Stroke length and position](descent/FINDINGS.md) · [Compare the photographs](descent/inspect.html) · [Matched counts](descent/replacements.csv) · [Methods](descent/METHODS.md)

On f34v, line 3, the words `olchdy` and `okchdy` have the same estimated room between rows. A descending stroke above comes near the `l`. Across the manuscript, the position where tall letters are least frequent under a projected upper stroke moves right when the lower prefix changes from `o` to `qo`. Evidence for a separate effect of stroke length is mixed.

## Does the line above influence the next opening?

[The line above](crossings/FINDINGS.md) · [Inspect two lines at a time](crossings/inspect.html) · [Matched counts](crossings/balance.csv) · [Methods](crossings/METHODS.md)

When the next opening lines up with a likely downward stroke from the row above, the matched odds of a plain ch roughly double. Matching the exact preceding word leaves 227 plain benches where 173 were expected, with only six fewer marked benches than expected. A missing plume alone would leave the combined number unchanged. The evidence comes mainly from Hands 2 and 3.

## Was the plume drawn separately?

[What the ink shows](plumes/FINDINGS.md) · [Inspect the scans](plumes/inspect.html) · [All 300 openings](plumes/review.csv) · [Methods](plumes/METHODS.md)

On f104v the same word, sheedy, appears before a q opening with both a connected plume and a separated one. I found 23 clear gaps over transcribed sh openings in the image sample from Hands 2 and 3. The photographs allow a separate stroke. They leave open whether a writer returned to add the mark after writing the next word.

## Can one opening predict another?

[The reach of ch and sh](span/FINDINGS.md) · [Matched lines](span/lines.csv) · [Paired examples](span/twins.csv) · [Tests and simulation](span/METHODS.md)

On 60 lines, two words differ only in whether they begin ch or sh, and just one of them precedes a q start. Picking the one before q identifies sh on 42 lines. The association peaks at the immediate next word. An l or r start offers a clue in the opposite direction. A simulation can reproduce much of the same-line effect by assigning the openings after the next words are already known.

## Which transitions do the five hands avoid?

[Shared restrictions and exceptions](restrictions/FINDINGS.md) · [Same-line examples](restrictions/same_line.csv) · [Generator comparison](restrictions/short.csv) · [Methods](restrictions/METHODS.md)

Knowing which endings and openings rarely meet in four hands predicts which combinations the fifth hand will avoid. In the main reading, a standalone s, l or r comes before an ordinary space 489 times. The next word never begins with q. For longer words with those endings, a following q becomes more frequent as length increases. A generator adjustment based on length reproduces part of this pattern. A proposed three-word prohibition failed on f115r, a page with no hand label in these files.

## Can a generator reproduce the changes?

[Try the line lab](persistence/line-lab.html) · [What the generator learned](persistence/FINDINGS.md) · [Methods and checks](persistence/METHODS.md)

Separate memory for openings and remainders predicted familiar forms better than whole-word reuse on withheld sheets. With each page's word inventory and outer glyphs fixed, a model that favors nearby matches reproduced about 418 alternating openings, the same count as the manuscript's three largest hands. It fell short on recurring two-step edits. Preserving the actual neighboring pairs closed much of that gap.

## What stays put when words change?

[Changes between words](changes/FINDINGS.md) · [Repeated two-step edits](changes/chains_reduced.csv) · [Matches across hands](changes/candidates.csv) · [Methods](changes/METHODS.md)

On f108v.8, six successive reduced forms keep the same eedy ending. Across the manuscript, 689 adjacent pairs change their opening while keeping the rest. Shuffling within stretches while preserving all the openings gives about 623 such pairs. Keeping the remainders in place instead gives about 685. A local preference predicts slightly better than a model that usually alternates. The study also tests whether edited forms have to follow a particular order.

## Can different scribes preserve the same sound cues?

[Try the offline generator](recitation/generator.html) · [Writing by ear](recitation/FINDINGS.md) · [Test methods](recitation/METHODS.md)

The generator lets you vary a scribal style, shift an interruption or remove the source text entirely. The invented cues can be recovered from its output. When neighboring pairs appeared exactly twice on different rows, the manuscript’s reduced forms kept the same order about 60–62% of the time, compared with 85–88% for approximate syllables in the two Latin controls. A search for Latin vowels in five ending categories also found apparent matches in generated text with no Latin input.

## Follow-up on interruptions

[Across the drawing](interruptions/FINDINGS.md) · [Inspect 516 lines and the available scans](interruptions/viewer.html) · [Measurements and methods](interruptions/METHODS.md)

The width of an interruption matters. Among eligible ch/sh starts the share prefixed with d, s or y rises from 2/30 after gaps under half a typical word width to 13/27 after gaps of two word widths or more. A small rule can often tell which side a fragment came from. Choosing the correct continuation from two neighboring rows is much harder. On the same 273 row pairs, the immediate glyph relationship scores 63.4% one space before the drawing, 50.7% across it and 62.3% one space after it. The explanation for these patterns remains open.

## The strongest result

**The neighboring words can give away the location of a drawing even when the drawing is hidden.** I took 490 readable lines from ZL3b, each with one marked interruption and at least three possible spaces. A model trained on the other half of the physical sheets chose the correct space **242 times** from spelling features alone. Uniform guessing would give about **71**. The layout leaves traces on both sides of the break.

Look at the second line near the top of [f7r](data/raw/beinecke_half/f7r.jpg). A leaf separates `dold` and `dchey`. The model placed the leaf there on its first guess. On [f75r.12](data/raw/beinecke_half/f75r.jpg), the text reads `qokal oly [drawing] shey r ol cheey`. The form just before the illustration has an extra y compared with the ol a few words later.

The following table uses pages with marked drawings. Each row asks a different question about a specific set of eligible words. A wrap is a change of line inside a paragraph.

| Question | Ordinary space | Drawing | Line wrap |
|---|---:|---:|---:|
| On the left, among endings r/l/s with or without y, how often is y present? | 2.2% | 21.2% | 23.3% |
| On the right, among ch/sh starts with or without d/s/y, how often is a prefix present? | 3.5% | 20.7% | 55.1% |
| How much do ending-to-start combinations resemble those learned from ordinary spaces, above shuffled pairs? | 0.318 bits | 0.043 bits | 0.021 bits |

The ordinary neighboring effect weakens at a drawing and returns at the next space. On the left, one group of endings behaves much like a line ending. On the right, the new start has its own mix of spellings. This is evidence for a **local response to layout**. A writer might choose a convenient point to stop, adapt spellings around a break, preserve an existing layout or compose the text to fit it. I found much better evidence for locating a known interruption than for deciding which of two otherwise comparable lines contained one.

## What I would keep from the construction ideas

A plausible quick procedure could use the last mark just written and the available space to narrow the next choice. A separate habit could govern the left margin. I tried both choosing a convenient break in already-written material and applying four small spelling changes. Each imitates part of the evidence, each fails elsewhere. Neither supplies the underlying sequence of words. The comparisons cannot time the writing, establish whether the text was copied, or distinguish all forms of meaningful writing from generation.

- **Fixed inventory or wheel.** The tested one-of-each and small fixed inventories fail on the observed repeats. A fixed-angle spelling pattern across the zodiac circles also failed. This leaves other mechanical and mental procedures open.
- **Remembering two choices.** The earlier model found short alternations and a benefit from remembering each pair's last member. A stricter test gave the model each line's own letter counts. It then expected about 199 of the 214 four-word alternations before adding a repeat rule. A small ordering effect survives for k/t. Evidence is much weaker for a separate ch/sh repetition rule.
- **A smaller vocabulary.** Half the text fits 137 original spellings, 75 forms after the earlier prefix edits, or 39 after grouping three more distinctions. The last method still leaves 5,100 forms. On unseen sheets it restores only 52.8% of exact spellings where a choice exists. Some marks are highly predictable and others carry information the model cannot recover.
- **Repeated phrases.** Seventeen four-word patterns recur across sheet halves after the extra reductions. A comparison preserving their shorter parts expects 17.1. This does not give a usable phrasebook.
- **The zodiac.** In the first seven panels, four of 146 readable labels have e without a. In the last five panels, 80 of 147 do. The large change appears even on opposite sides of f72. The circular writing changes much less. The turn of the foldout and the change of subject coincide, leaving the cause open.
- **Circular starts.** A model trained on straight paragraph lines identified the recorded starting point on 14 of 73 circular texts, versus 3.3 expected. A simple preference for breaks after ly, ry, sy, m or g scores almost as well. Several recorded starts are editorial choices.

## Where to look

| If you want to see… | Report | Data |
|---|---|---|
| A drawing located from spelling | [Predicting the interruption](replication/FINDINGS.md) | [All 490 guesses](replication/hidden.csv) |
| The final y and the circular starts | [Closing a stretch of writing](neighbors/ENDINGS.md) | [Same-page contrasts](neighbors/contrasts.csv) · [Rings](neighbors/rings.csv) |
| A four-step procedure to try by hand | [Choosing a break or changing the spelling](neighbors/WRITING.md) | [Real and simulated breaks](neighbors/retouch.csv) |
| Which spelling edits lose information | [Reduced vocabulary and neighboring marks](neighbors/FINDINGS.md) | [All words](neighbors/spellings.csv) · [Ranked families](neighbors/families.csv) |
| Why I revised the short-memory model | [Initial test](sequences/FINDINGS.md) · [Stricter test](replication/ORDER.md) | [All alternations](sequences/alternations.csv) |
| The zodiac and plant labels | [Labels by panel](labels/FINDINGS.md) | [Label readings](labels/readings.csv) · [Panel counts](labels/zodiac.csv) |
| Earlier stages | [Original analysis](WRITEUP.md) · [Review](review/REVIEW.md) · [Line openings](lines/FINDINGS.md) · [Prefixes](layers/FINDINGS.md) | [Second word](pair/FINDINGS.md) · [Drawing restarts](junctions/FINDINGS.md) · [First vocabulary study](vocabulary/FINDINGS.md) |

## How much weight to give this

The letters are conventional EVA readings. No sound values or translations are assigned. I used [ZL3b](data/raw/zl/ZL3b-n.txt) as the main transcription and checked key results against [Takahashi IT2a and the composite RF1b](https://www.voynich.nu/transcr.html). The three readings concern one manuscript. The simulations and holdouts test specified alternatives and transfer to other sheets. The hypotheses came from exploring the same manuscript, so none of these comparisons is a fresh blind confirmation. The uncertainty ranges are descriptive.

[Run the audit](neighbors/verify.py) with `python -B neighbors/verify.py` from this folder. It checks the reversible record of all readable words, predicts no missing values by hand, validates the location and phrase examples and tests whether rotating a circular input simply rotates its predictions. [Audit results](neighbors/verify.txt) · [Earlier sequence checks](sequences/verify.txt)

**The manuscript remains undeciphered.** The most useful constraint for a future explanation is that it should predict the behavior on both sides of physical interruptions as well as ordinary word-to-word behavior. The two can be tested separately.
