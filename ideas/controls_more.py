"""Idea 3: does the look-alike result hold in other transcriptions, both dialects, equal word blocks, and more controls?"""
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from controls import *
def pages(name, lang=None):
    q = collections.OrderedDict()
    for l in read(name):
        if lang is None or l["lang"] == lang: q.setdefault(l["page"], []).append([w if ok(w) else None for s in l["segs"] for w in s])
    return list(q.values())
def go(t, B): print(f"  {t:30s}", measure(B, plain, 40), flush=True)
for nme in ("ZL", "IT", "RF"): go("Voynich " + nme, pages(nme))
go("Voynich dialect A", pages("ZL", "A")); go("Voynich dialect B", pages("ZL", "B"))
go("Voynich, blocks like controls", blk([w for q in pg.values() for l in q for w in l if w][:n]))
go("Italian", blk(other("data__voynich-units__italian__26166.txt")[:n])); go("fake text seed 3", blk(other("data__controls__selfcitation__selfcite_seed3.txt")[:n]))
go("Naibbe, natural history", blk(other("data__controls__naibbe__greshko_nathist_output_ciphertext.txt")[:n]))
