# How long does a word last?

[Open the line lab](line-lab.html) · [How the models work](METHODS.md) · [Previous change study](../changes/FINDINGS.md) · [Research index](../START_HERE.md)

**A model that remembers recurring pieces predicts the next form better than one that remembers only complete words.** In a separate test I gave a model the real inventory of each page and let it rearrange the text. A preference for similar pieces nearby reproduced almost all of the short runs and alternations I checked. One thing it missed was how often the same pair of edits turns up on different starting words.

The result supports a local spelling preference. It leaves open whether the underlying cause is a writing technique, vocabulary tied to a subject, grammar, a source text or some combination. The word “memory” describes information available to the program. It is not evidence about an individual writer's mental process.

## Try one continuation

Open the lab at f108v.8. The first six forms in the manuscript reduce to

```text
sheedy   keedy   teedy   keedy   keedy   keedy
```

Keep the first four words. Compare **Opening + remainder** with **No extra memory**. Among forms familiar to this model, the probability of keeping `eedy` at word five rises from 4.2% to 10.6%. The chance of `keedy` itself rises from 2.6% to 6.4%. The model has seen other pages attributed to Hand 3. It did not train on the sheet containing f108v.

This is an unusually persistent passage. The model still assigns most probability to leaving that run. The opening draw in the lab was selected to make the memory switch visible at word two. The counts below use fixed consecutive seeds and all eligible lines.

## What happens when it has to write by itself?

I used 30,916 tokens attributed to the three best represented hands. The previous study included two smaller samples as well, which is why its headline count of 689 becomes 670 here. Each of the six settings generated 32 complete samples on the original layouts. There were **no supplied manuscript words** in these runs. A slot's spelling depends in part on the preceding generated ending. Each version has the same starting draws and the same opportunities to make unfamiliar forms.

| Count across the three hands | Manuscript | No extra memory | Whole word | Remainder only | Opening + remainder |
|---|---:|---:|---:|---:|---:|
| Same reduced word twice | 439 | 157 | 406 | 365 | 423 |
| Opening changes, rest stays | **670** | 290 | 297 | **671** | 614 |
| Three consecutive forms share a remainder | 120 | 18 | 51 | 94 | 98 |
| Four consecutive forms share a remainder | 20 | 1 | 5 | 10 | 12 |
| Opening returns after a different one | 2,987 | 2,388 | 2,489 | 2,443 | 2,851 |
| Alternating openings A B A B | 418 | 250 | 271 | 261 | 364 |
| Reused two-step edit templates | **33** | 1.7 | 4.1 | 8.6 | 8.4 |

The whole-word mechanism comes close on simple repeats but misses more than half the changes of opening over an unchanged remainder. The remainder-only version gets that particular count almost exactly. Adding opening memory lets both pieces recur together more often, leaving fewer changes of opening. The best setting depends on the question.

The sampler has substantial flaws. With both parts enabled, it produced about **7,146 distinct reduced forms** against 5,075 in the manuscript. The average written word was 5.44 EVA characters against 4.98. The process for making unfamiliar forms often produces long, implausible strings. An apparent match on one count cannot make up for these differences.

[All simulated counts](simulation.csv) · [Ranges across draws](bench.txt) · [First run by line](sample_lines.csv)

## What predicts the actual next word?

In a separate test the model saw the real preceding words. I measured how much more probability each rule assigned to the actual continuation, compared with the same placement and spelling model without extra memory. Higher scores mean better predictions. Each model learned from the opposite half of the physical sheets.

| Memory rule | Bits saved per 1,000 scored choices | Whole-sheet 95% interval |
|---|---:|---:|
| Whole reduced word | 29.8 | 23.8–35.7 |
| Opening only | 21.3 | 16.5–25.5 |
| Remainder only | 41.6 | 32.7–50.3 |
| Opening and remainder separately | **57.1** | 48.2–65.6 |
| Both parts plus whole word | 58.4 | 49.4–67.2 |
| All three memory rules learned from the other hands | 57.1 | 47.6–66.3 |

The gain from separate parts over word reuse was 27.3 bits per 1,000, with a sheet interval of 22.3–32.4. Estimates in the three alternative readings were 31.9, 29.7 and 26.2. These are gains in log probability, not percentages of words guessed exactly. The 57.1-bit result corresponds to roughly a 4% improvement in the geometric mean probability per scored word.

**Scope matters.** The comparison covers 21,937 of 26,645 ordinary joins. It conditions on the target reduced form having occurred in training. The model also generates unfamiliar forms, but those carry no extra memory adjustment. In the transfer test I withheld the target hand only for the memory weights. Its underlying frequencies and spelling choices still come from other sheets attributed to that hand.

The fitted weights have a simple interpretation. When a candidate's remainder matches the previous one, its relative weight is multiplied by about 2.3. An opening match gets about 1.4. Older matches also help. These are weight multipliers before normalizing all alternatives. The program can still choose a completely different word.

[Results for all readings](fit.txt) · [Individual held-out gains](gains.csv)

## Does the exact split matter?

I gave the next model a different task. On a single page, choose which of two words belongs in which of two slots. The slots have the same positional role and the same **literal first and last glyphs**. Even the swapped version has the correct page vocabulary and all the same written contacts at word boundaries. There are 95,266 overlapping comparisons. The model can look to both sides, up to five words away without crossing an interruption.

| Parts available | Bits saved per 1,000 weighted swaps against a coin flip |
|---|---:|
| Whole reduced word | 5.4 |
| Literal opening and remainder | 3.8 |
| Final reduced glyph and everything before it | 6.6 |
| First reduced glyph and everything after it | 19.1 |
| First two reduced glyphs and everything after them | 19.4 |
| Four overlapping splits plus the whole reduced word | **27.4** |

The first and second cuts are effectively tied. Combining several cuts does better. With only page and position held fixed, the first cut scores 18.2 and the overlapping cuts score 27.2. In both controls the effect extends beyond exact word repeats.

This revises the simplest two-component interpretation. An opening and a remainder are a useful approximation. The text also favors **partial matches of different lengths**. For instance, `keedy` and `keey` share the opening k, the longer beginning k·ee, and the last y, but their whole remainders differ.

[Cut comparisons and intervals](cuts.txt) · [Tests separated by hand and by row](inventory.txt)

### What about words the model has never seen?

In 2,054 of those page-matched comparisons, both candidate reduced forms were absent from the training sheets for that hand. The model could see the two candidates and their surroundings. It had to decide which place each belonged in.

| Rule | Correct placements, with half credit for ties | Whole-sheet 95% interval |
|---|---:|---:|
| Whole word | 49.95% | 49.73–50.13% |
| Opening and remainder | 51.29% | 49.78–52.70% |
| Overlapping cuts | **55.26%** | **51.68–58.68%** |

The overlapping model also scored 54.2–54.7% in the alternative readings. It can sometimes recognize which of two unfamiliar forms belongs in a context. This is a choice between two candidates, a much easier task than inventing the missing word. Its probability estimates remain uncertain. The interval for the log-probability gain among these unusual forms includes zero in all four readings. [Matched cases](unfamiliar.csv) · [All results](unfamiliar.txt)

## How much of the pattern can arise without a forward rule?

I next rearranged complete pages with a model that scores a match equally in either direction. The strength of each preference came from other sheets. Each trial preserved the exact word inventory on that page, word positions by role and literal edge glyphs. It had no counter telling it to alternate and no list of two-step instructions. This is a diagnostic with access to the finished page. It could not write a new page from scratch.

| Count | Manuscript | Random rearrangement | Parts model |
|---|---:|---:|---:|
| Identical reduced neighbors | 439 | 337 | 438 |
| Opening changes, rest stays | 670 | 575 | 677 |
| Three matching remainders | 120 | 78 | 123 |
| Return to an opening A B A | 2,987 | 2,904 | 2,974 |
| Alternation A B A B | **418** | 393 | **418** |
| Reused two-step edit templates | **33** | 13.3 | **17.9** |

The fixed vocabulary and edge glyphs already account for much of the pattern, with 393 alternations on average. Adding measured preferences for matching at several distances brings that to 417.7 without ever specifying an alternation rule. This does not establish that the writer used the same procedure.

The earlier forward-versus-backward test tells a similar story. On the actual manuscript, a dictionary of edits learned from the other hands picked the correct pairing in 56.5% of decisive forward comparisons and 56.6% using inverse edits. In the freely generated two-part samples the same test gave 53.6% and 53.1%. The near-symmetry is reproducible, though the association in the manuscript is stronger. [Direction checks](direction.txt)

## The remaining puzzle is which forms become neighbors

A recurring two-step template means the same two exact edits are applied to at least two different starting forms. Both edits must change something and keep some part of the word. For example, three passages lead through sh → k → t on the remainders eey, edy and eedy.

| What the model is given | Mean recurring templates | Runs reaching 33 |
|---|---:|---:|
| Real page inventory and fixed outer glyphs | 13.3 | 0 of 64 |
| Also local matching of opening and remainder | 17.9 | 0 of 64 |
| Also allow overlapping split points | 20.4 | 0 of 64 |
| Also learn preferences for individual one-step edits | 23.6 | 3 of 64 |

The most generous rearrangement still tends to fall short. Adding particular edits did not improve the overall held-out swap score. The next control changes the question. For each triple A B C, keep the **actual pairs A→B and B→C**. Reconnect the right sides among occurrences of B on that page. Can this recover the patterns without using the original pairing of the two steps?

| Reading | Observed | Local parts on fixed pages | Reconnected through the same B | Reconnections at or above observed |
|---|---:|---:|---:|---:|
| ZL, split uncertain spaces | 33 | 17.8 | 26.8 | 70 / 999 |
| ZL, join uncertain spaces | 23 | 13.1 | 20.2 | 248 / 999 |
| IT | 28 | 19.5 | 27.9 | 519 / 999 |
| RF | 27 | 17.2 | 23.6 | 207 / 999 |

That closes much of the gap, particularly in IT. Reconnecting triples can create incompatible overlapping windows, so it is a local diagnostic. It does not generate an entire manuscript. The evidence for a separate stock of two-step instructions remains weak.

**My working hypothesis is that there are two distinguishable effects.** A passage favors reuse of pieces of several lengths. Within that passage some particular neighbors are also strongly preferred. Those two effects together can make a sequence look like a chain of instructions. A useful next target is to infer which previously unseen pairs will be favored on other sheets. Any proposed interpretation has to explain those specific preferences.

[Fixed-page results](fixed.txt) · [Extra spelling rules](rich.txt) · [Transcription checks](robust.txt) · [Procedures and limitations](METHODS.md)
