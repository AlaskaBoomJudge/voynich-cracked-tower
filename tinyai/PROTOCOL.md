# Tiny Voynich AI: plan (2026-12-25, written before any result)
**Names:** Jackdaw = this model on the Voynich; Monedula = its twin on Latin.
- **Model:** a small GPT that reads one sign at a time. Only ZL running text (ch, sh, cth... count as one sign), with marks for space, line end, paragraph end and page start. No rules, scribe names or A/B labels are given.
- **Split:** whole sheets (folded pieces) go to 8 groups. For each group a model is trained on 6 others and stopped by its loss on 1 other. It then rates the group it never saw. So every word is rated by a model that did not see its sheet.
- **Context:** the page so far, up to 384 signs (about 65 words). It starts empty at each page.
- **Surprise of a word:** bits for its signs plus the space or line end after it. Shown raw and per sign.
- **A/B question:** loss by number of words already read on the page, for A and B; the same with a model that is told the style. If context is enough, the told model gains only at the page top.
- **Yardsticks:** letter chains (orders 1 to 5, smoothed) on the same split; the same words shuffled within each page (does order help?).
- **Memorizing:** share of runs of 3+ words in new text that also stand in the training sheets, against the held-out sheets.
- **Latin:** the same size model on the same amount of Latin, later.

## A bet, written before any Latin context result (2026-12-25)
Measure: percent drop in bits per sign on the validation groups 0 and 3 from context 12 to context 384. Jackdaw (Voynich): 2.131 to 1.950, 8.5%.
- **Owner:** Monedula (Latin) gains MORE, and longer context keeps paying off longer, because a real book has subjects.
- **Opus 5.6 (65% sure):** Monedula gains LESS, because Latin spelling is settled inside the word.
- Second look, also fixed now: the gain from about one line (48 signs) on, which leaves out the plain word-memory part. Jackdaw: 2.049 to 1.950, 4.8%.
- Known problem: 12 Latin signs hold fewer words than 12 Voynich signs, so short contexts hurt Latin inside words too. That favors the owner on the first measure; the second is fairer to the question of subjects.
- **Flavor or order (added before the Latin result):** the same training on pages whose words are shuffled (zl_mix, latin_mix), context 48 and 384. Flavor gain = gain on shuffled pages from 48 to 384. Order gain = what the unshuffled text gains on top. Only the order part speaks for a text that develops; flavor alone is also expected from copying programs.

## Result of the bet (2026-12-25; not attacked)
- 12 to 384 signs: Voynich 8.5% (groups 8.1, 8.9), Latin 11.8% (11.6, 12.0). **Owner wins the first measure.**
- 48 to 384 signs: Voynich 4.9% (5.0, 4.8), Latin 1.8% (2.0, 1.6). **Opus wins the second measure.** Latin is best at 192, Voynich at 384; both get no better beyond.
- Limits: one Latin book, one run per point, two page groups, one tiny model; 48 signs is about 9 Voynich but fewer Latin words. The Voynich mixes styles A and B and several scribes, the Latin is one text: flavor alone could do this. The shuffled-page test decides between flavor and order.
- **Recipe chosen on validation only (bake.txt):** width 80, 3 layers, 267,600 parameters, dropout .1, context 384 (mean val 1.940). Size 0.13M to 4M all lie within 1.94 to 1.96 once protection fits the size.
- **Problem found 2026-12-25 (prompted by the owner's question "is 1.94 a good score?"):** same pages, same training pages, bits per sign. Voynich: best chain 2.18, AI 1.94 to 1.95 (about 11% better). Latin: best chain (order 4 or 5) 2.04, small AI 2.24, **worse than the chain**. The Latin copy is too small and stopped at the step limit while still improving. **So the Latin half of the context bet is not valid yet**; it must be repeated with a Latin copy that beats the chain. The Latin half of the shuffle test has the same fault.
- **Shuffled words, Voynich half (one shuffle, not attacked):** gain from 48 to 384 signs is 3.2% (2.180 to 2.110) against 4.9% in the real order. Next, fixed before its result: whole lines shuffled inside the page (zl_lines). If its gain stays near 4.9%, the order effect lives inside lines or is line position; if it falls toward 3.2%, neighboring lines matter.

## Rematch with a Latin copy that beats the chain (2026-12-25; four hidden groups, one Latin book; not attacked)
- 48 to 384 signs, validation: Voynich 4.7% (3.9 to 5.5), Latin 0.8% (0.0 to 1.6). Test pages: 4.6 and 0.6%. **Opus wins the second measure, in all four groups.**
- First measure (12 to 384): the Latin copy gets worse with longer memory (1.895 to 1.958 bits). That points to overlearning, not to Latin. **I do not count it for either side.**
- Order or flavor: Voynich with words shuffled 3.2%, with whole lines shuffled 3.9%, untouched 4.7%. So about two thirds is page flavor, the rest is order, about half of it between lines. Latin with words shuffled 1.9%.
- Limit: the two networks differ in size (0.27 and 1.3 million parameters), and the Latin is one text.
