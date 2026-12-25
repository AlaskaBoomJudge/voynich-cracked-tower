"""Did the drawing cut words in two?  Glue the pieces and see whether they make a known word more often than chance."""
import collections, random
from common import read, ok
for name in ("ZL", "IT"):
    L = read(name); V = collections.Counter(w for l in L for s in l["segs"] for w in s if ok(w)); by = collections.defaultdict(list); inn = [0, 0]
    for l in L:
        for a, b in zip(l["segs"], l["segs"][1:]):
            if ok(a[-1]) and ok(b[0]): by[l["page"]].append((a[-1], b[0]))
        for s in l["segs"]:
            for a, b in zip(s, s[1:]):
                if ok(a) and ok(b): inn[0] += V[a + b] >= 3; inn[1] += 1
    hit = lambda P: sum(V[a + b] >= 3 for a, b in P); o = sum(map(hit, by.values())); n = sum(map(len, by.values())); r = random.Random(1); v = []
    for _ in range(1000):
        t = 0
        for P in by.values():
            R = [b for _, b in P]; r.shuffle(R); t += hit(list(zip([a for a, _ in P], R)))
        v.append(t)
    print(f"{name}: glued across drawing makes a word seen 3+ times: {o}/{n} = {o/n:.1%}; partners shuffled within page {sum(v)/len(v)/n:.1%}; ordinary spaces {inn[0]/inn[1]:.1%}; share of shuffles as high {sum(x>=o for x in v)/1000:.3f}")
