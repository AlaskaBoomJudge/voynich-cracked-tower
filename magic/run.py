"""Measures of PROTOCOL.md.  python -B magic/run.py"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from run_shared import *
T = texts(); f = lambda c, d=2: f"{c[0]:.{d}f} [{c[1]:.{d}f}, {c[2]:.{d}f}]"
print(f"{'':22s}{'words':>7s}{'length':>8s} | MAIN: extra likeness of neighbours, points out of 100 | look-alikes (ratio) | same first letter | same last two letters")
for t, P in T:
    D = dose(P); c = ci(D); n = sum(map(len, P)); s = [100 * x for x in c[0]]
    print(f"{t:22s}{n:7d}{sum(len(w) for p in P for w in p)/n:8.1f} | {s[0]:+5.2f} [{s[1]:+.2f}, {s[2]:+.2f}] on a base of {100*sum(d[1] for d in D)/sum(d[-1] for d in D):4.1f}     | {f(c[1])} | {f(c[2])} | {f(c[3])}", flush=True)
print("\nExtra likeness of words 1, 2, 3, 5 apart (points)")
for t, P in T[:7] + T[10:11]: print(f"  {t:22s}" + "  ".join(f"{100*est(dose(P, gap=g))[0]:+.2f}" for g in (1, 2, 3, 5)))
print("\nEach magic passage: extra likeness, first words")
for r, d in zip(M, dose(M)): print(f"  {len(r):4d}  {100*(d[0]-d[1])/d[-1]:+6.2f}   {' '.join(r[:7])}")
