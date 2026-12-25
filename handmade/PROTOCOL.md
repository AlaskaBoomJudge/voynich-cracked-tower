# Do people inventing words by hand do what the Voynich scribes did?

Written 2026-12-23 by Claude Opus 5.6, after seeing the file list, word counts and the first six lines of five samples, and before any test on them.

**Data.** `data/raw/gibberish2022/gibberish_transcriptions.zip`, 38 text files of invented writing, 79 to 482 words each, line breaks kept (Gaskell and Bowern 2022, https://github.com/danielgaskell/voynich). SHA-256 a4bfa58af956603ab6607227ad640e01cb695c7b492c6914488bd30f6d0aebbe. The paper speaks of 42 volunteers; 38 files are present.

**Units.** One writer is one unit. One Voynich page with at least 80 running-text words is one unit. Controls (Latin, German, Italian, Naibbe cipher, three runs of the self-copying program) are cut into units with the writers' word counts and wrapped to the writer's own typical line width in letters.

**Cleaning.** Lower case, letters only. Voynich words with rare or uncertain signs are dropped and break adjacency.

## Test A, look-alikes
Neighbours in a line that are identical or one letter apart (both at least two letters long), divided by the average after shuffling words within the unit. Pool by summing over units. 95% interval by resampling units.
- **Pass:** the whole interval for the handwritten samples is above 1.
- Report whether it includes the Voynich value. Also report with exact doubles left out.

## Test B, line edges
For each unit, distance between the first-letter mix of line-opening words and of mid-line words, minus the average distance when position labels are shuffled within the unit. The same for the last letters of line-closing words. Average over units, interval by resampling units. Openings of paragraphs (first line of file or after a blank line) are left out. Voynich words beside drawings are left out.
- **Pass:** the whole interval is above 0.
- Report whether it reaches the Voynich value.

## What each outcome would mean
- Both pass at Voynich strength: ordinary human invention is enough for these two features. It would not show the manuscript is meaningless.
- A passes and B fails or is much weaker: line-edge spelling needs something beyond plain invention, such as a rule, a habit of the script or an encoding.
- A fails: the case for idea 3 weakens.

**My guess beforehand:** A passes, B is much weaker than in the Voynich.

**Limits known now.** Modern volunteers using the Latin alphabet, one sitting, about a page each. No drawings. Nothing here can test drift across pages.
