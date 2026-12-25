# What decides the added sign at a line start, and is anything left over?
Written 2026-12-24 by Claude Opus 5.6, BEFORE any model was fitted. Seen beforehand: undo/, plain/, lines/ findings, and the notes on Denis Reiss (2026, glenviddich/voynich-analyse), whose result this follows: about 2 bits per added sign unexplained, "free choice or hidden information". The factors s before a/o, y/d before ch/sh, avoidance and direction are therefore already known, not discoveries here.

## Data
ZL3b, running text (P loci), scribes 1-3, ordinary lines (not paragraph-first). First word readable, 2+ signs. IT2a repeats the main steps as a second reading of the same pages. Paragraph-first lines get their own short section.

## The hidden state
Signs that can be added: A = y d s t o p. For a first word w = a+r two stories: ordinary word w, or a added to ordinary word r. Prob(added) = lam*pi(a|first sign of r)*M(r) / (that + (1-lam)*M(w)), M = mid-line word model (word counts smoothed by a sign-triple model, other sheets only), lam and pi by EM per scribe. Rows are weighted by this probability.
- **SOFT set:** all ordinary lines, weighted rows. The weights already use the next sign, so the next-sign figure is partly built in there.
- **CLEAN set (main):** lines whose word starts with ch/sh, or with y d s t o p before ch/sh. State read straight off. Inside lines about 2 to 8% of ch/sh words carry such a sign, so a few "added" are ordinary.

## Two questions, scored apart
WHETHER (added or not) and WHICH (which of A, given added). Bits, held out.
Model: multinomial logistic regression with ridge; ridge strength picked inside the learning sheets. 5 folds of whole sheets, 10 different splits. Range: bootstrap over sheets of the mean gain (2.5-97.5%). Base = sign shares only.
Factors: next sign; next two signs; whole rest of the word (common spellings, length, last sign, signs held); scribe; style; page (shares among EARLIER lines of the same page, so nothing from ahead); picture kind; line number in paragraph and page; line above: first sign and added sign; two above: same; last word above and its last sign; words directly above (rest of first word, second word); length/fullness; second word.
Order: each alone; each taken away from the full set; and mean gain over 20 random orders of adding.
**A factor counts** if its alone gain AND its mean random-order gain have ranges above 0 and the taken-away loss is > 0.01 bit. Otherwise "not shown".
Also pairs: next sign x sign above, next sign x scribe.

## Leftover
Leftover = held-out bits per added sign (WHICH), per line (WHETHER + WHICH), times numbers in the book. This is an UPPER limit on hidden bits: it also holds free habit, model misfit, misreadings. Misreading share gauged by ZL against IT.

## Order test
Simulated books: from the model fitted to the real text, line by line down the page, feeding back the simulated line above, on the same layout with the same word rests. The model is REFITTED on each simulated book and predictions are held out, just as for the real one. Two streams: ALL (none + six signs, every line) and SIGNS (added signs only). Fixed list of measures, computed on residuals or against model odds:
1. residual echo at distance 2-20 (largest and sum of squares); 2. periodic beat (largest peak of residual spectrum); 3. repeated strings of 3,4,5 signs weighted by rarity under the model, whole book; 4. bits saved by a learner that corrects the model from the last 1,2,3,4 signs; 5. block codes: excess matches among non-overlapping blocks of 2,3,5 at the best phase minus other phases, and total; 6. same measures on the RANK of the chosen sign among the model's options (for messages that keep the habits); 7. slow drift along the book.
Joint test: largest z over all measures, compared with the same for simulated books.
**Order found** if joint p < 0.01 in ZL and < 0.05 in IT2a. Between: "hint". Any hit is then checked against simulated books with extra page-to-page drift before it is called anything but habit.
**Agreement:** false alarms measured on 100+ fresh simulated books at the 5% line.

## Planted messages
Latin text (local file), letters only. (A) habits broken: two added signs per letter, fixed table; (A1) one sign per letter by a fixed letter-to-sign table; (B) habits kept: five yes/no choices per letter (Bacon's alphabet), each yes/no picking the upper or lower half of the model's odds; (C) perfect hiding: message bits first compressed to look random, then as B. C cannot be found by any test and is reported as a blind spot. Strength = share of the book's added signs that carry message: 10 25 50 100%, in one unbroken run of pages. Smallest strength found in 80% of trials at the 5% line = our limit.

## Writing habit
Same model, same signs: y d s t o p before ch/sh (a) inside lines, (b) after a drawing gap, (c) labels, (d) line second word, (e) ring and radial text. Rate, and which sign goes before which (ch or sh, next-but-one sign). "Same habit" if the which-table at line starts predicts the other places better than their own overall shares would; "line-start only" if the rate after gaps is within the mid-line range.

## Known weak points before starting
Order of pages may not be the order of writing. Hidden state is a guess outside CLEAN. Adding a sign and choosing the word are treated as separate steps; a scribe may have chosen whole words. No outside replication.

# Added after the first order result (2026-12-24)
The joint test fired in ZL and IT2a on "echo" (signs alike within a page). As planned, simulated books with page tastes (random push per page and sign, size 0.7, picked so that the average echo total is about the real one) are now the comparison. This removes the echo measures as evidence by design; the question left is whether anything else sticks out. Planted messages are repeated on top of page tastes (jobs DA, DA1, DB), judged against page-taste books.
