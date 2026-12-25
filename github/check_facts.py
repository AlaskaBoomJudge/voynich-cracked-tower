"""Re-test three facts from github.com/Bystroushaak/lets_crack_voynich on our own reading of ZL and IT.  python -X utf8 -B github/check_facts.py"""
import os, sys, random, collections; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lists"))
from run import *
R = random.Random(9); G = ("p", "t", "k", "f"); gal = lambda w: w[0] in "ptkf"
for name in ("ZL", "IT"):
    V = HM.voyn("ZL") if name == "ZL" else HM.voyn("IT"); print("\n" + name)
    # 1. no bare gallows opens a word after a drawing (I663)
    a = [0, 0]; s = [0, 0]; m = [0, 0]
    for L in V.values():
        for op, r in L:
            for i, (w, b) in enumerate(r):
                if not w: continue
                t = s if i == 0 and not op else a if i and b and (r[i - 1][1]) else m if i and not b else None
                if t: t[0] += gal(w); t[1] += 1
    print(f"1. words opening with a bare gallows: line starts inside a paragraph {s[0]}/{s[1]}, beside a drawing (either side) {a[0]}/{a[1]}, inside lines {m[0]}/{m[1]}")
    # 2. first sign of a line avoids the first sign above (I670); lines dealt again inside the page
    P = [[r[0][0][0] for op, r in L if not op and r and r[0][0]] for L in V.values()]; f = lambda P: sum(x == y for l in P for x, y in zip(l, l[1:])); o = f(P); n = [f([R.sample(l, len(l)) for l in P]) for _ in range(500)]
    print(f"2. a line opens with the same sign as the line above: {o}; lines dealt again {sum(n)/500:.1f} (lowest {min(n)}, highest {max(n)})")
    # 3. the -n > -y > qo- > -n one-way chain (I646), language B
    B = {q: L for q, L in HM.voyn(name, "B").items()}; k = lambda w: "Q" if w.startswith("qo") else "N" if w[-1] == "n" else "Y" if w[-1] == "y" else "."; c = collections.Counter()
    for L in B.values():
        for _, r in L:
            for (x, _), (y, _) in zip(r, r[1:]):
                if x and y: c[k(x) + k(y)] += 1
    print("3. order in B: n>y", c["NY"], "y>n", c["YN"], "| y>qo", c["YQ"], "qo>y", c["QY"], "| qo>n", c["QN"], "n>qo", c["NQ"])
    # 4. A B A repeats against a chain that keeps every neighbour pair (their "2.6 times in B, 1.9 in A")
    for lang in ("A", "B"):
        U = HM.voyn(name, lang); T = []; nx = collections.defaultdict(list)
        for L in U.values():
            for _, r in L:
                w = [x for x, _ in r]
                for i in range(len(w) - 1):
                    if w[i] and w[i + 1]: nx[w[i]].append(w[i + 1])
                    if i + 2 < len(w) and all(w[i:i + 3]): T.append(w[i:i + 3])
        C = {w: collections.Counter(v) for w, v in nx.items()}; e = sum(C[b][a] / len(nx[b]) for a, b, _ in T); o = sum(a == c_ for a, _, c_ in T); print(f"4. A B A repeats, language {lang}: {o} seen, {e:.1f} expected from neighbour pairs of the whole language = {o/e:.2f}")
