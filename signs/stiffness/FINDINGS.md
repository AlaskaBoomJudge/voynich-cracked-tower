# Do the parts of one letter wobble less than two neighbouring letters? (2026-12-23)
**The user's idea:** if two strokes are one letter, their distance should vary less than the distance between two letters. Exploratory, no rules fixed in advance, one evening's work, not checked by anyone else.

1. **It works on the user's own page** (user_page.py; known answer; lines whose shape count did not match were skipped). Sideways wobble as a share of letter height: dot inside the square 0.05 (21 cases), dot above the cross 0.10 (17), neighbouring letters in a word 0.17 (106). Up and down it does not separate them (0.06, 0.08, 0.09).
2. **Voynich, first try** ([voynich.txt](voynich.txt)): the halves of ch (0.08 to 0.11) and sh (0.12 to 0.14) came out among the stiffest, as they should. So did a-i (0.10 to 0.11, all three scribes). **Do not use:** where ink touches the cut line the gap is constant by construction.
3. **Voynich, only separate pieces of ink** ([separate.txt](separate.txt), mostly scribe 3): a-i 0.18, i-i 0.19, i-n 0.22, a-l 0.17, a-r 0.21, d-y 0.25, o-k 0.29, o-l 0.35, o-r 0.47. The wobble grows with the size of the gap, at roughly the same rate for all pairs. So this shows which signs sit close, not which are one letter.
4. **Lead:** a sits close to i, l and r, while o stands apart from l, r and k. That could be the shape of a, or a+next as a group.

5. **Real medieval letters** (medieval.py; test part of [Corpus Litterarum](https://zenodo.org/records/16995048), CC BY 4.0, two St. Gallen books of the 700s; stroke finder checked by eye on three lines only). Upright strokes inside one letter (n, m, u: 943 distances) against strokes on either side of a letter border (367): middle distance 0.79 and 0.79 of the letter height, wobble 0.18 and 0.13. **No difference to use.** A between-letter distance is the larger one 49% of the time.

**So:** in this medieval hand the spacing of upright strokes does not show where one letter ends. The idea works for a symbol alphabet like the user's, not here. It also means the loose, even strokes of aiin are no argument against it being one letter.

6. **A real case of "two that is one"** ([one_or_two.png](one_or_two.png)): in these books the letter a is drawn as two separate curves, like cc, and looks much like Voynich ee. That is a likeness, not a match: the script is about 700 years older. It shows that ee may be one letter; it does not show that it is.
