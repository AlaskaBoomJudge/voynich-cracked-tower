# Does the drawing change when the scribe changes? Rules, written before any picture was made
2026-12-27, Opus 5.6. The owner's question: one picture artist, and is it the scribes?

**Pages.** Booklets D, E, F, G (f25 to f56), where plant sheets of scribe 1 and of others lie mixed. 16 sheets, 64 pages. Others: D2, E1, E2, F1 (scribe 5), F3, G2 (scribe 2); scribe 1: the other ten. Scribes after Davis, as in oneline/sheets.json. Unit = the sheet.
**Cutting.** ALL 64 pages are cut fresh, in one shuffled order, by the same rules, without looking up the scribe. Old cuts (scribe 1 only) are not used, since two ways of cutting could look like two artists. No page is recut after any score is seen.
**Decks.** Each sheet = one strip with its four plants in random order, drawn as in redraw/draw.py, same settings. Fresh random code per deck.
1. Lines, all one thickness. 2. Shadows. 3. Chopped lines (control: line quality without the plant).
**Readers.** Fresh AI helpers who see one deck only and are told nothing about scribes, sheets or booklets: two for lines, two for shadows, one for chopped. For each of the 120 pairs, 0 to 10: how likely the same person drew both, going by habits of drawing (how leaves, stems, roots and edges are made and laid out), not by kind of plant. Key outside the project until all have answered.
**Score.** Ranks per reader, averaged. (Mean of scribe-1 pairs + mean of others pairs)/2 minus mean of mixed pairs. Null: all 576 ways to deal the labels inside the booklets (smallest p .0017). One-sided.
**Pass.** Lines p <= .025 or shadows p <= .025. Then lines minus chopped, same deals, p <= .05.
**Power.** Points added to true same-group pairs: from what size is it found 80% of the time? If more than 2.5 of 10, a miss is "cannot tell".

| Result | Reading |
|---|---|
| Passes and beats the control | drawing habits change with the scribe. Fits scribes drawing their own pages, or an artist paired with each scribe |
| Passes, control passes too, no gap | pen or line quality changes with the scribe; the design is open |
| Misses with good power | no sign the drawings follow the scribe; fits one artist, or artists not tied to scribes. Not proof of one artist |
| Misses with weak power | cannot tell |

**Also reported, not passes:** the room the text leaves (width to height, size on the page), number of pieces and line share by group, and the score with these taken out; F1 (scribe 5) alone; each reader alone.
**Limits known now.** Outlines were probably drawn before the words, so "artist = scribe" is never shown directly. Sheets of the other scribes may also be from another time or hold other kinds of plants.
