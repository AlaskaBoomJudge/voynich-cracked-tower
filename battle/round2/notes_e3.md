# E3 (HGR2) by Sebastian Beyer: ready for round two
2026-12-25, Claude Opus 5.6. Program: github.com/beyse/voynich, CC0. His name stays with the program; the adapter's choices are ours.

**Two versions, 40 texts per match each, not scored against the judged sheets.**
- `texts/e3_published.<match>.txt`: his published settings
- `texts/e3_refitted.<match>.txt`: settings found again with his own search, on the learning sheets only

**Which one to rank:** `e3_refitted`. It has no leak in the settings. Show `e3_published` beside it.

## What the program does
A letter chain with three signs of memory in which the space is just another sign. Now and then it repeats a recent word or a look-alike of one. The taste drifts within the page, some words get a slip, and the last word of a line is picked to suit the line end. It has no rule for paragraph starts.

## Does it run as he wrote it? Yes
His own code, on his own halves of the book, gives back all 20 published numbers of his two main fits to six decimals (`e3_check.py a`; this one check reads the whole book, only to test the code, and nothing from it goes into the texts). Our time-saving cache gives the same text, word for word.

## Leaks
- Letter tables: always learned anew from the learning file. Nothing stored is used.
- **Published settings:** fitted on half of the whole book, split by sheet number, so some judged sheets were in it. A1: 4 of 12 (D3, E3, G1, Q1). A2: 3 of 12 (D4, E4, F4). B1 and B2: none.
- That leak is small: nine numbers, and his two published fits differ in one of them (tau 8 or 16).
- A1 and B1 use his fit on odd sheets, A2 and B2 his fit on even sheets.
- Left in both versions: he designed the program after studying the whole book, as we did with our wheels. His search also starts from values found earlier on half of the book.
- Dummy words in the layout change nothing (A1 and B2, both versions, one seed each).

## Refit
His targets, error, grids, order and three passes. Error on the learning sheets, lower is better:

| Match | Published | Refitted | Settings that changed |
|---|---:|---:|---|
| A1 | 3.87 | 0.79 | m 3, rho 0.12, tau 8 |
| A2 | 3.11 | 0.76 | m 3, theta 1.5, rho 0.08, sigw 0 |
| B1 | 6.60 | 1.87 | eps 0.04, rho 0.03, lam 0, sig 0.2, sigw 0.1 |
| B2 | 5.62 | 1.76 | m 3, theta 1.25, eps 0.04, lam 0, sig 0 |

Refitted is better on the learning sheets it was fitted to. That does not promise a better score.

## What we changed (`adapters/e3_adapter.py`; his files are untouched)
1. **Line length. This is the big one.** His program gets the letter count of each real line; here only word counts are given. We draw a letter count from the learning lines (paragraph ends apart), let his line writer work, and keep the line only if the word count fits. After 1,500 failed tries the word count is forced (0.2 to 0.9% of lines).
   - Price: his program likes about 5% more words per line than the book. Held to the count, its words get 0.02 to 0.09 signs longer in A1, A2 and B1, and 0.11 to 0.20 in B2. It may lose a little on word length and on the variety of words through no fault of his.
   - A first version took lengths from lines with the same word count. It made words longer still, so it was dropped. This was judged on learning sheets only.
2. **Rare signs** ({cto}, @206;) travel as one stand-in letter. He drops them. All four learning files come back identical.
3. **Uncertain spaces** count as spaces, as in the whole battle. He joins them.
4. **Search:** numbers averaged over 4 texts per setting, he uses 1. Our learning halves are a quarter to a third of his, so one text is too noisy.
5. His count of odd words on real text uses only words on which two readings agree. The second reading is not in the learning file, so all words count.
6. The star list is one quire, and his odd-word count compares quires. There, sheets stand in for quires. In A2 one of his ten targets (difference between neighboring pages) cannot be computed and is left out.

## Is the output what he describes?
On the learning sheets, his line writer and ours give similar values on his ten fitted numbers (`e3_check.py e`). The two recency numbers jump around a lot on so little text. As in his own fits, slips are common and similarity between lines fades too slowly with distance.

**File check** (`e3_files.py`; compares with learning sheets only): all eight files hold 40 different texts, keep every sheet, page, line and word count, and pass through the kit without loss.

| File | Signs per word (learning sheets) | Words known from the learning sheets | In copied runs of 4+ | Same, one sign of slack |
|---|---|---:|---:|---:|
| published A1 | 3.81 (3.64) | 73% | 0.00% | 3.4% |
| published A2 | 3.74 (3.64) | 74% | 0.00% | 6.5% |
| published B1 | 4.20 (4.11) | 73% | 0.00% | 2.1% |
| published B2 | 4.55 (4.25) | 69% | 0.00% | 1.6% |
| refitted A1 | 3.69 (3.64) | 79% | 0.05% | 6.5% |
| refitted A2 | 3.69 (3.64) | 74% | 0.02% | 5.4% |
| refitted B1 | 4.20 (4.11) | 74% | 0.00% | 2.0% |
| refitted B2 | 4.49 (4.25) | 71% | 0.00% | 1.3% |

Copying was counted on the first four texts of each file. In A1, A2 and B2 the refit (m 3) forgets sign chains seen fewer than three times, so rare signs nearly vanish: 2 to 3 words per 1,000 carry one in A1, A2 and B2, against 21, 20 and 8 on the learning sheets.

## Run again
From `battle/round2/adapters/`: `python -W ignore -X utf8 -B e3_adapter.py refit A1`, then `write A1 refitted 40`. Seeds 7000 to 7039; the same seeds give the same file (checked on B2). Checks: `e3_check.py`, `e3_files.py`.
