# Voynich Manuscript: a low-budget attack plan

Drafted 2026-11-19. One person, one laptop, no compute budget.

## Status (2026-11-19)

Phase 0 is done and Option A has had three rounds. Run with `python -I src/phase0.py` and `python -I src/run_round.py 3`. Results are in `results/`.

**Phase 0.** All six published Voynich values reproduced (for example conditional entropy 2.318 against 2.32). The pass tolerances were chosen after seeing our numbers, so treat this as "agrees within 2-3%", not a blind test. The bench separates Latin, Italian, Naibbe and self-citation from the manuscript.

**Tournament protocol.** Pages are split alternately into a fit half and a held half. A generator learns from the fit half and writes onto the held half's layout. Each of 15 measurements is scored in units of the natural spread between two random halves of the real manuscript. The real fit half itself scores 15/15, which calibrates the test. This differs from the quire split first planned: alternate quires put Currier A and B in different halves. Pages in one quire are not independent, so the held-out check is weaker than a quire split would be.

| Generator | Passes | Table entries | Fails on |
|---|---|---|---|
| Real text (ceiling) | 15/15 | n/a | nothing |
| Glyph stream + word position | 13/15 | 5,689 | rare-word share, token order |
| Wheel, counted, line-aware | 12/15 | 3,441 | word-length spread, near-repeats, token order |
| Wheel, counted | 12/15 | 1,970 | word-length spread, type length, line ends |
| Naibbe cipher (published output) | 5/15 | 414 | rare words, edge coupling, line effects, others |
| Self-citation (published output) | 4/15 | n/a | glyph entropy, edge coupling, line effects, others |

**What this shows.** Edge coupling and the rare-word share stop being hard once the gap between words is treated as one more written symbol and each word start is chosen knowing how the last word ended. The remaining difficulty is word length, which is far more tightly controlled than any local model produces.

**What it does not show.** These are statistical models with thousands of learned entries, not procedures a scribe could run. None carries a message. Edge coupling is matched by construction in the linked models. The token-order measure is unstable at half-manuscript size. Each generator was run with two seeds only.

### Round 4: can a passing wheel carry a message?

Run with `python -I src/run_round.py 4`. Code in `src/cipher.py`.

The cipher: some slots of each word are "message slots". Their contents spell one plaintext letter through a key; the other slots are the scribe's free choice. Very common slot contents are nulls that carry nothing. Plaintext was Pliny in a 19-letter alphabet; the key was built from Caesar's letter frequencies. Every variant decrypts exactly.

| Variant | Letters per word | Passes |
|---|---|---|
| Wheel, no message | 0 | 12/15 |
| Message in core slots | 0.74 | 12/15 |
| Message in core slots, random letters | 0.75 | 12/15 |
| Message in tail slots | 0.68 | 10/15 |
| Message in prefix + core | 1.00 | 10/15 |
| Message in whole word | 1.00 | 5/15 |
| Two letters per word | 1.69 | 5/15 |

So the 15-measurement fingerprint cannot tell a meaningless wheel from one carrying about three-quarters of a Latin letter per word. Pushing capacity up breaks it: using the whole word collapses the rare-word share, the same way Naibbe fails.

### A measurement that does tell them apart

Run with `python -I src/slot_order.py`. A letter cipher must leak the plaintext's letter order into its message slots: the core of one word predicts the core of the next. The "bypass" test asks whether that link exists beyond what passes through the word boundary, keeping page vocabulary, line position, the boundary link and the prefix-core habit fixed.

| Text | Direct core-to-core link (bits) | z |
|---|---|---|
| Real manuscript, held half | 0.041 | 15 |
| Real manuscript, fit half | 0.046 | 14 |
| Wheel, no message | -0.002 | -1 |
| Cipher in core, random letters | -0.002 | -1 |
| Self-citation (published) | 0.010 | 4 |
| Naibbe (published) | 0.010 | 4 |
| Cipher in prefix + core, Latin | 0.044 | 19 |
| Cipher in core, Latin | 0.187 | 71 |

The manuscript has a direct, directional link between the cores of neighbouring words. It replicates in both halves, is not repetition (identical cores follow each other only 3-8% more than chance), and is unchanged when uncertain spaces are joined or dropped. Neither meaningless generator tested reproduces it. It is about a quarter the size a dense Latin cipher in the core would leave.

This is not evidence of meaning. It shows that the three meaningless generators tried here lack a property the text has, and that message-driven ones have it. Untested alternatives include a wheel whose link carries more of the previous word across the gap, and any scribal habit of ordering word types. The slot definitions are mine, and I have not searched the literature for this specific test.

### Round 5: trying to kill the link

Run with `python -I src/kill_test.py` and `python -I src/kill_generators.py`.

**Correction to the table above.** The "bypass" null swaps words between lines of a page, so it also counts lines that simply prefer one word type. Under a stricter null (interior words only, shuffled within their own line) the picture is:

| Text | Link at 1 word apart | 2 apart | Direction (asymmetry) | Given how word t ends |
|---|---|---|---|---|
| Real, held half | 0.051 (z 12) | 0.010 (z 2) | 0.018 (z 10) | 0.023 (z 4) |
| Real, fit half | 0.057 (z 13) | 0.011 (z 3) | 0.019 (z 9) | 0.025 (z 4) |
| Wheel, no message | 0.013 (z 4) | 0.001 | 0.005 (z 2) | -0.003 |
| Wheel, ending colours whole next word | 0.016 (z 6) | -0.001 | 0.008 (z 4) | -0.017 |
| Wheel, tail colours whole next word | 0.021 (z 7) | -0.004 | 0.008 (z 4) | 0.000 |
| Cipher in core, Latin | 0.195 (z 56) | 0.023 (z 6) | 0.044 (z 19) | 0.156 (z 29) |

So the part that bypasses the word ending is about 0.024 bits at z 4 per half, roughly half of the 0.041 at z 15 first reported. The total adjacent-word link (0.05 bits) is solid.

**What failed to explain it.**

- Lines or paragraphs with their own vocabulary: held fixed by the null.
- Line-edge words: excluded.
- A drift along the line: that would show equally at two words apart; it is five times weaker there.
- Uncertain spaces: same result joined, split, or dropped.
- Repetition of the same core: the link is unchanged when identical pairs are removed.
- Passing through the previous word's ending or whole tail: wheels built that way reach 0.016-0.021, about a third of the real value, and under half the asymmetry.
- Published self-citation and Naibbe texts: about 0.010 under the page null.

A wheel fitted directly to core-to-core pairs overshoots (0.126), because the fitted table also absorbs page-level vocabulary. It is not a calibrated explanation.

**What the link looks like.** It follows the wheel's own features, which a letter cipher with an arbitrary key does not:

- Alternation: bench words (`che`, `she`) and gallows words (`k`, `ke`, `kee`) follow each other more than chance in both directions; bench after bench is avoided.
- Gradation: `kee` then `k` occurs 153 times against 69 for the reverse; `she` then `kee` 82 against 32.
- Two bits (has a gallows, has a bench) carry 0.012-0.017 of the 0.05 bits in the real text, against 0.002 of 0.195 in the Latin cipher.

**Reading.** The manuscript has a short-range, directional ordering of word types that none of the meaningless generators tried here produces. Its shape argues against the specific cipher family built in round 4 with an arbitrary key. It is equally what a rhythmic writing habit, a systematic cipher, or a language would leave. Not yet checked: whether this alternation and gradation are already described in the literature.

### Literature check (2026-11-19)

The general result is already known. The specific pattern I did not find, but the search had gaps.

**Already published**

| Finding | Source | Relation to ours |
|---|---|---|
| Word-to-word dependency across the gap is stronger than in four comparison languages; 78% of it disappears when word order is shuffled; slot-based generators reach only 29-36% of the real value | Parisel 2026, arXiv 2604.19762 | Same phenomenon, measured on the glyphs either side of the gap. His "about a third" for slot generators matches our wheels independently |
| Some word pairs occur far more in one order than the reverse ("skewed pairs"); more than in shuffled text, less than in natural language | Caruana, Layfield & Abela 2022 | Same directionality, at whole-word level, window of 3, whole-text shuffle |
| `or aiin` is much commoner than `aiin or`; proposal to group words by position in such pairs | Emma May Smith, voynich.ninja, 2016 | Earliest statement of the idea I found |
| Last glyph of a word constrains the first glyph of the next | Smith & Ponzi 2019, Cryptologia | The ending channel, which carries about half of our link |
| Runs of the same gallows (`k k k`, `t t t`) are far commoner than chance | nablator, voynich.ninja, 2023 | Uses a whole-text null. With line contents held fixed we find this small (`k` after `k` 1.09x, `t` after `t` 1.18x) |
| Adjacent words tend to resemble each other | Timm 2014; Timm & Schinner 2019 | The basis of self-citation, which does not reproduce the directional part |
| Tables of consecutive word pairs; similar words have similar neighbours | Stolfi 1997 | Raw material for all of the above |

**Not found in what I could read**

- The alternation between bench words and gallows words, with bench after bench avoided.
- The gradation (`kee` then `k`, not the reverse).
- The split of the link into a part that passes through the previous word's ending and a part that does not.
- The check that the link is gone two words apart once each line's contents are held fixed.

**Gaps in the search.** Most replies in the relevant voynich.ninja threads are hidden from guests. Stolfi's notes returned an access error. I did not locate Emma May Smith's blog post on gallows sequences. About ten searches in all, so "not found" is weak evidence of novelty.

### Mapping by hand, section and language

Run with `python -I src/map_link.py`. Hands are the `$H` values in the transliteration's page headers (five hands; I take these to be Davis's scribes but did not verify it in the format documentation). Hand and language are confounded: hand 1 wrote all of language A.

| Unit | Adjacent pairs | Link, equal-size samples (bits) | Bench next to gallows, observed / chance | Same class adjacent, observed / chance |
|---|---|---|---|---|
| Whole text | 22,116 | 0.039 | 1.15 (z 14) | 0.92 (z -8) |
| Hand 1 (language A) | 5,939 | 0.020 | 1.10 (z 4) | 0.93 (z -4) |
| Hand 2 | 6,916 | 0.052 | 1.19 (z 9) | 0.89 (z -6) |
| Hand 3 | 8,113 | 0.059 | 1.15 (z 8) | 0.95 (z -3) |
| Herbal A, hand 1 | 4,189 | 0.015 | 1.09 (z 3) | 0.92 (z -4) |
| Pharma A, hand 1 | 1,623 | 0.043 | 1.13 (z 3) | 0.94 (z -1) |
| Herbal B, hand 2 | 1,567 | 0.055 | 1.24 (z 5) | 0.91 (z -2) |
| Bio B, hand 2 | 4,008 | 0.057 | 1.17 (z 7) | 0.87 (z -6) |
| Text B, hand 2 | 1,275 | 0.042 | 1.22 (z 4) | 0.95 (z -1) |
| Stars B, hand 3 | 7,229 | 0.068 | 1.15 (z 8) | 0.95 (z -3) |
| Meaningless wheels (6 runs) | n/a | n/a | 1.00-1.03 | 0.99-1.02 |

The equal-size link figures have a spread of about 0.02 between samples, so only the herbal A value is clearly lower. The bits are not normalised for how varied each unit's cores are, which may explain some of that gap.

**Findings**

- **Alternation is everywhere.** In all nine units a word with a bench glyph and a word with a gallows glyph are neighbours 9-24% more often than chance, and two words of the same class are neighbours less often than chance. None of the meaningless wheels shows it, including those whose link passes through word endings.
- **It is not one scribe's quirk.** All three main hands show it at similar strength (1.10, 1.19, 1.15). Hand 2 may be somewhat stronger than hand 1 (about 2.7 standard errors).
- **The overall link is weakest in herbal A** and three times stronger in the stars and bio sections. Pharma A, by the same hand as herbal A, is in between, so this is not purely a per-hand effect.

**Corrections to Round 5**

- **Direction is mostly drift along the line, not sequence.** The asymmetry does not fade with distance: 0.021 bits one word apart, 0.010-0.011 two apart, 0.012-0.020 three apart, 0.013-0.027 four apart. Round 5 called the link "directional"; the adjacent-word part that survives is the symmetric alternation.
- **`sh` words before gallows words is positional.** The share with `sh` first is 0.58-0.61 one word apart and 0.61-0.63 three apart. The `she` then `kee` example in Round 5 reflects where these words sit in a line.
- **Gradation is weak.** Among neighbouring gallows words the e-count falls in 61-63% of cases, but the meaningless wheels already give 53-58%, and three words apart the real text still gives 53-57%.

**Reading.** What survives every control is one specific, symmetric regularity: neighbouring words tend to differ in class. It is shared by all hands, so it belongs to the system or to something all the scribes had in common. People inventing "random" sequences are known to over-alternate, so a shared human habit fits as well as a linguistic or cipher structure does.

### Round 6: can one habit reproduce the link?

Run with `python -I src/habit_rule.py` and `python -I src/link_rank.py`.

**The class-to-class table.** Observed over chance, whole text, interior words. N neither, B bench only, G gallows only, X both.

| Word t \ word t+1 | N | B | G | X |
|---|---|---|---|---|
| N | 1.13 | 1.08 | 0.81 | 0.87 |
| B | 0.97 | 0.78 | 1.27 | 1.04 |
| G | 0.97 | 1.03 | 0.99 | 0.98 |
| X | 0.95 | 0.76 | 1.13 | 1.15 |

"Avoid the previous word's class" is wrong as a general description: N and X words cluster with their own kind, and what follows a gallows word is unconstrained. The action is after a bench word: another bench word is avoided (0.78) and a gallows word favoured (1.27). This is confined to immediate neighbours: two words apart, bench after bench is 1.10 and gallows after bench 1.01.

**How many patterns.** The departure from chance in the 30 x 30 core-to-core table splits into independent patterns; a pattern counts if it beats 95% of shuffled texts.

| Text | Patterns above noise | Largest |
|---|---|---|
| Real, held half | 2 | 17.5 (next 9.9, noise 8.6) |
| Real, fit half | 2 | 19.7 (next 9.3, noise 8.6) |
| Wheel, no rule | 2 | 11.1 |
| Latin cipher in core | 7 | 28.8 |
| Random-letter cipher in core | 1 | 9.0 |

The real link is essentially one pattern, the same in both halves: a bench word with an `e` (`che`, `she`, `chee`, `shee`) is followed by a word whose core starts with a gallows (`k`, `ke`, `kee`, `kch`, `te`). A Latin message through an arbitrary key leaves seven.

**One-parameter rules**, strength set from the fit half, scored on the held half (mean of 3 seeds):

| Wheel plus rule | B then B | B then G | Link (bits) | Bypassing the ending |
|---|---|---|---|---|
| Real, held / fit half | 0.77 / 0.78 | 1.25 / 1.27 | 0.051 / 0.057 | 0.023 / 0.025 |
| No rule | 0.94 | 1.04 | 0.013 | -0.003 |
| Avoid previous class (generic) | fitted strength is zero | | 0.013 | |
| After a bench word, avoid a bench word | 0.84 | 1.08 | 0.019 | -0.002 |
| Same, but switch to a gallows word | 0.81 | 1.09 | 0.022 | 0.001 |
| After a bench word with `e`, half the time start the next core with a gallows | 0.76 | 1.23 | 0.039 | 0.015 |

All keep 12/15 on the bench.

**Result.** The link is killed to about three-quarters. A meaningless wheel with one extra habit, one number, reaches 0.039 of the real 0.051-0.057 bits, matches the bench-row figures, and has the same one-pattern shape. What it misses is the row for words with both a bench and a gallows.

**Caveat.** The last rule's shape was chosen after seeing the pattern in the whole text. Only its strength was fitted on half. It shows the link is simple enough to be a habit; it does not show that it is one.

**Where this leaves Option A.** The 15-measurement fingerprint cannot separate message from no message (round 4). The word-to-word link, the one measurement that could, turns out to be one simple pattern that a habit reproduces. Nothing in the text statistics so far requires a message, and nothing excludes one. By the plan's own decision rule this points to Option C, the test of text against pictures, as the independent check.

### Option C: text against drawings

Protocol in `option_c/PROTOCOL.md` (written before coding). Codes in `option_c/codes_frozen_2026-11-19.csv`. Run with `python -I src/option_c_test.py`; pipeline check with `--selftest`; sensitivity with `python -I src/option_c_power.py`.

**What was done.** 110 single-plant herbal pages (folios 1-57) were coded by Claude from medium-size scan images for nine features: root type, leaf shape, leaf position, flowers, flower colour, stems, root paint, blue paint, red paint. The analysis was fixed first and shown to find planted links and to find nothing in random codes. Two tests were added to the protocol after the pipeline check and before coding.

**Result: nothing.** 85 pages in the main group (language A, hand 1); the similarity tests also use the 25 language B pages.

| Test | Observed | Chance | p (shuffle) | p (rotation) |
|---|---|---|---|---|
| Similar drawings, similar words (correlation) | +0.061 | 0 | 0.13 | 0.10 |
| Same, using word parts | +0.033 | 0 | 0.30 | 0.29 |
| Drawing match among 3 nearest pages by words | 0.505 | 0.499 | 0.27 | 0.24 |
| Word-feature pairs with |z| >= 3 (185 words x 13 features) | 8 | 6.5 | 0.34 | 0.38 |
| Largest |z| among those pairs | 3.70 | n/a | 0.61 | 0.59 |
| Core-feature pairs with |z| >= 3 | 1 | 1.9 | 0.85 | 0.84 |

**How much this null is worth: little.** In the sensitivity run, a planted word-feature link was found at p < 0.01 in 0-8% of trials at 50-80% fidelity and in 33% of trials at 90% fidelity, and never for words on only 8-12 pages. The test could have caught a near one-to-one link between a common word and a coarse feature. It could not have caught anything subtler.

**Limits of the coding.** One coder, one pass, no consistency check. Images were about 547 x 769 pixels. Judgements of "red" paint against brown or orange were inconsistent across pages. The root categories `thick`, `fibrous` and `flat` overlap. A few pages show two plants and were coded for the larger one.

**Where the whole project stands.**

1. The bench reproduces the published statistics and separates Latin, the Naibbe cipher and self-citation from the manuscript.
2. A wheel with a boundary link matches 12-13 of 15 measurements; the published generators match 4-5.
3. A wheel carrying about 0.74 Latin letters per word is indistinguishable from a message-free wheel on those measurements.
4. The manuscript has a short-range word-to-word link that the published generators and plain wheels lack. It is essentially one pattern (a bench word with `e`, then a gallows word), present in every hand, and a single added habit reproduces about three-quarters of it.
5. No detectable link between words and coarse drawing features, from a test with low power.

Nothing found requires a hidden message, and nothing found excludes one.

### Overnight session (unsupervised)

Full write-up in `REPORT.md`. In brief:

- No word-by-word copying from the line above (`src/vertical_echo.py`).
- Nearby lines reuse identical words and near-copies; Latin, German and Italian reuse only identical words; the Naibbe cipher erases reuse (`src/locality.py`).
- Near-copies differ anywhere in the word, not at endings (`src/edit_position.py`).
- A wheel whose glyph preferences drift per page reproduces the reuse-by-distance curve with one parameter, keeps the one-off words and scores 13/15; a wheel that copies recent words loses the one-off words (`src/drift_wheel.py`, `src/echo_wheel.py`).
- The drift follows the physical sheet, not reading order (`src/bifolio.py`).
- A word space shows dialect, paragraph-first-line and section axes, nothing grammatical (`src/word_space.py`).

### Where the drift sits, and whether any part of the word is exempt (2026-11-20)

**Levels** (`src/drift_levels.py`). Share of the real page-to-page variation in glyph make-up, after subtracting chance: dialect 26%, hand within dialect 8%, section within hand 11%, sheet within section 32%, page within sheet 23%. Overlap is credited top-down, and dialect A is one hand.

**Slot stability** (`src/slot_stability.py`). Idea: a slot that carries a message cannot wander with the scribe, because the plaintext fixes its make-up. Drift is how much the sheet tells you about a slot's content, beyond chance, as a share of the slot's variety, inside one dialect, hand and section.

| Text | Free slots | Slots 3-6 |
|---|---|---|
| Control: drifting wheel, no message | 1.0-1.9% | 1.3-2.1% |
| Control: drifting wheel, Latin in slots 3-6 (0.73 letters per word, decodes exactly) | 0.6-2.1% | 0.3-0.5% |
| Real manuscript | 0.6-1.7% | 0.9-1.9% |

By group of slots: with the message, the core drifts 0.6% against 1.3-1.4% for prefix and tail. In the manuscript prefix, core and tail drift 1.5%, 1.8% and 1.9%.

- No slot and no group of slots in the manuscript is exempt from the drift. It looks like the no-message control.
- The least drifting slot is slot 0 (`q`, 0.6%). It is a yes/no choice, and it is the slot most governed by how the previous word ended (8.4% of its variety), so it is a poor candidate.
- Side result: the A/B dialect difference sits mostly in slot 7 (`d`/`s`, 11.4% of its variety), then slot 8 (3.9%).

Limits: the control message was dense (0.73 letters per word in fixed slots). A much thinner message, or one spread across the whole word, would not show. The detection threshold was not measured.

### Could a message sit across words? (2026-11-20)

Run with `python -I src/multiword.py`.

**Line-initials (an acrostic).** For lines after the first in each paragraph, does the first glyph group of one line help predict the first of the next? Chance is the same lines shuffled within their paragraph.

| Sequence | Link, 1 line apart | Same initial vs chance | Link, 2 apart | Same initial vs chance | Link, differing pairs only |
|---|---|---|---|---|---|
| Real line-initials | 0.124 bits (z 19) | 0.53x | 0.028 (z 4) | 1.31x | 0.083 (z 11) |
| Latin letters laid in as an acrostic | 0.142 (z 26) | 0.80x | 0.023 (z 4) | 1.02x | 0.128 (z 24) |
| Ordinary Latin text, first letter of each line | -0.012 | 1.01x | 0.010 | 1.19x | -0.010 |
| Wheel, no message | 0.000 | 0.97x | 0.002 | 1.04x | -0.003 |

- The line-initials are a structured sequence, about as strongly linked as a Latin acrostic would be. Nothing like it appears in ordinary text or in the wheel.
- Its shape differs from Latin letters. Consecutive lines start with the same group about half as often as chance (`q` then `q`: 18 seen, 70 expected), and the same group returns two lines later more than chance. That is an A-B-A alternation.
- Beyond avoiding repeats there are favoured successions with a direction: `o` then `q` 113 against 73 reversed, `d` then `q` 115 against 64, `q` then `ch` 57 against 25.
- It is specific to the very first group of the line: the last group of the line (0.006 bits) and the first group of the second word (0.006) show nothing.
- By unit: herbal A, hand 1: 0.189 (z 15); bio B, hand 2: 0.178 (z 10); herbal B, hand 2: 0.135 (z 3); stars B, hand 3: 0.078 (z 3).

Two readings, not separated: a scribe varying how lines begin (people over-alternate when they try to vary), or a short text spelled down the left edge. Not yet checked against the literature; "downward" positional effects were reported by Feaster in 2022 and may include this.

**Word lengths.** Link between one word's length and the next: manuscript 0.022 bits, Latin 0.012, German 0.011, wheel 0.001. Small, and gone two words apart. Not a length code.

**Pairs of words.** From earlier rounds: adjacent words are linked by about 0.05 bits, almost all of it one pattern, gone two words apart. A code built on pairs would link them far more strongly.

### Line openings: habit or text? (2026-11-20)

Run with `python -I src/line_initials.py`. 484 paragraphs, 2,870 lines after each paragraph's first.

**Literature.** A forum thread from April 2026 (voynich.ninja, thread 5644, by JoJo_Jost) reports that the first glyph of each line is statistically anomalous, that removing it leaves an ordinary word, that seven glyphs open 85% of lines, and that the mix differs by section. Its opening post does not examine the sequence from one line to the next; most replies are hidden from guests. Currier (1976) reported that repeats never run from the end of one line into the start of the next.

| Test | Result |
|---|---|
| A. Replication | Link 0.144 bits (z 13) in one half, 0.095 (z 9) in the other. Same opening as the line above: 0.49x and 0.57x chance |
| B. Passed on through the previous line's ending? | No. Line ending to next opening: 0.000 bits. Opening to next opening, given the ending: 0.131 (z 11) |
| C. Is the opening an added letter? | Often. First words of lines are ordinary mid-line words 65% of the time as written and 80% once the first group is removed (second words: 87% and 65%). But the link is just as strong where the opening is not added (0.134, z 15) |
| D. Drift between sheets | Line opening 3.4% of its variety (z 16); first group of the second word 2.1%; last group of the line 2.2%. The opening drifts most |
| E. Real letter sequences | Latin, Italian and German letters repeat at once 0.58-0.61x chance and are linked by 0.47-0.62 bits. Latin squeezed into the openings' alphabet: 0.79x and 0.130 bits. Real openings: 0.53x and 0.124 bits |
| F. Beyond a one-step rule? | Little. The same opening returns two lines down 1.31x chance; a chain knowing only the one-step odds gives 1.22 ± 0.07 |
| G. Look-alikes | `ch` after `sh` or the reverse: 4 seen, 14.4 expected. Different gallows, `d`/`s`, `o`/`y`: near chance |

**Reading: a habit, not a text.**

- A message should not drift with the scribe; the line opening drifts more than any other position measured (D).
- The profile fits neither kind of text. One letter per symbol would give four to five times the link. Many letters per symbol would give far weaker avoidance of repeats (E).
- It is a one-step rule (F), and it treats the look-alike pair `ch`/`sh` almost as a repeat (G), which is a visual rule. That last point rests on small counts.

The simplest description: when starting a line, the scribe avoided starting it like the line above, sometimes by adding a letter and sometimes by choice of word.

**Two things this adds to how the text was made.**

- The scribe looked at the line above when starting a line, to differ from it. The self-citation account predicts similarity in that position; the manuscript shows the opposite.
- The link between a word's ending and the next word's start (0.18 bits inside a line) is zero across a line break. Each line starts fresh. This agrees with Currier's observation that the line is a unit.

### Ink and layout from the scans (2026-11-20)

Code: `src/ink_browser.js`, run in a browser on the archive.org page images because this project's Python has no image library. 22 dense text pages from the last section (scan leaves 182-204, leaf 184 dropped), 1,009 lines. These numbers were produced in a browser session and are not saved as result files.

**Ink darkness: not measurable from these scans.** Each word's ink was compared with the vellum around it. The result is dominated by shading near the binding: on left-hand pages the last words of a line read 17-29 levels fainter than the line average, on right-hand pages the first words read 11-22 levels fainter. Real ink variation between words is under 10 levels. Two apparent findings were this artifact and are withdrawn: "the line-opening glyph is darker than the rest of its word" (+33 on one side of the book, +2 on the other) and "there is a wider gap after the first word".

**Layout, mid-line only** (the middle of the line is consistent across left and right pages):

- Left margin: straight to within about 2 px (a tenth of the line spacing) once the page tilt is removed.
- Line spacing: varies by about 16% of its average, some of which is detection error. That does not look like text written on ruled lines.
- Columns: word starts sit within 2 px of a word start in the next line 11.1% of the time, against 7.3% when one line is slid sideways. Two, three and five lines away the figure is 10.3%, 9.6% and 8.4%. So there is mild vertical alignment that fades slowly, as a shared margin and a slightly uneven page would give, and nothing specific to neighbouring lines. A first measurement did show a neighbour effect (13.3% against 9.9%); it came from tall glyphs and tails crossing into the next line's band and went away when only the centre of each line was used.

**What would be needed for a real ink study.** Evenly lit, higher-resolution images (the Beinecke originals), the published word boxes from voynichese.com to tie each blob to a transliterated word, and ideally the 2014 multispectral images, which can separate inks.

### Ink sequence on high-resolution pages (2026-11-20)

Question: was some of the text written in a separate pass (a message first, filler later, or the reverse)?

Data: ten pages of the last section, f103r to f107v, from the Yale library's image server (about 2,700 x 3,800 px each, 23 MB in all), in `data/raw/beinecke/`. Pillow and NumPy were installed for this. Scripts: `src/ink.py` (measure a page), `src/ink_tests.py` (tests), `src/ink_standouts.py` (picture sheets). 460 lines, 5,858 words measured. All tests use interior words only, two in from each end of the line.

**Method.** Each pixel is divided by the vellum brightness around it, the page is straightened, each line is followed across the page, words are cut at gaps, and a word's ink density is taken from its darkest quarter of stroke pixels. Checked by eye on an annotated crop.

| Test | Result |
|---|---|
| Neighbouring words alike in ink | Correlation 0.771; 0.639 ± 0.006 if words are shuffled within their line |
| Shape of word-to-word changes | Skew +0.51, and 253 sudden darkenings against 179 sudden palings: gentle fades with re-dips |
| Across a line break | No step (-0.006 ± 0.004): the pen was not routinely re-dipped at line starts |
| Words standing out from both neighbours | 32 dark and 16 pale of 3,093, against 68 ± 8 and 82 ± 8 when shuffled |
| What the stand-out words are | Shorter than average (median width 102 and 88 px against 137), no tighter spacing, baseline 2.0-2.7 px off against 1.5 |
| Opening third of a word against the rest | Mid-line +0.005. First word of line: +0.012 on rectos, -0.010 on versos, so no consistent effect |

**Looking at the stand-out words** (`results/ink/standouts_dark.jpg`, `standouts_pale.jpg`). The dark ones are ordinary words in the same hand, many with a visible ink blot or filled loop, several of them short words such as `or` and `ol`. The pale ones are mostly thin-stroke words or a pen running dry. Five or six of the 48 strips are not words at all (the page's top edge, slivers). Nothing looks like a different hand, a different letter style or extra care.

**Reading.** On these ten pages the ink behaves like one continuous pass in reading order. There is no sign of a subset of words written at another time.

**Limits.**

- One section, probably one scribe, ten pages.
- A second pass with the same ink and a similarly loaded pen would not show. The count of stand-out words alone cannot exclude a sizeable minority of such words.
- Measurement scatter from within-word comparison is 0.022, which would give about 2 stand-outs of each kind if the ink were perfectly smooth. The rest are real ink differences (blots, re-dips, stroke weight), not noise.
- Tying measured words to transliterated words failed: `src/ink_align.py` pairs under half the words (width against expected width correlates only 0.71). So the stand-out words could not be named or corrected for which glyphs they contain.
- Line ends are still unusable: the last word on right-hand pages reads far too dark (page edge).

### Ink map of the whole book (2026-11-20)

Question: do pages written together share an ink signature, and does ink follow the sheet as the text habits do?

Data: 179 single-page images at 1,400 px width from the Yale library (103 MB, `data/raw/beinecke_half/`). Foldout images were skipped. Scripts: `src/ink_map.py` (one signature per page), `src/ink_map_tests.py` (comparisons). 176 pages have both a signature and page data.

**Signature.** Lighting is flattened per colour channel. Pixels are kept if they are dark, brown (green and blue paint fail a colour test), away from the page edges, and inside text-like texture. From the darkest 30% of those: density, and how much red and blue the ink passes relative to green. Checked by eye on three pages: text dominates, but ink outlines of the drawings are included. Halving the resolution leaves the page ranking almost unchanged (correlation 0.995 for density, 0.92-0.97 for colour, on ten pages).

**Controls.** Left and right pages differ by 0.13-0.20 standard deviations. Vellum colour and page side explain 14-27% of each ink feature. The measured vellum colour is most alike between facing pages, which are photographed together, so it mostly reflects the photography and is not a good control for the skin itself.

**Ink distance between pages** (same section, dialect and hand; smaller is more alike):

| Page pair | Pairs | Ink as measured | Vellum effect removed |
|---|---|---|---|
| Two sides of one leaf | 80 | 1.39 ± 0.09 | 1.57 ± 0.10 |
| Same sheet, same face | 75 | 1.28 ± 0.09 | 1.55 ± 0.11 |
| Same sheet, opposite face | 74 | 1.38 ± 0.09 | 1.56 ± 0.11 |
| Facing pages, different sheets | 43 | 1.56 ± 0.13 | 1.65 ± 0.16 |
| Same quire, otherwise | 700 | 1.62 ± 0.03 | 1.83 ± 0.04 |
| Different quire | 3,741 | 1.62 ± 0.01 | 1.90 ± 0.02 |

- **Ink follows the sheet.** Leaves that share a sheet are closer in ink than other leaves of the same quire, by 0.29 (z 3.3 against shuffling sheets within quires; 0.26 and z 2.8 with the vellum effect removed).
- **It is not a photography effect.** Facing pages on different sheets, which were photographed together, are no closer than the rest of the quire, and partner leaves of a sheet sit far apart in the bound book.
- **Same pattern as the text.** Glyph make-up gave: same sheet 0.926, facing pages 0.911, rest of quire 0.887.

**Ink against text habits, pages on different sheets.** No relation: the correlation between ink distance and glyph-profile distance is +0.02 to +0.04 (z under 1), within quires or across them. So there is no sign of a shared clock running through both, and I did not attempt to put the sheets in order.

**Reading.** The physical evidence agrees, modestly, that the sheet is the unit of production. It cannot say more than that, because two explanations are not separated: pages of a sheet were written in one sitting with one ink, or ink simply looks alike on one piece of skin. The missing link to text habits fits the second as well as it fits a noisy measurement.

**Limits.** Drawing outlines are mixed into the signature. One measurement per page. The sheet effect was not broken down by feature (density against colour). Foldouts are missing.

### Shrinking the wheel (2026-11-20)

Question: how small can the generator get and still pass, and is it small enough for a person to follow?

Scripts: `src/compact_wheel.py` (run it to reproduce the last table below), `src/recipe.py` (writes `RECIPE.md`).

**The compact form.** The big wheel keeps a separate table for every combination of place in line, current glyph group and number of groups written (3,441 entries). The compact wheel splits that into: START (first group of a word, given how the last word ended), NEXT (what follows each group), a separate NEXT for a word's second turn of the wheel, LENGTH (ten multipliers on stopping and on going round again, by groups already written), and LINE (about a dozen endings and openings favoured or avoided at line edges). A word may go round the wheel at most twice.

**What each part buys** (word-length spread, in units of natural spread; lower is better): one table for both turns 19; own table for the second turn 10; plus length-dependent "go round again" 6; big wheel 2.9. Allowing unlimited turns gives 29, and allowing only one turn makes words far too short.

**Score against size** (held-out half, 3 seeds):

| Version | Entries | Passes |
|---|---|---|
| Real text (ceiling) | n/a | 15/15 |
| Big wheel | 3,441 | 12/15 |
| Compact, full tables | 1,280 | 11/15 |
| Compact, chances out of 100 (drops anything under half a chance) | 898 | 11/15 |
| Compact, 700 most-used moves | 722 | 11/15 |
| Compact, two dice (chances out of 36) | 720 | 6/15 |
| Compact, 315 most-used moves | 349 | 5/15 |
| Compact, 200 most-used moves | 243 | 1/15 |
| Compact, 110 most-used moves | 172 | 0/15 |

- **A 3.5-fold shrink costs one point.** About 900 numbers do nearly what 3,441 did. The compact versions still fail word-length spread (4.5 to 6 units), near-repeats and type length.
- **There is a floor near 700.** Below it the text becomes too predictable and loses its one-off words. In the manuscript, 110 moves cover 80% of everything written, 201 cover 90%, 315 cover 95% and 697 cover 99%, out of 1,491 distinct moves. The rare 5% cannot be dropped.
- **Storing "general preference plus exceptions" does not help much** (1,280 down to 800-990), because most entries are genuine exceptions.
- **Adding page drift to a dice-sized table does not rescue it** (8/15 with two dice).

**Reading.** I could not get this to a one-page recipe. The smallest faithful version is two to three pages of odds, roughly twice the Naibbe cipher's 414 table entries. That is too much to follow mechanically while writing fluently, and the right size for an internalised skill, like the spelling conventions of a script one has learned. A cleverer description than "what follows what" might be much smaller; I have not found one.

`RECIPE.md` holds the 972-number version fitted to the whole text, with the procedure and all tables.

### The scribes compared (2026-11-20)

Question: do the scribes share one set of rules with personal settings, or use different rules?

Script: `src/scribes.py`. Each main scribe's sheets are split in two. A compact wheel learns from one half and reads other text; the score is surprise in bits per move (per glyph group or stop), lower meaning better prediction. Hands are the `$H` values in the transliteration.

| Hand | Words | Sheets | Wrote |
|---|---|---|---|
| 1 | 10,425 | 27 | dialect A: herbal, pharma |
| 2 | 10,374 | 11 | dialect B: bathing, herbal, text |
| 3 | 11,676 | 8 | dialect B: recipes (plus two pages labelled A) |
| 4 | 366 | 2 | astronomical, cosmological |
| 5 | 862 | 2 | dialect B: herbal, text |

**Surprise, bits per move** (rows: whose sheets the wheel learned from; columns: whose other sheets it reads):

| | Hand 1 | Hand 2 | Hand 3 |
|---|---|---|---|
| Hand 1 | 2.255 | 2.571 | 2.642 |
| Hand 2 | 2.626 | 1.910 | 2.134 |
| Hand 3 | 2.633 | 1.966 | 2.059 |

- **Hands 2 and 3 are nearly interchangeable.** Each reads the other's sheets with only 3-4% more surprise than its own (1.966 against 1.910; 2.134 against 2.059).
- **The large gap is dialect A against B**, 0.37 to 0.66 bits, which is also hand 1 against the rest.
- **Everyone uses the same moves.** Between 98.4% and 99.6% of one scribe's moves, by use, also occur in each other scribe's sheets.

**Settings.** A setting is one multiplier per glyph group, about 45 numbers, fitted on half of the target scribe's sheets and scored on the other half. Settings close 51-61% of the gap between dialect A and B, and 37-66% of the small gap between hands 2 and 3. Hand 3 against hand 2: more `ee`, `a`, `o`, `i`, `p`, `t`; less `sh`, `l`, `d`, `s`, `n`.

**Smaller bodies of text**, read by wheels built from each main scribe's usual text:

| Text | Words | Hand 1 (A) | Hand 2 (B) | Hand 3 (B) |
|---|---|---|---|---|
| Hand 3 on f58, labelled dialect A | 747 | 2.496 | 2.413 | 2.377 |
| Hand 4 | 366 | 2.462 | 2.636 | 2.574 |
| Hand 5, dialect B | 862 | 2.603 | 2.307 | 2.315 |

Hand 5 matches the dialect B scribes. Hand 4 sits nearest hand 1. The two pages where hand 3 is labelled as writing dialect A are read best by hand 3's own wheel, not by the dialect A scribe's; the margins are small and those pages are unusual for every wheel.

**Reading.** One set of rules, shared by all hands. Scribes working in the same dialect differ very little. The dialects differ in odds, not in which moves exist; about half of that difference is a general liking for particular glyph groups and half is in which group follows which.

**Limits.** Scribe, dialect and section are entangled: hand 1 wrote all of dialect A, and hand 3 wrote nearly all the recipes. "Moves" are defined by my slot scheme. Hands 4 and 5 are small.

### The glyphs themselves (2026-11-20)

Scripts: `src/glyphs.py`, `src/twins.py`. Glyphs are EVA letters with `ch`, `sh` and the benched gallows counted as single glyphs. 34,163 words, 152,306 glyphs, 31 distinct, 22 of them used 150 times or more.

**Rigid places.** `q` starts a word 99% of the time. `n` ends one 99%, `m` 97%, `y` 88%, `r` 79%. `e` and `i` almost never start or end a word. `i` is preceded by `a` (57%) or another `i` (40%) and almost nothing else.

**Shape governs order.** Shape classes are my own: curve (starts with the small c-stroke: `e ch sh o a y d s g`), line (starts with the short slanted stroke: `i n m r l`), gallows. The idea is Cham and Jackson's "curve-line system" (2014); the class lists are not theirs.

- Glyphs of one class behave more alike than glyphs of different classes (distance 0.41 against 0.64, p < 0.001 against shuffled labels).
- Line after line is 2.5 times chance; curve after line 0.42; line after a gallows essentially never.
- `a` and `o` differ only in the closing stroke and behave oppositely: after `a` comes a line glyph 98% of the time; after `o`, a gallows 44%, a line glyph 36%, a curve 15%.
- The previous glyph tells 1.50 bits about the next; its shape class alone tells 0.51 bits, about a third.

**Twins.** Several glyphs have nearly identical surroundings (0 = identical, 1 = nothing in common): `ch`/`sh` 0.03, `k`/`t` 0.03, `p`/`f` 0.03, `cth`/`cph` 0.03, `ckh`/`cth` 0.06, `r`/`m` 0.08, `l`/`r` 0.10. Swapping one twin for the other gives an existing word 71-82% of the time, against 16% for any swap. Counting twins as one, the 22 common glyphs reduce to about 15 kinds.

**What decides which twin is written?** Share of each choice settled by:

| Pair | Uses | Bits per choice | Rest of the word | Dialect | Sheet | Place in line | Previous choice |
|---|---|---|---|---|---|---|---|
| `k`/`t` | 13,895 | 0.94 | 5.8% | 0.4% | 1.5% | 1.2% | 1.7% |
| `ch`/`sh` | 13,958 | 0.88 | 5.5% | 0.3% | 2.0% | 1.0% | 1.9% |
| `p`/`f` | 1,592 | 0.75 | 0.2% | 0.2% | 1.1% | 3.6% | 0.6% |
| `l`/`r` | 15,548 | 0.98 | 10.8% | 0.1% | 1.2% | 0.5% | 0.4% |
| `cth`/`ckh` | 1,707 | 1.00 | 8.1% | 4.7% | 4.1% | 0.5% | 1.3% |

Left unsettled: about 1.18 bits per word across these five pairs.

**Against real letters.** In Latin, German and Italian, the rest of the word settles 43-68% of the choice between two letters (pairs tried: m/n, c/t, b/p, d/t, l/r, e/i, a/o). In the manuscript it settles 0-11%. The meaningless wheel gives the same low figures (0-10%).

**The run of choices is not random.** In reading order within a page, the same form as last time is chosen 61.5% of the time for `k`/`t`, against 57.0% if the page's choices are shuffled (z 12). The tendency fades smoothly over about seven choices. `ch`/`sh`: 63.8% against 60.7% (z 9.5). No spike at any particular spacing, such as every fifth or eighth choice.

**Reading.** The twin forms act like two ways of writing one letter. Which one is written is nearly free of the word it is in, unlike any pair of letters in the three languages tested, and it comes in drifting runs, as a habit does. Two readings fit: free variant letterforms, or the interchangeable symbols of a homophonic cipher, where the encipherer picks among equivalents. A message hidden in the choice itself would not be expected to drift in runs, though I cannot exclude one.

**Limits.** Three control languages. Shape classes are mine. The twin tests cover five pairs.

## Twin glyphs on the page (2026-11-20)

Scripts: `src/ink_align.py` (ties measured words to transliterated words), `src/glyph_cut.py` (cuts out labelled glyphs and compares them). Pictures: `results/ink/glyph_twins.jpg`, `results/ink/glyph_scribes.jpg`, `results/ink/hands_side_by_side.jpg`.

**Tying image words to the transliteration.** Two passes: a strict pass finds a few sure lines and learns how wide each glyph is in pixels; a tolerant pass then lays each image line against nearby text lines, allowing merged and split words. Result: 233 lines, 1,982 words paired, measured against expected width r = 0.91. Checked by eye on f104v. Only scribe 3 pages (f103r to f107v) and scribe 2 pages (mainly f76r, f76v) align. The four scribe 1 pages give nothing: f1r is faded with show-through, and f93r, f99r, f99v are mostly drawings.

**How the twins differ in strokes** (from the averaged cut-outs and the examples):

| pair | the shared part | what differs |
|---|---|---|
| `k` / `t` | two tall legs, loop at the top right | `t` has a second loop at the top left and a bar joining the tops; `k` has a plain left leg |
| `ch` / `sh` | two c-strokes joined by a bar | `sh` adds one plume stroke above the bar; nothing else changes |
| `l` / `r` | none to speak of | `l` is a crossed loop with a tail going down; `r` is a short stroke with a curl going up and back. Different letters, not one letter plus a mark |

So two of the three twin pairs are "the same glyph plus one stroke". `l`/`r` is not; it is a twin only in how it behaves in the text.

**Can the forms be told apart from the pictures alone?** Nearest-average test on held-out pictures, 50% is guessing:

| | `k`/`t` | `ch`/`sh` | `l`/`r` |
|---|---|---|---|
| scribe 3 | 93% | 97% | 95% |
| scribe 2 | 91% | 97% | 88% |

The forms are distinct, deliberate shapes. They are not one glyph written sloppily. The misses are mostly bad cut-outs (the glyph is placed inside the word from learned widths, and a few patches land on a neighbour or a drawing).

**Do scribes 2 and 3 form them differently?** Same test, scribe against scribe on one glyph, with each picture brought to the same brightness and contrast so darker ink cannot do the work. Control: two random halves of scribe 3.

| glyph | scribe 2 vs 3 | control | pictures |
|---|---|---|---|
| `k` | 56% | 49% | 59 and 121 |
| `t` | 51% | 53% | 18 and 100 |
| `ch` | 60% | 47% | 62 and 182 |
| `sh` | 65% | 55% | 58 and 79 |
| `l` | 47% | 41% | 24 and 56 |
| `r` | 53% | 51% | 15 and 75 |

Gallows and `l`/`r`: no difference this method can see. `ch`/`sh`: a small difference (scribe 2's bench is a little wider and sits lower in the picture). Before taking out ink darkness these were 72% and 74%, so most of the apparent difference was ink, not shape. This fits the text result: scribes 2 and 3 are nearly interchangeable.

**Scribe 1 by eye** (four lines of f93r beside f76r and f104v at one scale): rounder, more upright, more widely spaced letters, shorter gallows. Scribes 2 and 3 are both tighter with tall, slanted gallows and long tails. This is an impression from one page, not a measurement.

**Limits.** Few pictures for scribe 2 `t`, `l`, `r`. The nearest-average test blurs fine stroke detail, so it can miss the kind of difference a palaeographer looks for (stroke order, where the pen lifts); a null here does not contradict Davis. Scribe 1 is not measured. Scribes 4 and 5 are not looked at.

**Reading.** The script has a built-in "base shape plus one optional stroke" device for at least `k`/`t` and `ch`/`sh`. The text statistics say the stroke is nearly free: the rest of the word settles 0 to 11% of the choice. A free yes-or-no mark on a common glyph is where a hidden message would fit most cheaply, and it is also what an ornamental or habitual variant looks like. Earlier tests (runs but no block structure in the sequence of choices) lean to habit.

**Written up** in `WRITEUP.md` (2026-11-20).

## Looking for a visible marker of a thin message (2026-11-20)

Idea: a thin message inside habitual text needs something a reader can see that says "this one counts": a variant letterform, a wide space, or a fixed place such as the first line or the first column. Five searches. Scripts: `src/glyph_forms.py`, `src/glyph_forms2.py`, `src/gaps.py`, `src/marked_places.py`, `src/line_restart.py`.

### Hidden sub-forms of single glyphs

About 10,000 labelled glyph cut-outs from scribe 2 and 3 pages. For each common glyph the pictures are searched for a direction along which they fall into two groups, using only a box round the glyph.

**Calibration** (two known forms pooled, labels hidden):

| Pool | Recovered forms (50% is guessing) |
|---|---|
| `ch` + `sh`, scribe 3 | 83% |
| `ch` + `sh`, scribe 2 | 64% |
| `k` + `t`, either scribe | 51 to 58% |
| `l` + `r` | 89% |
| `o` + `a` | 80% |
| `e` + `o` | 84% |

So the search can find a plume-sized stroke added above a low glyph, and different letters, but not the extra loop on a gallows. The first version, on whole cut-outs, could not find `ch`/`sh` at all (57%).

**Search.** 14 glyphs for scribe 3, 7 for scribe 2. Most give a "two groups" score as high as the `ch`/`sh` calibration or higher (z 4 to 8 against 3.9), so the score alone does not discriminate. Looked at one by one on `results/ink/forms2_search.jpg`, every split is one of: the cut-out sitting a few pixels left or right, a sharp against a blurred or misplaced cut-out, or the next glyph (for `e` and `o` the right-hand neighbour accounts for 23 to 41% of the split). None shows an added stroke or a second letterform.

**Result.** No hidden variant found among the common glyphs of scribes 2 and 3. A plume-sized mark used on a fair share of a glyph's occurrences would probably have shown; a small tick, a dot, or a mark on gallows would not.

### Word spaces

1,360 spaces between matched neighbouring words (976 scribe 3, 384 scribe 2). Median 34 px, spread 10 to 11 px.

- The line as a whole accounts for 22 to 23% of the variation; the two glyphs either side for 9 to 15% of the rest (wider before `o`, `s`, `d`; narrower before `q`, `l`, `k`).
- The leftover widths form one smooth hump. Best cut into "wide" and "narrow": z +0.5 and +1.2 against a single smooth kind.
- No order along the line: neighbouring leftovers correlate no more than when shuffled within the line (z -0.1 and +1.6).

No sign of a wide/narrow code. Limit: the spaces the transliteration marks as uncertain (the narrowest ones) are not in this sample.

### Marked places, in the text

A message cannot wander with the scribe, so words that carry one should drift less between sheets. Drift of the core slots, as a share of their variety:

| Place | Words | Manuscript | Ordinary places, same number of words | Control with a message |
|---|---|---|---|---|
| First line of each page | 1,797 | 1.3% (z 4.8) | 1.4 ± 0.4% | 0.2% (z 1.0) |
| First line of each paragraph | 6,689 | 1.3% | 1.6 ± 0.2% | 0.6% |
| First word of each line | 3,250 | 1.5% | 1.6 ± 0.3% | 0.7% |
| Last word of each line | 3,246 | 1.6% | 1.5 ± 0.2% | 0.7% |

Words in all four places drift like ordinary words. The control shows a message would be visible even with only 1,800 words. The prefix of the first word of a line drifts more than elsewhere (2.3%), as found before for the line opening. Limit: the control message is dense (about a letter per 1.4 words in those places).

### Marked places, on the page

The same glyph in a special place against elsewhere, told apart by shape.

- First line of a paragraph: 67 to 76% on whole cut-outs, which looked striking, but the difference map shows it is the emptier space above a first line. With only the glyph body compared: 51 to 57% for `e o y a i d ch` (control 49 to 50 ± 2), 60 to 63% for `l` and `k`. Scribe 2: nothing (few examples).
- First word of a line, glyph body only: `y` 64%, `a` 61%, `o` 59% on 36 to 47 examples (control 50 ± 2 to 4); other glyphs and scribe 2 at chance.

A small leftover for scribe 3 that I have not explained. It may be gallows drawn taller where there is room above, or the blank margin to the left of a first word. Not a different letterform to the eye.

### Does the word-building restart on each line? Does the first word seed the line?

| Question | Manuscript | Reading |
|---|---|---|
| Two interior words 3 to 8 apart: alike in one line vs. with a line break between | identical 1.38 vs 1.37 times far-apart pairs; one edit apart 1.14 vs 1.20 | No drop across the break. The pool of look-alike words does not restart |
| A later word against the first word of its own line vs. the line above or below | identical 0.56 vs 0.58; one edit 0.79 vs 0.77 | The first word does not seed its line. It is unlike the rest of the text wherever it is compared |
| Same, for the second word | 1.28 vs 1.25; 1.10 vs 1.10 | Nor does the second |
| Variety in 3,000 words: first / middle / last word of line | 9.50 / 9.03 / 9.47 bits; 1,423 / 1,135 / 1,415 different words | Both line edges are more varied than the middle |

Latin shows no edge effect (9.88 / 9.86 / 9.91). The line-aware wheel copies it (9.70 / 9.11 / 9.51) because it learns edge odds from the text.

So: what restarts at a line break is the glyph-level link between consecutive words (zero across the break, found earlier). What does not restart is the stock of similar words, which carries on across lines at the same strength. The first word is the most freely varied word in the line together with the last, and it is chosen to differ from the opening above, but the rest of the line is not built from it.

### Seen while looking, not tested

Three pages have a column of single glyphs in the left margin, recorded in the transliteration as labels: f49v (26, with a run `p o ? y e ?` that repeats), f66r (34) and f76r (4). These are known to the field. In the recipes section each paragraph has a star in the margin, some painted red and some hollow, some with tails: a visible mark per paragraph that the transliteration does not record.

### The paragraph stars (2026-11-20)

Scripts: `src/stars.py` (finds and measures stars; its automatic finder misses stars on several pages, so it was used only to make numbered strips), `src/stars_test.py` (the coded sequences and the tests). Coding was by eye from margin strips of the ten pages f103r to f107v (`results/ink/stars_eye_*.jpg`). R = painted red, either the whole star or a red dot in its centre; P = plain.

| Page | Stars, top to bottom | Repeats |
|---|---|---|
| f103r | RPPRPRPPRPPRPRPPRPP | 5 |
| f103v | RPRPRPRPRPRPRP | 0 |
| f104r | RPRRPRPRPRPRP | 1 |
| f104v | RPRPRPRPRPRPR | 0 |
| f105r | RRPRPRPRPR | 1 |
| f105v | RPRPRPRPRP | 0 |
| f106r | RPRPRPRPRPRPRPR | 0 |
| f106v | PRPRPRPRPRPRPR | 0 |
| f107r | RPRPRPRPRPRPRPR | 0 |
| f107v | RPRPRPRPRPRPRPR | 0 |

138 stars, 70 red and 68 plain. One very small extra star on f106r is left out.

- **Red and plain alternate.** Neighbouring stars are the same type in 7 of 128 cases; random order would give 60 ± 6 (z -9.5). Leaving out f103r: 2 of 110.
- **Each page starts again with red** (9 of 10 pages). The alternation is not carried over the page turn (5 of 9, which is chance).
- **Knowing one star, the next carries 0.30 bits**, against 1.00 for a free yes/no mark. Without f103r it is far less.
- **f103r is different but still regular**: the run RPPRPRPP occurs twice and then starts a third time. Its red stars are painted whole; from f103v on the red is a dot in the centre, with a few whole-red stars on f104r and f105r.

**Against the paragraphs.** Six pages have as many stars as paragraphs in the transliteration (76 paragraphs). On those, red-star and plain-star paragraphs do not differ in length (p 0.30 for words, 0.45 for lines), opening glyph (p 0.37) or glyph make-up (p 0.26). Paragraphs next to each other share more words (0.122) than paragraphs two apart with the same star type (0.100), which is ordinary nearness. On the other four pages the star count differs from the paragraph count by one.

**Reading.** The red/plain marking is decoration applied page by page: start with red, then every other star. It is the same habit as the alternating coloured paragraph marks of ordinary medieval books, and it cannot carry a message. This has probably been noted before; I did not check.

**Limits.** Ten of the 23 star pages. One coder, one pass. Tails and the number of points were not coded. Stars were tied to paragraphs by order only.

### The margin columns of single glyphs (2026-11-20)

Script: `src/margin_columns.py`. Picture: `results/ink/margin_columns.jpg`. The transliteration flags these as "key-like sequences"; they are well known. Also flagged there and not examined: f1r (right margin), one paragraph on f58r, and f116v.

| Where | Sequence | Layout |
|---|---|---|
| f49v, left margin | `f o r y e @140 k s p o @192 y e @140 @164 p o @192 y e @140 d y e k y` (26) | One per line of text. A later hand wrote 1 2 3 4 5 beside the second to sixth |
| f66r, left margin | `y o s sh y d o f @169 x air d sh y f f y o d s f c @172 x t o @195 l r t o x p d` (34) | Roughly one per line, with 15 words further left |
| f76r, left margin | `s d q s o l k r s` (9) | One per block of about three lines |
| f57v, a ring | `o l d r v x k m f @169v t r @170 @171 y I @172` (17) | The same 17 written four times round |

`@140` and the like are rare symbols with no ordinary letter name.

| Question | Result |
|---|---|
| A. Is a margin glyph tied to the line beside it? | No. Same as the line's first glyph: 1 of 26 on f49v, 1 of 9 on f76r, both at chance (p 0.67, 0.63). Occurrences inside the line: at chance (p 0.70, 0.62) |
| B. Is the stock like running text? | No. Of 68 symbols, 18 are rare in running text (expected 0.5). `a`, `i`, `n` and `ch` never occur (expected 17 between them). The common part (`o y s d r l`) is the glyphs that also stand alone as one-glyph words in the text; gallows are over-represented (13 against about 1) |
| C. Do the sequences repeat? | f49v: a run of six (`p o @192 y e @140`) occurs twice, and its last five occur a third time with `r` for `@192`; never seen in 3,000 shuffles. f57v: the whole 17 repeats. f66r and f76r: no repeats beyond chance |
| D. Does the f57v ring list glyphs in the order they take inside words? | No. Rank correlation +0.25 over 10 ordinary glyphs (p 0.49) |
| E. Do the columns share neighbouring pairs with the ring? | No more than chance (f66r 1, f76r 1, f49v 0) |

The odd symbols live almost only in these sequences: `@140` occurs 3 times on f49v and once elsewhere; `@169` to `@172` occur only on f57v and f66r; `x` appears on about 30 lines in the whole book, 8 of them on these two pages. Of the 15 words beside the f66r column, 6 occur nowhere in the running text.

**Reading.** f49v's column and the f57v ring are short series that repeat (five or six symbols three times; seventeen symbols four times). That is how a counting or lettering series behaves, such as item marks a to e used over again, and an early reader took f49v's that way when numbering it 1 to 5. A message does not repeat a six-symbol run three times in 26 symbols. The columns are not tied to the lines beside them and are not built from the text's own stock of glyphs, so they do not look like a key to it either. f66r and f76r are too short to say more than "no repeats, no tie to the text".

**Limits.** 86 symbols in all. Line pairing on f66r was not attempted (the column is not one per line). The reading of the rare symbols is the transliterators'.

**Where the marker hunt stands.** Seven places a visible signal could sit have been checked: letter variants, word spaces, first lines, the first column, the first word of a line, paragraph stars and margin columns. None behaves like a signal.

**Next.** (1) Get a spaced Hebrew or Arabic control text. (2) Chain the sheets by similarity to propose a writing order.

## What "success" can realistically mean

Reading the plaintext is very unlikely. A century of professional cryptanalysts has failed, and the most recent measurements suggest the basic units of the text are not even letters and words in the usual sense.

The tractable question is a different one: **what kind of process produced this text?** That question has measurable answers, the field is actively moving on it in 2025-2026, and a careful negative result is worth something. So the plan aims at three levels of outcome:

1. Reproduce the published statistical fingerprint ourselves (certain, and a prerequisite for everything else).
2. Add one new measurement or one new ruled-out hypothesis (plausible).
3. Recover any actual meaning (long shot).

## Where the field stands

**Settled physical facts**

- Vellum carbon-dated to 1404-1438. About 240 pages, roughly 38,000 word tokens.
- Five scribes (Lisa Fagin Davis, 2020), and two statistical "languages", Currier A and B.
- 2024 multispectral scans revealed columns of letters on f1r, probably a 17th-century owner's own failed decoding attempt. They do not help decipherment.

**Three live hypothesis families**

| Family | Best current work | Status |
|---|---|---|
| Natural language in an invented script | Bowern & Lindemann 2021 review | Zipf and topic structure fit; character-level entropy is far too low for any known language |
| Cipher over Latin/Italian/etc. | Greshko's "Naibbe" cipher, Cryptologia 2025: a hand-executable verbose homophonic substitution | Shows a cipher *can* produce Voynich-like statistics. Author says it is almost certainly not the actual method |
| Meaningless text | Rugg's Cardan grille 2004; Timm & Schinner self-citation 2019; Gaskell & Bowern "Gibberish after all?" 2022 | Reproduces many properties without any plaintext at all |

**The 2026 benchmark that changes the game**

Rozanova & Temerev (arXiv 2608.17096, Aug 2026, code published) tested all three "unit" assumptions against controls:

- Glyphs are not letters: conditional entropy is 2.7 bits versus about 3.5 for Latin, Italian and English. The regularity resolves onto recurring multi-glyph units.
- Tokens are not words in sequence: one token predicts the next by under 1% of token entropy, lower than every control.
- Spaces come in two kinds, and the "uncertain" ones behave like word-internal joins.
- **Both Naibbe and self-citation fail on the same two measurements**: the coupling between glyphs at token edges, and the hapax-rich vocabulary (70% of word types occur once).

So there are now two concrete numbers that no published generator reproduces. That is a target.

Other 2026 results worth using:

- Parisel (arXiv 2604.25979): the A/B split is mostly a per-folio boolean switch controlling the vowel after `ch`/`sh`.
- Parisel (arXiv 2604.19762): simple slot-grammar and Cardan-grille generators fail a four-signature positional profile.
- A "statistical Turing test" preprint: best generator passes 7 of 8 properties; none passes all.

**A warning from the field**

Zenodo is filling with LLM-assisted "decipherments" (alchemy compendium, Syriac dispensatory, industrial manual). None is accepted, and the main research forum (voynich.ninja) bans LLM-developed theories outright. The failure mode is specific: a language model will happily produce fluent "translations" of anything. Every option below is designed so that cannot happen.

## Ground rules

1. **Controls first.** Every pipeline runs on three known texts before it touches Voynich: a period Latin/Italian text, that text enciphered with Naibbe, and meaningless generator output. If the pipeline cannot tell those apart, its Voynich result means nothing.
2. **Write the test down before running it.** Metric, threshold, and what counts as failure.
3. **No translation is ever accepted on plausibility.** Only on held-out prediction.
4. **Use the transliteration, not OCR.** The archive.org item is a 600 ppi scan with useless ABBYY OCR. The text data is the Zandbergen-Landini file `ZL3b-n.txt` from voynich.nu. Scans are for the image-based options only.

## Phase 0: the bench (needed by every option)

About two working sessions. No cost.

- Download `https://www.voynich.nu/data/ZL3b-n.txt` and the IVTFF format spec.
- Write a parser that keeps: folio, line, position in line, paragraph vs label, uncertain vs certain spaces, Currier language, scribe, section.
- Compute the fingerprint: glyph conditional entropy, word-length distribution, Zipf slope, hapax share, next-token mutual information, edge-glyph mutual information, line-position effects, the `ch`/`sh` switch.
- Build the three controls (period text, Naibbe output, self-citation output).
- **Exit test:** our numbers match Rozanova & Temerev's published ones (2.7 bits, 70% hapax, under 1% next-token) within a small tolerance. If they do not, the bench is wrong and nothing else proceeds.

## Options for the novel part

### Option A: generator tournament by program search (recommended first)

Treat every hypothesis as a small program that emits Voynich-like text, and search the space of programs for one that passes *all* tests, including the two nobody passes.

The novel part is the search method. Published generators were each hand-designed by one person. Here Claude writes a variant, the bench scores it, and the loop repeats a few hundred times (the approach DeepMind used for FunSearch, done at hobby scale). The constraint is that every program must be executable by a 15th-century scribe with pen, paper, and at most dice or cards.

- **Result if it works:** the simplest known hand procedure that matches the full fingerprint. Then the telling question: do the winning procedures carry a message (invertible) or not? If every survivor is meaningless, or every survivor is a cipher, that is real evidence.
- **Result if it fails:** a documented list of generator families that cannot reach the edge-coupling and hapax numbers.
- **Cost:** laptop CPU. Each scoring run is seconds.
- **Risk:** overfitting to the fingerprint. Countered by fitting on half the quires and scoring on the other half.

### Option B: calibrated inversion attack on verbose ciphers

The direct decoding attempt. If the text is a Naibbe-style cipher, then multi-glyph units stand for single plaintext letters, with several units per letter.

1. Learn the unit inventory by unsupervised segmentation.
2. Merge units that are interchangeable in context into about 20-25 classes.
3. Run a standard substitution solver against unspaced Latin, Italian, German, and others.

The calibration is what makes this honest: first encipher a known Latin herbal with Naibbe at the same length as the manuscript and confirm the pipeline cracks it.

**Correction, 2026-11-19:** this has largely been done. Rozanova & Temerev's bundle includes a calibrated attack of exactly this shape (unit learning, merging to 23 classes, mapping against Latin, Italian, German, French, English and Hebrew), with a null result on the manuscript. Option B is only worth doing if we have a cipher family their attack does not cover.

- **Result if it works on Voynich:** a decipherment. Very unlikely.
- **Result if it cracks synthetic Naibbe but not Voynich:** a clean, publishable constraint, "the manuscript is not in this cipher family over these languages".
- **Result if it cannot crack synthetic Naibbe:** we learn the attack is too weak and stop.
- **Cost:** laptop CPU, possibly hours per solver run.

### Option C: does the text know what is in the picture?

A test for meaning that sidesteps the cipher question entirely. About 125 herbal pages each pair one plant drawing with one block of text.

1. Code each drawing for visible features: root shape, leaf type, flower colour, number of flower heads. Claude can view the scans and do this, with you spot-checking.
2. Test whether any word or affix co-occurs with any feature more than chance, using a permutation test within scribe and within Currier language.
3. Separately: the pharmaceutical section has labels next to roots and leaves. Test whether those label words recur on the herbal page of the visually matching plant.

- **Result if positive:** direct evidence the text has content about the plants, plus candidate cribs ("this affix goes with blue flowers").
- **Result if null:** weak evidence only. 125 pages is a small sample.
- **Cost:** the most Claude usage of the four, since every page image must be examined.
- **Prior work:** section-level keyword studies exist (Montemurro & Zanette 2013), and Turenne 2026 matched drawings to other herbals. I did not find a per-page feature-to-vocabulary test, but I did not search exhaustively.

### Option D: scribal dynamics from the ink (wildcard)

Measure ink density along each line in the scans to find where the pen was re-dipped and where the scribe paused. A scribe consulting a cipher table pauses at unit boundaries. A scribe copying and mutating earlier words pauses differently. A scribe writing fluent language barely pauses.

- **Result if it works:** a physical observation independent of all text statistics.
- **Cost:** real image-processing work, and it needs the Beinecke high-resolution scans, not the archive.org copy.
- **Risk:** highest. Fading, vellum texture and retouching may swamp the signal. I found no prior published work but this is the option I am least sure is new.

## Recommended sequence

1. **Phase 0** bench.
2. **Option A**, because it is cheapest, reuses the bench directly, and its output decides what to do next.
3. If A's best generators are ciphers, go to **Option B**. If they are meaningless, go to **Option C** as the independent check on whether there is any content at all.
4. **Option D** only if the earlier steps leave a question it could answer.

**Stop conditions.** Phase 0 exit test fails and cannot be fixed. Or a pipeline cannot separate its own controls. Either means the tool is broken, not that the manuscript has spoken.

## Sources

- [Rozanova & Temerev 2026, "A Glyph Is Not a Letter..."](https://arxiv.org/abs/2608.17096)
- [Greshko 2025, Naibbe cipher, Cryptologia](https://tandfonline.com/doi/full/10.1080/01611194.2025.2566408)
- [Parisel 2026, Currier distinction](https://arxiv.org/abs/2604.25979)
- [Parisel 2026, positional and directional constraints](https://arxiv.org/abs/2604.19762)
- [Turenne 2026, pastiche hypothesis](https://arxiv.org/abs/2609.20835)
- [Timm & Schinner review of Bowern & Lindemann](https://lingbuzz.net/lingbuzz/005939)
- [Timm 2014, "How the Voynich Manuscript was created"](https://arxiv.org/pdf/1407.6639)
- [Feaster 2022, positional distributions](https://ceur-ws.org/Vol-3313/paper12.pdf)
- [Gaskell & Bowern 2022, "Gibberish after all?"](https://ceur-ws.org/Vol-3313/paper4.pdf)
- [Multispectral imaging coverage, 2024](https://www.medievalists.net/2024/09/hidden-secrets-of-the-voynich-manuscript-revealed-through-cutting-edge-scans/)
- [voynich.nu transliteration files](https://www.voynich.nu/transcr.html)
- [voynich.nu label statistics](https://voynich.nu/extra/labels.html)
- [archive.org scan](https://archive.org/details/TheVoynichManuscript)
