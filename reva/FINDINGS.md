# REVA, the GitHub project's alphabet (2026-12-23)
**What it is.** EVA, proof-read against the scans. The rare letters c, h, g, b, j, u of the ZL transcription are read as misread common ones: c = e, h = e, g = m, b = n, j = d, u = an or in. r and s stay two letters, often confused. Everything else is EVA's list. The six letters are about 430 of the signs in the running text, well under 1%.
So it is a correction of a transcription, not a different idea of what a letter is. It keeps every early decision we doubt (k and t apart, ch and sh, a and o, single i strokes).
**Checked without looking at the scans** (reva.py, reva2.py; which common sign does each rare letter behave like?):

| letter | his reading | what the text says |
|---|---|---|
| c | e | with cth, ckh, cph, cfh as own signs, e comes first, but by only 2 bits (sh is close behind). In the first run, without them, it looked like ch |
| g | m | m is among the best three (d, s, m within 6 bits). Fits, not proved |
| h | e | not supported, not refuted: h stands almost only right after a bench or bench gallows, a place of its own, and this test expects misreadings anywhere. Needs the scans |
| b, j, u | n, d, an/in | 7 to 15 uses; the test is blind that low (2 of 16 planted letters found) |

The test itself is only fair: it names a planted letter's true partner first in 35 of 48 cases at about 100 to 190 uses, and its misses are always close relatives (e and sh, ch and sh, d and s).
**Joining his "a family" (aiin, ar, al, am as one sign each), which his recent work uses as units, costs more:** 12.27, 11.22, 12.32 bits a word for scribes 1 to 3, against 12.12, 11.09, 12.14 with the letters apart.
**Verdict.** His scan evidence (his page shows pairs side by side) is better than ours for these rare letters, and using his corrections is sensible. They are too few to change any result here.
Source: github.com/Bystroushaak/lets_crack_voynich, remotefox/remotefox_eva_errors.md and remotefox_abeceda.md.
