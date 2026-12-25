"""Is it shorthand Latin?  Squeeze real Latin in several ways and measure three things the Voynich shows:
order (repeated neighbouring pairs / shuffled), doubled words (/ shuffled), look-alike neighbours (/ shuffled).  28,000 words each, same block sizes."""
import io, os, sys, re, random, contextlib
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [os.path.join(ROOT, "drawings"), os.path.join(ROOT, "handmade")]
with contextlib.redirect_stdout(io.StringIO()): import language as G
from run import near
P = "data__voynich-units__herbal__pliny_the_elder.naturalis_historia.part.5.books_21-25.tess"
V = [w for b in G.V for l in b for w in l if w][:28000]; LAT = G.words(P, True)
END = [("orum", "4"), ("arum", "4"), ("ibus", "9"), ("bus", "9"), ("us", "9"), ("rum", "4"), ("que", "3"), ("um", "~"), ("am", "~"), ("em", "~"), ("ur", "2"), ("is", "8"), ("er", "7"), ("es", "8")]
STA = [("con", "9"), ("com", "9"), ("per", "p"), ("prae", "p"), ("pro", "p"), ("pre", "p"), ("quod", "q"), ("qui", "q"), ("quae", "q"), ("est", "e")]
def scribe(w):
    for a, b in STA:
        if w.startswith(a): w = b + w[len(a):]; break
    for a, b in END:
        if w.endswith(a) and len(w) > len(a): w = w[:-len(a)] + b; break
    return re.sub(r"(?<=.)[mn](?=[^aeiou])", "", w)
def look(B, reps=20):
    rng = random.Random(2); f = lambda X: sum(near(a, b) > 0 for q in X for l in q for a, b in zip(l, l[1:])); o = f(B); m = 0
    for _ in range(reps):
        X = []
        for q in B:
            p = [w for l in q for w in l]; rng.shuffle(p); it = iter(p); X.append([[next(it) for _ in l] for l in q])
        m += f(X) / reps
    return o / m
S = [("Voynich", V, None), ("Latin, plain", LAT, None), ("Latin, medieval style shorthand", LAT, scribe), ("  same, vowels dropped too", LAT, lambda w: re.sub(r"(?<=.)[aeiouy]", "", scribe(w))), ("Latin, consonants only", LAT, lambda w: re.sub(r"[aeiouy]", "", w) or w[0]),
     ("Latin, first two + last letter", LAT, lambda w: w if len(w) < 4 else w[:2] + w[-1]), ("Latin, first + last letter", LAT, lambda w: w if len(w) < 3 else w[0] + w[-1]), ("Latin, first three letters", LAT, lambda w: w[:3]), ("Latin, first letter only", LAT, lambda w: w[0])]
print(f"{'':34s}{'kinds':>7s}{'letters/word':>14s}{'order':>8s}{'doubled':>9s}{'look-alike':>12s}")
for t, W, f in S:
    W = [f(w) for w in W] if f else W; B = G.blocks(W); r = G.stats(B, 1, 15)
    print(f"{t:34s}{len(set(W)):7d}{sum(map(len, W))/len(W):14.1f}{r[0]:8.2f}{r[2]:9.2f}{look(B):12.2f}", flush=True)
