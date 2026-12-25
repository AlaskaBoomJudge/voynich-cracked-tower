# Predicting a missing drawing from the words around it

**On 490 readable lines with one drawing interruption, a model that saw only features of the neighboring words located the interruption 49.4% of the time.** A uniform guess scored 14.5%. Adding the position of the space raised accuracy to 54.1%. The actual drawings and the lengths of the empty spaces were hidden. The task assumes that the line has exactly one interruption. Finding which lines contain drawings would be a different problem.

[All 490 predictions](hidden.csv) · [Source comparisons](readers.txt) · [Analysis of short alternations](ORDER.md) · [Zodiac and pharmaceutical labels](../labels/FINDINGS.md)

## A prediction to try by eye

On [f7r, second line at the top](../data/raw/beinecke_half/f7r.jpg), the transcription reads

```text
dcheey  keo  r  shor  dold     dchey  kchey  otchy  cheody
```

The model ranks the space between **dold and dchey** first, with 0.928 of its probability across eight choices. The scan shows the upright green leaf there. A d at the end of a word and another d at the start of the next word are an uncommon pair across ordinary spaces. A second successful example is [f54r.10](../data/raw/beinecke_half/f54r.jpg), between oky and ytchor. The model also misses many. On [f4r.1](../data/raw/beinecke_half/f4r.jpg) it favored the space after chor. The marked break is earlier, after qotey.

## Predictive test

For each line the model ranks every internal space. It saw examples only from the other half of the manuscript's physical sheets. I used the project's existing 25/25 split, regularized conditional logistic regression and the first listed reading of ambiguous glyphs. Each line had one marked gap, at least three possible spaces and no unreadable token. A tie splits credit. All models use the same 490 lines for the main comparison, with an average of 7.39 choices.

| Information at each candidate space | Best guess correct | Within first two guesses |
|---|---:|---:|
| Uniform guess | 14.5% | 28.9% |
| Position alone | 23.8% | 49.7% |
| Last symbol of left word | 23.6% | 43.5% |
| First symbol of right word | 31.8% | 52.3% |
| Both symbols, separate effects | 39.1% | 62.1% |
| Also their exact pairing | 36.7% | 59.5% |
| Also word lengths, edges and prefix class, no position | **49.4%** | 69.6% |
| Both words and position | **54.1%** | 74.3% |

The exact pair feature by itself cost accuracy. Much of what gives the drawing away is the kind of word on **either side**. With uncertain spaces joined, the word model scored 49.3% versus 15.7%. Excluding the first and last possible spaces in both training and testing left 403 lines with a known interior gap and at least three eligible positions. Accuracy was 55.2% versus 18.7%. Those subsets differ. The model never sees the size of the blank, the illustration, the true gap flag as an input, the explanation in the surrounding paragraph, or a scan.

### What happens to the neighboring-word effect?

Within uninterrupted lines the previous word's last glyph predicts part of the next word's start. A drawing weakens the link. It recovers at the next ordinary space. I learned a table of final-to-initial glyph preferences on ordinary spaces on the other sheets. For a possible ending and start, the score is the log base two ratio of their conditional to marginal probability, with smoothing. I subtracted the mean score obtained by shuffling right sides among the same type of break on the same page. This holds both symbol distributions fixed. The excess is a measure of association, **not** a percentage of text decoded. The page bootstrap intervals condition on the fitted tables.

| Space relative to the nearest drawing interruption | Usable pairs | Extra score in bits per pair | 95% interval |
|---|---:|---:|---:|
| Two earlier | 549 | 0.195 | 0.134 to 0.253 |
| One earlier | 595 | 0.237 | 0.172 to 0.299 |
| **Across the drawing** | 719 | **0.042** | 0.007 to 0.075 |
| One later | 534 | 0.286 | 0.207 to 0.362 |
| Two later | 320 | 0.283 | 0.182 to 0.381 |

Using every ordinary space on the same set of pages gives 0.318. Going from the end of a line to the beginning of the next in its paragraph gives 0.021, with an interval from −0.008 to 0.050. Some signal remains across drawings. Position, vocabulary, the choice of where to break, and differences between sections can all contribute. A drawing is a natural comparison, not a randomized intervention.

Here is the same phenomenon with simple counts. On these pages, if the next start belongs to the four-way k/t/ch/sh set after the earlier prefix stripping, the chances of **k or t** are

| Previous ending | Ordinary space | Across drawing | Across line break |
|---|---:|---:|---:|
| y, excluding a lone y | 1,462/2,137 (68%) | 103/178 (58%) | 175/233 (75%) |
| r or s | 287/1,021 (28%) | 31/62 (50%) | 52/71 (73%) |

For d before a, the corresponding proportions are 96% versus 28% inside a segment, 93% versus 63% across a drawing, and 94% versus 94% across a line break. The drawing comparison has only 16 r/s cases for d. The broader score is more stable.

### Does a restart behave like a new line?

Only in some respects. In consecutive rows each with one marked interruption, the **true left margin** has just 12 repeated initial glyphs in 352 comparisons, against 28.8 expected after reordering eligible rows within paragraphs. None of 4,999 shuffles went as low. Immediately **after a drawing**, there are 59 repeats in 361 comparisons versus 66.9 expected, with about 8% of runs that low. I see weak evidence for a second margin. The two resumptions also differ in the specific prefixes used, as documented in the [earlier layout test](../junctions/FINDINGS.md). Physical alignment of the right-hand segments varies. This comparison cannot rule out an effect restricted to perfectly aligned resumptions.

## Does another reader see it?

I downloaded [Takahashi's IT2a](https://www.voynich.nu/data/IT2a-n.txt) and the [basic EVA reference transliteration RF1b](https://www.voynich.nu/data/RF1b-er.txt) from [Zandbergen's transliteration catalogue](https://www.voynich.nu/transcr.html). RF combines earlier readings and has no paragraph markers, so I transferred the ZL paragraph starts by matching page and locus. IT uses its own. These are sensitivity checks on the same manuscript. The comparisons do not multiply the sample size.

| Test | ZL3b | IT2a | RF1b |
|---|---:|---:|---:|
| Readable paragraph words | 34,163 | 33,771 | 33,927 |
| Prefixed tall starts after drawings on nonopening lines | **199/199** | **204/204** | **203/203** |
| Switches between consecutive o/qo line starts | 201/230 | 204/237 | 199/227 |
| Matched d comparisons, forward / backward | 289 / 0 | 264 / 0 | 325 / 0 |
| Four-word alternations | 214 | 219 | 208 |
| Hidden drawings, words only | 49.4% | 46.8% | 47.5% |
| Hidden drawings, words and position | 54.1% | 53.1% | 52.7% |

All three have the same two bare exceptions on paragraph-opening lines, f28v.7 and f40r.8. The d comparison pairs identical remaining words in one paragraph, once after r/s and once after a longer y ending. Forward means d only after y. It counts comparisons with reused words. [Earlier work](../junctions/FINDINGS.md) shows why the zero alone is less conclusive than it seems. Alternation counts are overlapping. Opening comparisons here use all paragraph lengths. The other transcriptions give different test lines for hidden drawings, 508 for IT and 509 for RF.

## Implications

A writer could use the visible end of the word just written as a cue, switch to a small set of resumption spellings at an illustration, then resume consulting the last word. That is a feasible local operation. A copyist might adapt spelling, pick a convenient break, or preserve a model page's layout. A word generator could do the same. The test does not choose between those accounts. Speed, the order of drawing and writing, and meaning remain open.

## Files

Run with Python, NumPy and SciPy from the workspace root, e.g. `python -B replication/locate.py`. The printed outputs are saved alongside the programs. The script inputs are the project's [ZL3b file](../data/raw/zl/ZL3b-n.txt), [IT2a](IT2a-n.txt) and [RF1b](RF1b-er.txt). SHA-256 hashes are in [readers.txt](readers.txt). The statistical analyses are exploratory, including selection of features and choice of examples. Reusing a fixed split for several experiments does not provide a fresh blind test.

| Script | Result |
|---|---|
| [readers](readers.py) | [Reading sensitivity](readers.txt) · [every eligible restart](gaps.csv) |
| [breaks](breaks.py) | [Boundary and offset scores](breaks.txt) |
| [locate](locate.py) | [Predictions](hidden.csv) · [all model scores](locate.txt) |
| [bridge](bridge.py) | [Across and down the page](bridge.txt) |
| [Line order studies](ORDER.md) | [Tests of persistence](reroll.txt) |
