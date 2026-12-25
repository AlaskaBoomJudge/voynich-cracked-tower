# Added sign or preferred word? The page test (2026-12-24, quick, not attacked)
**Short answer: not settled, with a slight lean to "preferred".**
Idea: if a line-first word such as *dshedy* is *shedy* with a sign added, *dshedy* should be common on the pages where *shedy* is common. Fake books of both kinds were made on the real layout first. 141 pages, 2,388 line-first words, 840 usable (393 in the strict set).

1. First version (test.py, result.txt): the two fakes were told apart 83% (strict) and 92% (wide) of the time, below what we wanted, and the "preferred" fake was poor: its untouched words followed their page less than in the real book (-0.93 v -0.67). The real value looked "added" (-0.66; added -0.88 to -0.64, preferred -1.00 to -0.77), but a poor fake makes that worthless.
2. Fairer "preferred" fake (test2.py, result2.txt), where words follow the page as in the real book: the original measure no longer tells the fakes apart (32% and 46%, no better than a coin).
3. A second measure, chosen after step 1: is the base word lifted MORE than the other one-sign neighbours of the written word? Wide set, fakes told apart 97%: real +0.12; added +0.30 [+0.14, +0.46]; preferred +0.07 [-0.07, +0.23]. The real book fits "preferred" and falls just outside "added". Strict set: only 75% apart, real fits both.

Limits: the deciding measure was picked after seeing the first run and is one of four; the real value misses the "added" range narrowly; the "added" fake assumes the writer drew base words from the same page at a tuned rate; a mixture of both stories was not tested; one transcription only.
