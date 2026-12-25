# Page key or drift? (written 2026-12-24 before scoring; the user's idea)
Seen before writing: the pixel pictures, and one level table (A/B 3.1, sheet 2.0, page 0.7, paragraph 1.7, line 1.0% of colour differences), which already hints at changes inside pages.
Words: inside paragraphs, leaving out paragraph top lines and the first and last word of every line. Cut each page into chunks of about 30 words that never cross a paragraph end or a page. Colour = the three pixel values.
**Main score:** the cliff. Likeness (product of centred chunk means) of pairs of chunks 1 to 3 chunks apart on the SAME page, minus pairs the same distance apart over a page turn between consecutive pages of the same scribe, spelling type (A/B) and section. Divided by the same-page likeness: 1 = everything changes at the page turn (key per page), 0 = the page turn does not matter (drift). Centred on scribe + type + section. Range by redrawing whole sheets.
**Second score:** the fade inside pages: likeness at 1 chunk apart against 4 or more apart on the same page. A key held for the page gives no fade; drift fades.
**Practice:** Voynich words redrawn from (a) each page's own word stock = key per page, (b) a smoothly moving stock = drift, (c) key per sheet, (d) key per paragraph. Judged only if (a) and (b) come apart in at least 9 of 10 runs.

**Result of the first score:** practice passed; Voynich cliff 0.20 [-0.51, 0.45], too wide to decide. The per-scribe lines crashed on a page without a scribe tag (fixed).
**Second version, written after seeing that:** same chunks, pairs, fakes and pass rule, but likeness is measured on 60 features (the 20 commonest starts, middles and ends), each scaled by its spread. Same threshold rule. This is a second look and is reported as one.
**Stripe check:** the offset map again after removing the average colour of each place in the line (counted from the left and from the right, by scribe and paragraph line type).
