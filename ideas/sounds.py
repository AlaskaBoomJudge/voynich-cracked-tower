"""Can signs be sorted into sounds?  Sukhotin's vowel finder, how locked signs are to a place in the word, and how guessable the next sign is."""
import io, os, sys, re, math, random, contextlib, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [os.path.join(ROOT, "drawings"), os.path.join(ROOT, "ideas")]
with contextlib.redirect_stdout(io.StringIO()): import language as G
from base import units, read, ok
def sukhotin(W):
    M = collections.defaultdict(collections.Counter)
    for w in W:
        for a, b in zip(w, w[1:]):
            if a != b: M[a][b] += 1; M[b][a] += 1
    s = {a: sum(M[a].values()) for a in M}; V = []
    while True:
        a = max((x for x in s if x not in V), key=lambda x: s[x], default=None)
        if a is None or s[a] <= 0: return V
        V.append(a)
        for b in M:
            if b not in V: s[b] -= 2 * M[a][b]
def alternation(W, V):
    n = k = 0
    for w in W:
        for a, b in zip(w, w[1:]): n += 1; k += (a in V) != (b in V)
    return k / n
def locked(W):
    """mutual information between a sign and its place (first, last, middle), bits; words of 3+ signs"""
    J = collections.Counter()
    for w in W:
        if len(w) > 2:
            for i, c in enumerate(w): J[c, "F" if i == 0 else "L" if i == len(w) - 1 else "M"] += 1
    n = sum(J.values()); A, B = collections.Counter(), collections.Counter()
    for (c, p), v in J.items(): A[c] += v; B[p] += v
    return sum(v / n * math.log2(v * n / A[c] / B[p]) for (c, p), v in J.items())
def h2(W):
    P, S = collections.Counter(), collections.Counter()
    for w in W:
        w = "^" + w + "$"
        for a, b in zip(w, w[1:]): P[a, b] += 1; S[a] += 1
    n = sum(S.values()); return -sum(v / n * math.log2(v / S[a]) for (a, _), v in P.items())
P = "data__voynich-units__herbal__pliny_the_elder.naturalis_historia.part.5.books_21-25.tess"
def V_(lang=None, name="ZL"): return [w for l in read(name) if lang in (None, l["lang"]) for s in l["segs"] for w in s if ok(w)]
T = [("Latin", G.words(P, True)), ("German", G.words("lm_german.txt")), ("Italian", G.words("data__voynich-units__italian__26166.txt")), ("Voynich, single letters", V_()), ("Voynich, joined signs", [units(w) for w in V_()]), ("  dialect A, joined", [units(w) for w in V_("A")]), ("  dialect B, joined", [units(w) for w in V_("B")]), ("  IT reading, joined", [units(w) for w in V_(None, "IT")]), ("Naibbe cipher of Latin", G.words("data__controls__naibbe__naibbe_caesar_ciphertext_lines.txt"))]
print(f"{'':26s}{'vowel-like signs, strongest first':38s}{'alternation':>12s}{'locked to place':>17s}{'next-sign surprise':>20s}")
for t, W in T:
    v = sukhotin(W); print(f"{t:26s}{' '.join(v[:12]):38s}{alternation(W, v):12.0%}{locked(W):13.2f} bits{h2(W):15.2f} bits")
print("(units() writes ch as C, sh as S, cth/ckh/cph/cfh as capitals or joined signs, see drawings/undo.py)")
