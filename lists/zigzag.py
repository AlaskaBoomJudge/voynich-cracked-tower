"""Name, number, name, number...: likeness should zigzag with distance (2, 4, 6 high; 1, 3, 5 low).
Checked on a made-up list of Latin words with Roman numerals, clean and with every fourth numeral missing."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from two_apart import *
def boot2(P, g):
    v = []
    for _ in range(200): v.append(extra([R.choice(P) for _ in P], g))
    v.sort(); return f"{extra(P, g):+5.2f} [{v[5]:+.2f},{v[194]:+.2f}]"
def roman(n):
    s = ""
    for v, r in ((50, "l"), (40, "xl"), (10, "x"), (9, "ix"), (5, "v"), (4, "iv"), (1, "i")):
        while n >= v: s += r; n -= v
    return s
H = HM.hand(); lat = [w for L in HM.wrapped("data__voynich-units__herbal__pliny_the_elder.naturalis_historia.part.5.books_21-25.tess", H, True).values() for _, r in L for w, _ in r if len(w) > 4]
def made(drop):
    out, i = [], 0
    for _ in range(100):
        p = []
        for _ in range(18):
            l = []
            while len(l) < 9:
                l.append(lat[i]); i = (i + 1) % len(lat)
                if R.random() >= drop: l.append(roman(R.randint(1, 60)))
            p.append(l[1:-1])
        out.append(p)
    return out
print("Extra likeness by distance inside a line (inner words)\n" + " " * 34 + "".join(f"{g} apart".ljust(21) for g in range(1, 7)))
for t, P in [("Voynich ZL", rows()), ("Voynich IT", rows("IT")), ("Voynich RF", rows("RF")), ("made-up name-number list", made(0)), ("same, a quarter of numbers gone", made(.25))]:
    print(f"{t:34s}" + "".join(boot2(P, g).ljust(21) for g in range(1, 7)), flush=True)
print("\nSame word kind at each distance, found over chance, Voynich ZL")
K = {"starts qo": lambda w: w[:2] == "qo", "starts ch/sh": lambda w: w[:2] in ("ch", "sh"), "starts o (not qo)": lambda w: w[0] == "o", "starts d": lambda w: w[0] == "d", "has aiin": lambda w: "aii" in w, "ends dy": lambda w: w[-2:] == "dy", "ends l": lambda w: w[-1] == "l", "ends r": lambda w: w[-1] == "r", "has tall sign": lambda w: any(c in w for c in "ktpf"), "short, under 5": lambda w: len(w) < 5}
P = rows()
for t, g in K.items():
    r = []
    for gap in range(1, 7):
        o = e = 0
        for p in P:
            W = [g(w) for l in p for w in l]; n = len(W); k = sum(W); m = sum(max(0, len(l) - gap) for l in p); o += sum(g(l[i]) and g(l[i + gap]) for l in p for i in range(len(l) - gap)); e += k * (k - 1) / (n * (n - 1)) * m
        r.append(f"{o/e:5.2f}")
    print(f"  {t:20s}" + "   ".join(r))
