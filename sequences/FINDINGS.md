# Do the pieces run out, or do recent choices persist?

**The strongest lead is that a writer could keep two recent choices in mind, one from k/t and one from ch/sh.** Short alternations occur more often than expected from ordinary word-to-word transitions. They become quite ordinary if each pair retains its own tendency to repeat. The predictive gain is modest. A preference shared by nearby words could produce the same result without a deliberate counting device.

[Every line separated into components](lines.txt) · [All four-word alternations](alternations.csv) · [Data per word](streams.csv) · [Earlier vocabulary analysis](../vocabulary/FINDINGS.md)

## A passage worth seeing

At [f43r.11](../data/raw/beinecke_half/f43r.jpg), words 2–9 of the transcription read

```text
source   ty   shol   toldy  shody  oteedy  shdy  otolol  shd
prefix   –    –      –      –      o       –     o       –
start    t    sh     t      sh     t       sh    t       sh
rest     y    ol     oldy   ody    eedy    dy    olol    d
```

The transcription gives an alternative a for the o of `toldy`. Either reading leaves the starts unchanged. All eight remainders are different. This was the longest uninterrupted alternation I found across the two families. It is memorable but weak evidence by itself. About 15% of adjacent-transition controls produced at least one stretch this long somewhere.

I looked for literal consecutive words in the same line with starts A B A B, one from k/t and the other from ch/sh, in either order. The raw count includes overlapping windows. In 999 controls, every paragraph kept the exact count of each directed neighboring start transition, the eligible positions, and the first and last starts.

| Length of exact alternation | Observed | Expected from ordinary transitions | Expected keeping each pair's own transitions and positions |
|---|---:|---:|---:|
| 4 | **214** | 162.1 | 206.5 |
| 5 | 28 | 32.2 | 45.1 |
| 6 | 7 | 5.9 | 12.5 |
| 7 | 2 | 1.2 | 3.2 |
| 8 | 1 | 0.2 | 0.9 |

No ordinary transition simulation reached 214 at length four. Among the two-pair controls, about 28% did. There were 102 and 112 four-word windows on the two sheet halves against about 87 and 76 in separate control runs. Joining uncertain spaces gives 193 against 148. The excess is concentrated at four. The last column overshoots for longer stretches. These comparisons do not establish a four-word unit. Some simulations keep the exact sequence of which family occurs where, which is information a real generator would have to supply.

## How to picture the neighbor effect

Imagine two pencil marks on a scrap, or just two choices held in memory. When writing a tall start, remember which of k or t was last used. When writing a bench start, use the ch/sh memory instead. Update only the one just used. The immediately preceding word's final glyph can separately bias which family comes next. No physical wheel or stream of dice rolls is needed for these particular operations. The experiment tests whether that rule would be useful. It does not identify the historical method, explain the endings, or imply that the writer used two physical counters.

There are 19,550 readable words with one of those four starts after the [three prefix edits](../vocabulary/FINDINGS.md), including rare endings. Comparing successive eligible starts in each paragraph, consider patterns in which the outer positions come from one family and the center from the other. These are filtered sequences and may skip words. The literal four-word test above allows no skips.

- In `k → ch/sh → ?`, when the next eligible start returns to k/t, it is k **1,235/1,763 times (70.1%)**. After `t → ch/sh`, it is k **499/934 times (53.4%)**.
- After `sh → k/t`, when the next eligible start returns to the bench family, it is sh **346/861 times (40.2%)**. After `ch → k/t`, it is sh **353/1,284 times (27.5%)**.
- Across 4,842 such three-event patterns, there are 2,947 returns to the same specific start. Holding ordinary neighboring transitions fixed gives about 2,756. Holding family positions and each family's internal transitions fixed gives about 2,943. The latter prediction is close partly because it keeps some of the returns by construction. The held-out tests below ask how useful that tendency is on other sheets.

## How well does it predict unseen words?

Among 16,384 positions with a known preceding y/n/l/r and a target in the four-start stream, predict k/t after y, ch/sh after n/l/r. This picks the family 64.2% of the time. The share of k/t is 69.9% after y, 41.0% after n, 43.4% after l and 37.3% after r. These are retrospective frequencies on a selected subset.

A strict rule that always reuses the last member of the predicted family within a line, defaulting to k or ch, scores 40.5% on the exact start. Always switching if possible scores 28.7%. Always picking k or ch within the predicted family scores 41.5%. **Automatic repetition is too simple.** Models that estimate probabilities do a little better on log loss, which rewards assigning higher probability to the actual choice.

| Information available before guessing among four starts | Accuracy | Bits lost per prediction |
|---|---:|---:|
| Hand, section, position | 35.5% | 1.943 |
| Also preceding ending | 40.0% | 1.888 |
| Also most recent eligible start | 40.5% | 1.870 |
| Use separate memory for each member choice | 41.0% | 1.865 |
| Both kinds of memory | 40.9% | 1.864 |

These forecasts fit on one 25-sheet half and predict the other in both directions. They assume that the target belongs to the four-way set. They do not see the current prefix or ending. They use a two-stage logistic model for choosing the family and then its member. The last row gains just 0.0065 bits over remembering the most recent eligible start, positive in both halves. Hand and section are statistical controls.

A second check gives the model the current family, prefix, remainder, position, previous ending and metadata, then asks whether earlier choices add anything. For k/t the last choice in the **same** family gains 0.0245 bits. The other family's last choice gives −0.0004. For ch/sh the same comparison is 0.0307 against 0.0002. The gains persist with intervening words and in both halves. Earlier members also help slightly, so two single choices do not fully describe the pattern. The last literal k/t or ch/sh glyph anywhere in nearby words gives mixed results where it disagrees with the most recent eligible start.

## Testing a shuffled inventory

The earlier grid has 9,965 occurrences, with four possible starts and twelve possible endings. I tested both streams separately, allowing a fresh initial offset for each paragraph. For the prefix test I used all 12,365 nonempty removed prefixes d, q, o, y and qo. The last is one choice here. All streams preserve reading order, ignoring words outside that stream.

| Sequence | Windows the size of one set | Windows containing every choice | Runs of three or more identical choices |
|---|---:|---:|---:|
| Four starts in the grid | 7,881 | 321 | 733 |
| Twelve endings in the grid | 3,814 | **0** | 304 |
| Five nonempty prefixes | 9,544 | 72 | 886 |

A one-of-each bag cannot produce three identical draws in a row, even across a reshuffle. [f58v.38](../data/raw/beinecke_half/f58v.jpg) contains six literal consecutive k starts in the grid, `qokar qoky keey qokol okal okor`. At [f108v.8](../data/raw/beinecke_half/f108v.jpg) five consecutive words share eedy, `okeedy oteedy qokeedy okeedy okeedy`. These examples also rule out saving the simple bag by resetting it on every line. Separate bags by ending or by start also encounter identical triples. Zero complete twelve-ending windows is not by itself surprising with unequal frequencies. Its importance is that a true one-of-each system **requires** such windows.

I also allowed multiple copies, any positive count of each symbol and any initial offset. For each possible phase I took the maximum required count of each symbol over full and partial batches. If their sum exceeds the bag size, no inventory of that size can work. No 4-, 8- or 12-piece bag explains any of the 327, 87 or 36 sufficiently long grid-start paragraphs respectively, requiring at least three bag lengths for testing. Across the nine paragraphs with 72 or more grid events, no fixed inventory of up to 24 pieces worked for starts or endings. Missing readings, skipped draws, discarded pieces, irregular refills or a different symbol definition could break this test. It rules out the literal mechanism on these readings.

A softer check asks if the next piece is more likely to be one missing recently. Comparing against random orders with the same paragraph counts, new starts after four draws occur 25.06% of the time against 25.41% expected. New endings after twelve draws occur 23.00% against 23.54%. New prefixes after five draws occur 21.91% against 21.85%. The clearest exception is the already known o/qo alternation down the left margin.

## Are there independent signals or a longer beat?

The four starts and twelve endings are strongly coupled **within** a word. In the grid, k/t appears with 873/941 aiin endings but only 269/872 ey endings. The measured dependence is 0.196 bits against 0.040 on average when reassigning the same endings among grid words on each line. All 48 combinations exist. That does not make them freely interchangeable.

I scanned repeat distances two through sixteen in twelve streams, including removed prefixes, starts, endings, word length and final glyph. A control preserves the paragraph's exact directed transitions by shuffling the order of departures from each symbol, keeping its final exit fixed except for the terminal vertex. That restriction ensures the path finishes. I compared the maximum absolute standardized deviation in 499 sets of simulations. This is an exploratory screen. The overlapping streams are randomized separately, so the scan adjustment is approximate.

The biggest excess was two events apart in the broad start stream, 33.19% same versus 31.50% expected. It does not recur reliably at four, six and eight. A synthetic four-step pattern imposed at 30% of positions peaked at four, eight, twelve and sixteen. Final glyphs showed a smaller excess at nine words that weakened when uncertain spaces were merged. There is no stable book-wide beat in these tests. More complex timing representations remain possible.

## Files and checks

Use Python and NumPy from the project root, for example `python -B sequences/bags.py`. The printed runs are saved in the corresponding text files. The primary source is the local ZL3b P0/P1 transcription used by the previous analyses. All 34,163 readable tokens were checked against the parsed source. Physical sheet halves are disjoint. The examples and choices of tests are exploratory. The control simulations make no claim about scribal speed.

| Script | Results |
|---|---|
| [tracks](tracks.py) · [bags](bags.py) | [Channels](tracks.txt) · [Bag feasibility](bags.txt) · [Runs](runs.csv) |
| [absence](absence.py) · [echo](echo.py) | [Missing pieces](absence.txt) · [Local repetition](echo.txt) |
| [coupling](coupling.py) · [quick](quick.py) | [Dependence](coupling.txt) · [Four-way forecasts](quick.txt) · [Per-choice probabilities](quick.csv) |
| [memory](memory.py) | [Conditional forecasts](memory.txt) · [All choices](memory.csv) |
| [pulse](pulse.py) · [weave](weave.py) | [Period scan](pulse.txt) · [Lag table](pulse.csv) · [Two-step breakdown](weave.txt) |
| [bursts](bursts.py) · [verify](verify.py) | [Alternations and controls](bursts.txt) · [Data and simulation checks](verify.txt) |
