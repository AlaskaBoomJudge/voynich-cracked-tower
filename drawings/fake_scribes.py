"""Can conserve.py tell the two kinds of scribe apart?  Same pages, same line lengths, same drawings.
CHOOSER: words are the page's own, shuffled, never altered. At each drawing the scribe may shift the break by up to J words
         to land on a wanted word (left ends ly/ry/sy, or right starts d/s/y+ch/sh).
CHANGER: same shuffled words, break stays put, but a word beside the drawing is respelled with the observed chance."""
import random, copy
from common import read, ok
from conserve import table, mh, pred, FEATS
import re
NAMES = list(FEATS)[:2]
def base():
    L = [l for l in read("ZL") if not l["first"]]
    pages = {l["page"] for l in L if len(l["segs"]) > 1} & {l["page"] for l in L if len(l["segs"]) == 1}
    return [l for l in L if l["page"] in pages]
def shuffled(L, rng):
    """Shuffle inner words within page and within line type pool, keep outer line edges in place."""
    M = copy.deepcopy(L); slots = {}
    for l in M:
        k = len(l["segs"])
        for si, s in enumerate(l["segs"]):
            for wi in range(len(s)):
                if (si == 0 and wi == 0) or (si == k - 1 and wi == len(s) - 1): continue
                slots.setdefault(l["page"], []).append((s, wi))
    for sl in slots.values():
        ws = [s[i] for s, i in sl]; rng.shuffle(ws)
        for (s, i), w in zip(sl, ws): s[i] = w
    return M
def chooser(L, J, rng):
    M = shuffled(L, rng)
    for l in M:
        if len(l["segs"]) == 1: continue
        words = [w for s in l["segs"] for w in s]; cuts = []; c = 0
        for s in l["segs"][:-1]: c += len(s); cuts.append(c)
        new = []
        for c in cuts:
            opts = [x for x in range(max(1, c - J), min(len(words) - 1, c + J) + 1) if x not in new]
            good = [x for x in opts if x > 1 and re.search(r"[rls]y$", words[x - 1]) or x < len(words) - 1 and re.search(r"^[dsy][cs]h", words[x])]
            new.append(rng.choice(good) if good else (c if c not in new else rng.choice(opts or [c])))
        new = sorted(set(new)); l["segs"] = [words[a:b] for a, b in zip([0] + new, new + [len(words)])]
    return M
def changer(L, rng, py, pd):
    M = shuffled(L, rng)
    for l in M:
        S = l["segs"]
        for a, b in zip(S, S[1:]):
            if len(a) > 1 or a is not S[0]:
                if re.search(r"[rls]$", a[-1]) and rng.random() < py: a[-1] += "y"
            if len(b) > 1 or b is not S[-1]:
                if re.search(r"^[cs]h", b[0]) and rng.random() < pd: b[0] = "d" + b[0]
    return M
def show(tag, make, reps=60):
    res = {f: [] for f in NAMES}
    for r in range(reps):
        M = make(random.Random(r))
        for f in NAMES:
            T = table(M, f); w, e = mh(T); nb = sum(a[0] for R in T.values() for b, a in R if b); xb = sum(a[1] for R in T.values() for b, a in R if b)
            res[f].append((xb / nb, w, e))
    for f in NAMES:
        v = list(zip(*res[f])); m = [sum(x) / reps for x in v]; s = [(sum((y - k) ** 2 for y in x) / reps) ** .5 for x, k in zip(v, m)]
        print(f"{tag:22s}{f:36s} beside {m[0]:5.1%}   whole-line excess {m[1]:+5.1f} ± {s[1]:.1f}   elsewhere {m[2]:+5.1f} ± {s[2]:.1f}")
L = base()
for f in NAMES:
    T = table(L, f); w, e = mh(T); nb = sum(a[0] for R in T.values() for b, a in R if b); xb = sum(a[1] for R in T.values() for b, a in R if b)
    print(f"{'MANUSCRIPT':22s}{f:36s} beside {xb/nb:5.1%}   whole-line excess {w:+5.1f}         elsewhere {e:+5.1f}")
print()
for J in (1, 2, 3, 99): show(f"chooser, shift <= {J}", lambda r, J=J: chooser(L, J, r))
show("changer", lambda r: changer(L, r, .17, .22))
