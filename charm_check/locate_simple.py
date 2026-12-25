# Independent check of "the spelling gives away where the drawing is".
# No code shared with the other study: naive Bayes on two letters, trained on the other half of the leaves.
import re, sys, math, collections, random
raw = open(sys.argv[1], encoding="utf-8", errors="replace").read().splitlines()
LOC = re.compile(r"^<f(\d+)([rv]\d?)\.(\d+),([^>]*?)(P[01])>\s+(.*)$")
def clean(t):
    t = re.sub(r"<!.*?>", "", t); prev = None
    while prev != t:
        prev = t; t = re.sub(r"\[([^\]:]*):[^\]]*\]", r"\1", t)
    return t.replace("<%>", "").replace("<$>", "").replace("{", "").replace("}", "")
lines = []
for r in raw:
    m = LOC.match(r)
    if not m: continue
    segs = [[w for w in re.split(r"[.,]", s) if w] for s in clean(m.group(6)).split("<->")]
    if any(not s for s in segs): continue
    words = [w for s in segs for w in s]
    if not all(re.fullmatch(r"[a-z]+", w) for w in words): continue
    brk = []; k = 0
    for s in segs[:-1]:
        k += len(s); brk.append(k - 1)          # index of the space after word k-1
    lines.append((int(m.group(1)), words, brk))
def feats(words, i):
    return ("L" + words[i][-1], "R" + words[i + 1][0])
def run(test_half, shuffle=False):
    rng = random.Random(1)
    brk_c, ord_c = collections.Counter(), collections.Counter()
    for leaf, words, brk in lines:
        if leaf % 2 == test_half: continue
        for i in range(len(words) - 1):
            for f in feats(words, i): (brk_c if i in brk else ord_c)[f] += 1
    nb, no = sum(brk_c.values()) / 2, sum(ord_c.values()) / 2
    def score(f): return math.log((brk_c[f] + 0.5) / (nb + 12)) - math.log((ord_c[f] + 0.5) / (no + 12))
    hit = chance = n = 0
    for leaf, words, brk in lines:
        if leaf % 2 != test_half or len(brk) != 1 or len(words) < 4: continue
        cand = list(range(len(words) - 1))
        sc = [sum(score(f) for f in feats(words, i)) for i in cand]
        if shuffle: rng.shuffle(sc)
        best = max(sc); top = [i for i, s in zip(cand, sc) if s == best]
        hit += (brk[0] in top) / len(top); chance += 1 / len(cand); n += 1
    return hit, chance, n
H = C = N = S = 0
for half in (0, 1):
    h, c, n = run(half); s, _, _ = run(half, True)
    H += h; C += c; N += n; S += s
    print(f"test half {half}: {h:.0f} of {n} located, uniform guess {c:.0f}")
print(f"both halves: {H:.0f} of {N} = {H / N:.1%}; uniform guess {C:.0f} = {C / N:.1%}; same scores shuffled within the line {S:.0f}")
