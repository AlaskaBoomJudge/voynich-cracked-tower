"""Exploratory.  Does the magic-word result survive setting aside each source's commonest words (the trap found in the handwritten samples)?
Also: which words are alike two apart in the Voynich?"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from run_shared import *
from follow_lib import *
def strip(U, k):
    out = []
    for W in U:
        c = {w for w, _ in collections.Counter(W).most_common(k)}; out.append([w for w in W if w not in c])
    return cut(out)
H = HM.hand(); P_ = "data__voynich-units__herbal__pliny_the_elder.naturalis_historia.part.5.books_21-25.tess"; S = "data__controls__selfcitation__selfcite_seed%d.txt"
src = [("Voynich ZL", flat(HM.voyn())), ("Voynich IT", flat(HM.voyn("IT"))), ("38 people inventing", flat(H)), ("Latin", flat(HM.wrapped(P_, H, True))), ("German", flat(HM.wrapped("lm_german.txt", H)))] + [(f"fake text {s}", flat(HM.wrapped(S % s, H))) for s in (1, 2, 3)]
f = lambda c: f"{100*c[0]:+5.2f} [{100*c[1]:+.2f}, {100*c[2]:+.2f}]"
print("Extra likeness of neighbours (points), after setting aside each page's or sample's commonest words")
c = ci(dose(M)); print(f"  {'REAL MAGIC WORDS':22s}none set aside {f(c[0])}   look-alikes {c[1][0]:.2f} [{c[1][1]:.2f}, {c[1][2]:.2f}]")
nolat = [[w for w in r if not (w in X.SHORT or X.END.match(w))] for r in M]; c = ci(dose(nolat)); print(f"  {'  no Latin endings':22s}{sum(map(len, nolat))} words      {f(c[0])}   look-alikes {c[1][0]:.2f}")
big = max(range(len(M)), key=lambda i: len(M[i])); top = sorted(range(len(M)), key=lambda i: -est(dose([M[i]]))[0])[:2]
for t, d in (("  without longest", {big}), ("  without top two", set(top))): c = ci(dose([m for i, m in enumerate(M) if i not in d])); print(f"  {t:22s}               {f(c[0])}   look-alikes {c[1][0]:.2f}")
for t, U in src:
    r = []
    for k in (0, 5, 10):
        c = ci(dose(strip(U, k))); r.append(f"{k:2d}: {f(c[0])} look-alikes {c[1][0]:.2f} [{c[1][1]:.2f}, {c[1][2]:.2f}]")
    print(f"  {t:22s}" + "   ".join(r), flush=True)
print("\nVoynich inside lines, inner words: same class as the neighbour 1, 2, 3 apart, ratio to chance (five-line pieces)")
C = {"starts qo": lambda w: w[:2] == "qo", "starts ch or sh": lambda w: w[:2] in ("ch", "sh"), "ends dy": lambda w: w[-2:] == "dy", "ends in-type": lambda w: w[-1] == "n", "ends l or r": lambda w: w[-1] in "lr", "5 letters or more": lambda w: len(w) >= 5}
for nme in ("ZL", "IT"):
    P = lines(HM.voyn(nme), True); print("  " + nme)
    for t, g in C.items():
        r = []
        for gap in (1, 2, 3):
            o = e = 0
            for p in P:
                W = [g(w) for l in p for w in l]; n = len(W); k = sum(W); m = sum(max(0, len(l) - gap) for l in p)
                o += sum(g(l[i]) and g(l[i + gap]) for l in p for i in range(len(l) - gap)); e += k * (k - 1) / max(1, n * (n - 1)) * m
            r.append(f"{o:5d}/{e:7.1f} = {o/e:.2f}")
        print(f"    {t:20s}" + "    ".join(r))
