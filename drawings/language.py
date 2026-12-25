"""Do certain words follow certain other words?  Real language yes.  Test as written and with the prefixes undone.
Every text: 28,000 words, blocks of about one page (160 words) and lines of 8 (Voynich keeps its own lines and pages)."""
import re, random, collections, os, unicodedata
from common import read, ok, ROOT
from undo import chain, u_y, u_d, u_tall, u_q, u_da
D = os.path.join(ROOT, "data/raw/rt2026/"); N = 28000
def words(f, tess=False):
    t = open(D + f, encoding="utf-8", errors="replace").read()
    if tess: t = "\n".join(re.sub(r"^<[^>]*>", "", x) for x in t.splitlines())
    t = unicodedata.normalize("NFC", t.lower().replace("v", "u").replace("j", "i") if tess else t.lower())
    return re.findall(r"[^\W\d_]+", t)[1500:1500 + N]
def blocks(W): 
    L = [W[i:i + 8] for i in range(0, len(W), 8)]; return [L[i:i + 20] for i in range(0, len(L), 20)]
def voy(name="ZL"):
    P = collections.OrderedDict()
    for l in read(name): P.setdefault(l["page"], []).append([w for s in l["segs"] for w in s])
    return [[[w if ok(w) else None for w in l] for l in p] for p in P.values()]
def app(B, f): return [[[f(w) or w if w else None for w in l] for l in b] for b in B]
def dress(B, rng, noise):
    """Voynich-like dressing on Latin: a small prefix set by the previous word's ending, plus noise; -y after r/l/s at line ends."""
    out = []
    for b in B:
        nb = []
        for l in b:
            nl = []; prev = "^"
            for i, w in enumerate(l):
                p = "" if rng.random() < .35 else ("Q" if prev in "aeiou" else "D" if prev in "smnr" else "Y")
                if rng.random() < noise: p = rng.choice(["", "Q", "D", "Y", "O"])
                nl.append(p + w + ("Y" if w[-1] in "rls" and (i == len(l) - 1 or rng.random() < .03) else "")); prev = w[-1]
            nb.append(nl)
        out.append(nb)
    return out
def pairs(B, k): return [(l[i], l[i + k]) for b in B for l in b for i in range(len(l) - k) if l[i] and l[i + k]]
def rep(P): return sum(c for (a, b), c in collections.Counter(P).items() if c > 1 and a != b)
def same(P): return sum(a == b for a, b in P)
def stats(B, k=1, reps=30, seed=1):
    P = pairs(B, k); r, s = rep(P), same(P); rng = random.Random(seed); R = []; S = []
    for _ in range(reps):
        X = []
        for b in B:                                   # shuffle words within the page, keep line lengths and gaps
            f = [w for l in b for w in l if w]; rng.shuffle(f); it = iter(f); X.append([[next(it) if w else None for w in l] for l in b])
        Q = pairs(X, k); R.append(rep(Q)); S.append(same(Q))
    m = sum(R) / reps; sd = (sum((x - m) ** 2 for x in R) / reps) ** .5; return r / m, (r - m) / sd, s / max(.5, sum(S) / reps)
five = chain(u_y, u_d, u_tall, u_q, u_da)
runs = lambda w: re.sub(r"i+", "i", re.sub(r"e+", "e", five(w)))
def stem(w): return re.sub(r"[yn]$", "", re.sub(r"^[qoyds]+(?=.)", "", runs(w))) or w
V = voy(); lat = blocks(words("data__voynich-units__herbal__pliny_the_elder.naturalis_historia.part.5.books_21-25.tess", True)); rng = random.Random(4)
undress = lambda w: re.sub(r"Y$", "", re.sub(r"^[QDYO]", "", w))
T = [("Voynich as written", V), ("Voynich, five edits undone", app(V, five)), ("Voynich, also e and i runs merged", app(V, runs)), ("Voynich, bare stems", app(V, stem)),
     ("Voynich dialect A as written", None), ("Voynich dialect B as written", None),
     ("Latin herbal (Pliny)", lat), ("Latin dressed, no noise", dress(lat, rng, 0)), ("Latin dressed, 40% noise", dress(lat, rng, .4)), ("  the same, undressed again", app(dress(lat, random.Random(4), .4), undress)),
     ("Italian", blocks(words("data__voynich-units__italian__26166.txt"))), ("German", blocks(words("lm_german.txt"))),
     ("Latin in Naibbe cipher", blocks(words("data__controls__naibbe__naibbe_caesar_ciphertext_lines.txt"))), ("Fake text (self-copying)", blocks(words("data__controls__selfcitation__selfcite_seed1.txt")))]
lang = {l["page"]: l["lang"] for l in read("ZL")}; pg = list(collections.OrderedDict.fromkeys(l["page"] for l in read("ZL")))
T[4] = (T[4][0], [b for p, b in zip(pg, V) if lang[p] == "A"]); T[5] = (T[5][0], [b for p, b in zip(pg, V) if lang[p] == "B"])
print(f"{'':36s}{'words':>7s}{'kinds':>7s} | repeated pairs, observed/shuffled:   next word      2 on     3 on | same word twice running, obs/shuffled")
for t, B in T:
    f = [w for b in B for l in b for w in l if w]; a = [stats(B, k) for k in (1, 2, 3)]
    print(f"{t:36s}{len(f):7d}{len(set(f)):7d} | {'':37s}{a[0][0]:5.2f} (z {a[0][1]:+5.1f})  {a[1][0]:5.2f}    {a[2][0]:5.2f} | {a[0][2]:5.2f}", flush=True)
