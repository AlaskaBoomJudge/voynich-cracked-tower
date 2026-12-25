# Line lab · Experimental record

[Report](FINDINGS.md) · [Offline line lab](line-lab.html) · [Input definitions and prior work](../changes/METHODS.md)

## Input and comparison rules

This project uses the existing [ZL3b transcription](../data/raw/zl/ZL3b-n.txt), alternative [IT and RF readers](../replication/readers.py), [token reader](../changes/moves.py) and fixed split of 50 physical sheets into two sets of 25. The three largest attributed hands have 30,916 eligible tokens on 46 of those sheets. A whole sheet belongs to a single test half. The different readings are correlated measurements of the same manuscript. This series is exploratory. Earlier studies helped choose the tests and the reductions. The sheet split prevents direct exposure to the test examples in fitting, but it cannot undo that earlier exploration.

The reduced form drops selected initial spelling pieces and a final y after l, r or s as documented in the earlier work. Each opening is one grouped EVA unit. The grouping treats ch, sh, benches and runs of e or i as units. The rest of the reduced form is the remainder. An empty remainder supplies no memory match. The ordinary-join analyses exclude every row break and marked drawing gap. Counts of runs are counts of overlapping windows. A B A and A B A B require A and B to differ.

There are three different experiments. Conditional prediction sees the true preceding text. Free generation supplies only the original slot layout and hand labels. Fixed-page rearrangement additionally knows the page vocabulary and uses both left and right context. Results from these experiments have different denominators.

## Conditional model

[engine.py](engine.py) fits separate base tables to each attributed hand and training half. Among familiar reduced forms the base probability is the product of an opening probability and a remainder probability conditional on that opening. Opening counts back off from position type plus previous literal ending to position type and then the whole hand. The two prior counts are 24 and 18. Previous endings distinguish y, r, l, s, n, o, the word y by itself, other, and absent. The remainder table backs off from row end, pre-gap stop or ordinary position to the distribution for that opening in the training set, with prior count 10.

The memory model uses three indicators per component. The latest occurrence can be one place back, two places back or farther back in the same continuous stretch. A missing component has zero effect. For each candidate, sum the applicable coefficients, exponentiate, multiply the base probability and normalize over all familiar reduced forms. Opening and remainder matches can come from different words. A whole-form match has its own additional weights only in the whole and combined settings. Distinct models are fitted for each setting. No probability multiplier is a literal copying probability.

Within each outer training half, up to four internal folds per hand supply predictions from disjoint sheets for learning the memory coefficients. The objective is summed negative conditional log likelihood plus twice the sum of squared coefficients. The fit aggregates candidate mass by 64 possible recency combinations. After fitting, the base tables are rebuilt using the full training half. The main weights pool training hands. The transfer check fits the memory coefficients using the other two hands only. Each target hand retains its own base frequencies.

The log ratio in [gains.csv](gains.csv) compares the probability of the true reduced continuation with memory to its base probability. It is scored only at ordinary positions with a known target. The method for generating unseen forms is unchanged across memory settings given the same observed prefix. Gains are in bits per 1,000 eligible slots. For whole-sheet intervals, draw the contributing test sheets with replacement 4,999 times, then divide the sum of the gains by the number of corresponding observations. Intervals keep the fits fixed. They do not include model-selection or retraining uncertainty.

## Writing a new line

The actual [sampling engine](machine.js) is embedded in [the lab](line-lab.html). It receives a list of slot roles, an attributed hand's profile and a seed. In the main free runs it receives no transcription of any held-out word. For each slot it draws a separate random stream. The familiar branch uses exact rejection sampling from the base table with a bound over all 64 memory states. It learns only from the generated history, which resets at every gap or new row.

The probability assigned to unfamiliar words is the fraction of training tokens that are singleton reduced forms. This is a heuristic. The sampler draws a base opening and generates subsequent units using the previous two grouped units with one-unit backoff, prior count 4 and an 11-unit cap. It rejects already-known forms and forms whose spelling would reduce again. Failed or long guesses can distort the distribution of unfamiliar strings. A newly generated form can affect later memory through shared pieces. The familiar vocabulary is fixed throughout generation.

Initial spelling choices use the eligible family, position type and previous written ending. Optional final y uses ending class and position. Both tables back off with prior count 7. Writing checks that applying the reduction to the finished form recovers the intended form. The final written character can affect the next draw. No lexical meanings or sounds were supplied.

The interactive lab uses twelve selected rows and the same cross-fitted profiles. It can supply a real prefix, including none, and continue from there. Draw 75 was selected for illustration. The six-setting [batch program](batch.cjs) uses 32 different base seeds per test profile, independently of the lab example. The memory-off setting retains the physical and contact cues. Bridging a drawing in the lab carries only the memory indicators. The immediate spelling contact still resets. The lab's probabilities marginalize the next reduced choice exactly over the familiar inventory. Its displayed probability of using the unfamiliar branch is separate.

[bench.py](bench.py) scores the free outputs and records their first draws. Reported simulated counts are arithmetic means across draws. Brackets in [the log](bench.txt) are the 5th and 95th percentiles of these samples, not confidence intervals for the historical manuscript. [direction.py](direction.py) uses the [previous matched contest](../changes/contest.py) on eight draws each of four settings. Every synthetic book supplies its own training edits from its two other hands. Pairing slot controls match the page, role and literal outer units of the targets. Ties abstain in the decisive rate. Synthetic hands are separate fits of a shared method and their real source sheets remain disjoint.

## Within-page competition and rearrangement

[inventory.py](inventory.py) groups slots by page, role and both literal outer glyph units. There are 4,796 groups with at least two slots, covering 21,806 slots. It examines all swaps of different reduced forms within those groups. A group of size m weights each pair by 1/(m−1). Each matching component contributes a coefficient for distance one, two or three through five in the same continuous stretch. A comparison counts all affected neighbor links once. The link between the swapped words is unchanged because the score is symmetric. For a swap with observed-minus-alternative score d, the probability of the observed arrangement is logistic(d). Training minimizes weighted negative log likelihood with the same ridge penalty as above. Held-out gains compare against assigning each possibility half the probability. Neither swaps nor repeated contexts are independent. The sheet resampling keeps them together.

[cuts.py](cuts.py) changes only which pieces are compared. The main two-part split follows the first reduced unit. Other splits precede the last, follow the first two, or precede the last two. A cut past the word's end contributes the whole word and one empty part. The overlapping model uses both pieces from all four cuts plus the whole reduced form, giving 27 coefficients. The loose control omits the raw edge restrictions. For groups larger than nine it samples four other partners per slot and weights each directed draw by one eighth. Other choices of split point and alphabets remain possible.

[unfamiliar.py](unfamiliar.py) scores the weighted comparisons separately by how many candidates are absent from that hand's training sheets. A form can still occur elsewhere on the held-out page or in a different hand. No form-specific parameters are fitted in these swap models. A correct sign gets one point and an equal score gets half a point. This measures placement given two candidate forms. The log score also accounts for confidence, so a good choice rate and uncertain probability gains can coexist.

[sampling.cjs](sampling.cjs) starts two chains at the original text and two at independent random permutations. It proposes a uniform movable slot and a uniformly chosen different slot from its same group. A swap has acceptance probability 1/(1+exp(d)). Each sweep contains as many proposals as there are movable slots. The main fixed-page runs use 45 burn-in sweeps and 12 more between saved samples. The uniform baseline shuffles directly. There are 16 saved samples from each of four chains per setting. The chain averages in [fixed.txt](fixed.txt) help assess sensitivity to the starting arrangement. These are finite dependent simulations, without a proof of mixing.

[richer.py](richer.py) refits the overlapping model and an extension assigning a separate adjacent-pair preference to common undirected edits. Edits retain at least one edge and change something. Forward and inverse edits share a coefficient. They must occur at least eight times over at least two different unordered pairs on the training half. There were 64 and 59 eligible edits for the two fits. [rich.cjs](rich.cjs) simulates the associated fixed-page arrangements with 32 burn-in sweeps and eight between saves. [Individual weights](one_step.csv) are log preferences conditional on the overlapping features. The signs can change when correlated predictors are added.

[robust.py](robust.py) repeats the two-part control on four readings with 48 samples each using 32 burn-in sweeps and eight between saves. It also permutes the right side of each three-word window among windows with the same reduced middle word on the same page, optionally holding the middle role fixed. This preserves both directed pair tables in the windows. It can reconnect overlapping occurrences and does not define consistent replacement pages. There are 999 draws per version. Counts reaching the observed value in the report are raw draw counts. No significance claim was selected from these exploratory comparisons.

The exact edit convention follows [the earlier study](../changes/METHODS.md). Repeated two-step templates must apply on two or more distinct starting forms, with two nonidentity edits that each keep at least one edge. A complete replacement is ineligible. A loop returns to its original form. This definition has low coverage and favors forms sharing visible edges. The two-step statistic was not an objective in any of the fits.

## Reproduce

From the project root use PowerShell with Python, NumPy, SciPy and Node.js available. Run the scripts in this order. The fitting and sampling scripts regenerate the tables and logs. The browser smoke test additionally uses Playwright and installed Chrome.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
foreach ($name in 'engine','bench','direction','inventory','fixed','cuts','unfamiliar','richer','robust') {
    $log = if ($name -eq 'engine') { 'fit' } else { $name }
    python -B "persistence/$name.py" | Set-Content -Encoding ascii "persistence/$log.txt"
    if ($LASTEXITCODE -ne 0) { throw "Failed $name" }
}
python -B persistence/fixed.py --rich | Set-Content -Encoding ascii persistence/rich.txt
python -B persistence/build.py
python -B persistence/verify.py
node persistence/browser-check.cjs
```

[The checks](verify.py) reconstruct the training profiles, compare Python and JavaScript likelihood ratios, replay the first simulations, check fixed inventories and recompute proposed swap scores independently. [Browser checks](browser-check.cjs) exercise all 12 case studies at phone and desktop widths.
