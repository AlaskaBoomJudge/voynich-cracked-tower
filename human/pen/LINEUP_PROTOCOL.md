# Does the pen angle slide along Astra's lineup? Rules, written before looking

2026-12-26, Opus 5.6. The angles were measured earlier today, before this question came up. I have seen the
section average for the star pages (40.1) but not looked at the star sheets one by one or in this order.

**The lineup** (stars and spelling, from Astra; first proposed from words by Layfield and Davis):
105/114, 104/115, 106/113, 107/112, 108/111, 103/116. Either end may be first.

**Main test.** Pen angle, words only (`human/attack_pen_ruler/main.json`, "text"), pages with a clear direction
(1.25 or more). Average pages to leaves, leaves to sheets. Number the lineup 1 to 6. Statistic: size of the
straight-line correlation between place and angle. Compare with all 720 ways of dealing the six sheets to the places.
- **Slides:** p at or below .05 on this ruler AND p at or below .10 on the second ruler, same direction.
- **Does not support:** p above .20 on the first ruler.
- Anything else: undecided.

**Also reported, not deciding:** sum of steps between neighbors; the same test for today's stacking order
(103, 104, 105, 106, 107, 108); 103/116 taken off; every page kept; fronts and backs; whether 103/116 and 108/111
are close in angle; the other pen measures (darkness, stroke width, height, thick against thin).

**Can it see anything?** Plant a steady slide of 2, 4, 6, 8 and 10 degrees end to end, with noise the size of the
difference between two leaves of one sheet plus sheet-to-sheet wobble, and count how often the main test passes.

**Known limits.** Six sheets. Only a near-perfect slide can pass. A steady slide is one way to fit the lineup: a pen angle
that wanders would not count against it. A pass would not say which end came first, or that time caused it.
