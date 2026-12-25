# What stays put when Voynich words change?

[See f108v](../data/raw/beinecke_half/f108v.jpg) · [All recurring two-step edits](chains_reduced.csv) · [All runs of three or more](runs.csv) · [Methods](METHODS.md) · [Research index](../START_HERE.md)

**My best lead is the part of the word that stays put.** The rest of a form can persist while its opening changes. There is also a weaker preference for an opening to come back a few words later. I can reproduce some of that predictability with a simple statistical model. I have no translation or evidence that a particular mechanical device was used.

## 1 · Can the changes themselves be read?

Take the first six words of f108v, transcription row 8, attributed to Hand 3. The three transcriptions agree on these six words. Their uncertain spaces make no difference here.

```text
Recorded   ysheedy   okeedy   oteedy   qokeedy   okeedy   okeedy
Reduced     sheedy    keedy    teedy     keedy    keedy    keedy
Opening     sh        k        t         k        k        k
Rest          eedy     eedy     eedy      eedy     eedy     eedy
```

The first three positions let us try a specific rule. Replace sh with k, then replace k with t, leaving everything else alone. I found this exact sequence on three different remainders.

| Start | Attributed hand | Recorded forms | Reduced forms |
|---|---|---|---|
| f79v.18, word 2 | 2 | sheey → qokeey → teey | **sh**eey → **k**eey → **t**eey |
| f81v.12, word 4 | 2 | shedy → qokedy → ytedy | **sh**edy → **k**edy → **t**edy |
| f108v.8, word 1 | 3 | ysheedy → okeedy → oteedy | **sh**eedy → **k**eedy → **t**eedy |

The other end can change too. In the reduced text `aiin → al → ar`, `kaiin → kal → kar` and `taiin → tal → tar` all replace the ending iin with l, then l with r. Even without stripping anything, `otol → dol → ol` on f32r.7 and `otor → dor → or` on f78r.6 have the same two instructions.

### Which part is unusual?

Across 27,683 ordinary joins, **689** have different reduced openings and exactly the same nonempty remainder. I ran two complementary tests on the same words within uninterrupted stretches.

| What the shuffle holds in place | What can move | Expected cases | Middle 95% of 1,999 shuffles |
|---|---|---:|---:|
| Every opening | Remainders belonging to that opening | 623 | 591–653 |
| Every remainder | Openings belonging to that remainder | 685 | 669–700 |

When the openings are fixed, none of the 1,999 draws reaches 689. When the remainders are fixed, about 32% do. Both controls keep the actual inventory of words in each stretch. The same asymmetry appears in IT, RF and the joined-space reading. The literal spelling yields a smaller, less consistent effect.

**The unusual part is how often these remainders sit next to each other.** Given those positions and the local inventory, the number of times the opening changes is easy to reproduce. This specifically tests the count of switches. It leaves open whether some particular switches are preferred. The six-word example is the longest in this sample, and it was selected after looking. A run of six occurs in about a quarter of shuffles that preserve each stretch and its endpoint words. The pooled result carries more weight than the standout example. [All run tests](runs.txt)

### Can you predict when to keep the remainder?

In the three largest hands, a nonempty remainder carries over to the next word in 1,108 of 25,677 eligible positions, or 4.32%. Once two consecutive words already share it, a third follows in **120 of 1,009 cases, or 11.89%**. When the two openings differ, that rises to **81 of 610, or 13.28%**.

Part of that increase is predictable from the current word alone. Common forms have common remainders. On withheld sheets, a model given the current word, hand and layout predicted 8.89% on average for those 1,009 positions. Adding whether the last word and earlier words in the stretch shared the remainder raised its forecast to 10.92%. The overall gain was only 0.40 bits per 1,000 predictions, with a whole-sheet interval of 0.02–0.81. All four readings improved a little, with the RF interval including zero.

The six-word example shows the limit. At words five and six the model gave the same 12.9% chance of continuing. The fifth continued and the sixth stopped. The model finds a tendency and still misses where this run ends. [Predictions](continuation.csv) · [Results across readings](keep.txt)

### How large is a vocabulary of changes?

I made a reversible record of each transition. To keep an instruction precise I specified which span to remove, which span to insert, and where to apply it. A whole replacement gets its own record. Repeated two-step instructions must work from different starting forms, and both steps must preserve something.

| Measure | Literal | Reduced |
|---|---:|---:|
| Different target words at ordinary joins | 5,461 | 4,426 |
| Different exact instructions, including whole replacements | 21,773 | 18,889 |
| Changes of just one grouped unit | 1,131 | 1,817 |
| Reused two-step instructions | 4 | 35 |
| Reused three-step instructions | 0 | 0 |

So this exact instruction alphabet is large. In the reduced reading, 16,991 joins lack even a common first or last unit. Other alignments might preserve material in the middle. The present measurement cannot rule them out.

Of the 35 two-step templates, 24 occur in multiple hands and 19 finish somewhere different from their starting point. The 35 templates account for only 82 occurrences among 4,084 eligible three-word windows. Swapping words on their page while holding position type and raw outer glyphs fixed gives about 14 templates. Preserving the actual A→B and B→C pairs and reconnecting them through the same B on that page gives about 28. In the other readings the latter comparison gives 24 vs 20, 29 vs 29 and 27 vs 25. There is little evidence of an extensive shared stock of longer instructions. Even shuffled data rarely contain a reused three-step instruction.

[All joins](transitions.csv) · [Literal instructions](catalog_literal.csv) · [Reduced instructions](catalog_reduced.csv) · [Literal chains](chains_literal.csv) · [Counts](moves.txt) · [Shuffle tests](paths.txt)

### Does the middle word keep any history?

I found pairs of passages where the exact same written word B occurs on two different rows of one page in the same position class. I hid which continuation belonged with which preceding word. Both possible assignments preserve the ordinary word pairs touching B. One simple guess connects the outside words whose reduced opening glyphs agree.

On f75r.11 and f75r.12, that guess works.

```text
qokeedy   dy   qokal       →   keedy   dy   kal
shey      dy   olshedy     →   shey    dy   olshedy
```

On f75r.7 and f75r.29, the same guess would confidently swap two real continuations.

```text
ytain     chedy   qokar    →   tain    chedy   kar
qokeedy   chedy   qotan    →   keedy   chedy   tan
```

In 16,095 comparisons the rule gave 3,284 right, 2,766 wrong and 10,045 ties. That is **54.3% when it chooses**, with a whole-sheet interval of 52.1–56.8%, or **51.6% with half credit for ties**. The decisive rate remains 54.1% when no entire reduced outside word can match. Tests using the interior, ending or length alone scored 49.4%, 50.7% and 49.1%. A richer cross-hand model of three-part changes gave 52.2%, falling to 49.7% where the individual parts all tied.

The distance matters less than I expected. In the same 11,434 pairs of windows extending at least two words in each direction from B, immediate neighbors scored 51.68% with ties. The three farther comparisons scored 51.28%, 51.92% and 51.58%. The nearest advantage over their mean was only 0.09 percentage points, with an interval of −0.91 to +1.33. The effect can come from a short passage sharing a preference.

A second check rearranged each continuous stretch while preserving every adjacent opening-glyph pair and both ends. I counted 3,073 returns to an opening after a different one, against 3,026 expected. Fixing the second and penultimate openings too raises the expectation to 3,042. This small residual weakens in the other transcriptions. I also tested the idea that B is assembled from the front of A and back of C, or vice versa. Among repeated reduced centres, 448 potential splices appeared against 452 expected.

[Matched examples](middle.csv) · [Scores](middle.txt) · [Distance check](span.txt) · [Order check](order.txt) · [Splice and return checks](turns.txt)

### Which way does the instruction run?

I learned edits from two hands and asked which of two actual next words belonged with each predecessor in the third hand. The two candidates had matching page, position type and literal outer glyphs. The training score excluded the exact word pair it was judging.

| Evidence used | Accuracy when decisive | Including ties |
|---|---:|---:|
| How often the forward edit occurred on other forms | 56.46% | 52.79% |
| How often the inverse edit occurred on other forms | 56.62% | 52.83% |
| Preference for forward over inverse | 51.14% | 50.52% |

These rates use different subsets when a score ties. With reduced length and both reduced edges also matched, forward frequency fell to 52.65% and the preference for forward over inverse scored 49.62%. Some edits have a directional bias in other comparisons. Here, knowing that two forms often alternate accounts for much of the predictive value. [Full tests](contest.txt) · [Tightly matched examples](choices.csv)

## 4 · Is there a shared clock or a persistent state?

I tried counters that advance with each word, each change of opening or each change of ending. I looked for cycles of two to eight beats, including whether the count continues across a drawing or a row break. A seven-beat pattern in changes of length looked promising in isolation. After allowing for all 252 cross-boundary tests, 65% of shuffled scans produced a peak at least that strong. The within-stretch scan also found no reliable common beat. Adding two strong, simultaneous rhythms to the test signals made both recoverable. Variable rhythms, uncommon periods or a different starting convention remain possible.

I then gave the predictor two possible preferences for the opening glyphs. Seeing one word updates the probability of each preference. I varied how often the underlying preference was allowed to change. The baseline already uses position, the preceding word's features and the opening two places back. Each hand is scored on physical sheets withheld from its fit.

| Assumed preference | Gain in bits per 1,000 openings | Whole-sheet interval |
|---|---:|---:|
| Usually alternates | −0.16 | −0.36 to +0.02 |
| Stays with 75% probability | +0.77 | +0.49 to +1.06 |
| Stays with 95% probability | +2.68 | +1.53 to +3.97 |
| Fixed across an uninterrupted stretch | +3.05 | +2.00 to +4.33 |

The baseline costs about **2,709 bits per 1,000 openings**. The gain is small, about one tenth of one percent. It persists across the four readings. Regrouping the fixed model's evidence within page and position type removes the gain. Extending one preference to the entire page helps Hand 1 and hurts Hand 2 in the main reading. I cannot identify a universal reset point at a drawing or row break.

This gives a plausible statistical imitation. A writer's recent choices can all reflect one local preference, so the first word can predict the third even if it did not generate the third. Topic, repeated formula, spelling habit and construction procedure could all produce such a preference. The two fitted states have no assigned meanings.

[Period tests](cross_periods.csv) · [Within-stretch tests](local_periods.csv) · [Artificial signal check](injected.csv) · [State model](states.txt) · [Where it persists](scope.txt)

## 5 · Can we build a dictionary between hands?

I hid each target's spelling and described where its occurrences fall and which kinds of words surround them. With 35 common reduced forms in each of Hands 1–3, I ranked the candidates in each other hand. These are 210 directed comparisons of **groups of occurrences**, not 210 independent translations of individual tokens.

| Information supplied | Correct first choice | In the top three |
|---|---:|---:|
| Relative frequency | 6 | 40 |
| Position on the row | 38 | 65 |
| Identities of nearby words outside the test list | 34 | 73 |
| Position and the two neighboring glyphs touching the hidden word | 89 | 146 |
| Broader neighbor and position profile | 89 | 140 |

The broader profile found `am`, `l`, `o` and `s` in all six directions. Hands 2 and 3 were easiest to match, with 49 of 70 first choices. Random labels give about 6 hits overall. Restricting label swaps to names with the same opening and ending raises that expectation to about 73, with 15 of 35 names then fixed. Much of the recoverable identity is associated with spelling.

I separately let the hands have different vocabularies. The clearest initial lead paired Hand 1's `r` with `l` in both other hands and returned the same choices on withheld sheets. The first candidate threshold had excluded Hand 1's own `l` from the reverse lookup. When I allowed it back in, both reverse matches preferred `l` in pooled profiles. Joining uncertain spaces dropped the forward Hand 1 to Hand 2 match from first to 36th. The Hand 1 to Hand 3 lead is more stable, but these short forms are sensitive to word division. I would keep them as clues to spacing and grammatical position. I would not assign them a common translation.

[Masked rankings](masked_names.csv) · [Candidate dictionary](candidates.csv) · [Third-hand checks](third_hand.csv) · [Spacing and threshold checks](sensitivity.txt)

## What I would try next

Treat the opening and remainder as two choices that can persist for different lengths of time. The first predictor above still gets to see each actual word before it predicts the next change. The stronger challenge is to let a generator run from the first word of a line, feeding its own output back in, and see whether it reproduces the shared-remainder runs, the weaker return of opening glyphs and the near-symmetry under reversal at the same time.
