"""Attack 5: shape numbers of Voynich and self-copying text with other random halves"""
import sys; sys.path[:0]=["numerals","pixels","numerals/attack"]
from a1 import *; from part1 import score,show,first
from make import join
if __name__=="__main__":
    V=voy(); J=[(f"Voynich {h} seed {s}",first([w for w in flat(V[h]) if "?" not in w],9999),s) for h in V for s in(2,3,4)]+[(f"self-copying {k} seed {s}",first([join(w) for w in rd(f"recut/texts/selfcopy_{k}.txt")],9999),s) for k in(1,2) for s in(2,3)]
    with Pool(4) as p:
        for r in p.imap(score,J): show(r)
