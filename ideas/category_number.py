"""IDEAS 4 and 5. Category language: labels of one kind should share a slot.  Numbers: labels in a ring should count."""
from base import *
M = meta(); rng = random.Random(1)
FE = {"first sign (undone)": lambda w: units(core(w) or w)[:1], "first tall/bench": lambda w: (re.findall(r"[ktpfKTPFCS]", units(w)) or ["-"])[0], "prefix": lambda w: re.match(r"(qo|[oyqds])?", w).group(0),
      "e length": lambda w: max([len(x) for x in re.findall(r"e+", w)] or [0]), "i length": lambda w: max([len(x) for x in re.findall(r"i+", w)] or [0]), "vowel a or e": lambda w: ("a" in w, "e" in w), "ending": lambda w: units(w)[-2:]}
lab = [(p, t, w[0]) for p, t, w, _ in labels() if t not in ("L0", "Lx") and len(w) == 1 and ok(w[0]) and len(w[0]) > 2]
txt = collections.defaultdict(list)
for l in read("ZL"):
    for s in l["segs"]:
        for w in s[1:-1]:
            if ok(w) and len(w) > 2: txt[l["page"]].append(w)
def agree(G, f):
    """chance that two members of a group share the value, minus chance across groups (same section)"""
    s = n = 0; A = collections.Counter(); N = 0; within = 0
    for g in G:
        c = collections.Counter(map(f, g)); k = len(g); s += sum(v * (v - 1) for v in c.values()); n += k * (k - 1); A += c; N += k
    tot = sum(v * (v - 1) for v in A.values()); return s / n - (tot - s) / (N * (N - 1) - n)
print("CATEGORY. Extra agreement between members of one page over members of other pages in the section.\nA category language predicts labels (names of one kind of thing) agree MORE than the page's ordinary words.")
for sec, name in (("Z", "zodiac"), ("P", "pharma"), ("B", "bath"), ("A", "astro")):
    by = collections.defaultdict(list)
    for p, t, w in lab:
        if M[p].get("I") == sec: by[p].append(w)
    by = {p: g for p, g in by.items() if len(g) >= 5}
    if len(by) < 3: continue
    print(f" {name}: {len(by)} pages, {sum(map(len, by.values()))} labels")
    for f, fn in FE.items():
        o = agree(by.values(), fn); pool = [w for g in by.values() for w in g]; v = []
        for _ in range(500):
            rng.shuffle(pool); it = iter(pool); v.append(agree([[next(it) for _ in g] for g in by.values()], fn))
        m, s, zz = z(o, v); have = {p: g for p, g in by.items() if len(txt[p]) >= len(g)}; t = ""
        if len(have) >= 3:
            r = [agree([rng.sample(txt[p], len(g)) for p, g in have.items()], fn) for _ in range(200)]; mm, ss, _ = z(0, r); lo = agree(have.values(), fn)
            t = f"  ordinary words on the same {len(have)} pages {mm:+.3f} ± {ss:.3f}, labels there {lo:+.3f}"
        print(f"   {f:20s} labels {o:+.3f} (z {zz:+.1f}){t}")
print("\nNUMBERS 1. Thirty degrees per sign would mean the same labels come round again in each sign.")
Z = collections.defaultdict(list)
for p, t, w in lab:
    if M[p].get("I") == "Z": Z[p].append(w)
c = collections.Counter(w for g in Z.values() for w in set(g)); print(f"   {len(c)} different labels over {len(Z)} panels, {sum(map(len, Z.values()))} tokens; {sum(v >= 2 for v in c.values())} occur in 2+ panels, {sum(v >= len(Z)/2 for v in c.values())} in half of them. Top: {c.most_common(6)}")
def same_panel_rep(G): return sum(len(g) - len(set(g)) for g in G)
print(f"   repeats inside one panel: {same_panel_rep(Z.values())} (numbers 1-30 would give 0)")
print("NUMBERS 2. Counting means the leading part changes slowly along a ring. Agreement of neighbours, shuffled within ring run")
R = []; prev = None
for p, t, w, ch in labels():
    if t != "Lz": prev = None; continue
    if ch != "&" and ch != "=" or prev != p: R.append([])
    prev = p; R[-1].append(w[0] if w and ok(w[0]) else None)
R = [r for r in R if len(r) >= 5]
for f, fn in FE.items():
    g = lambda Q: sum(fn(a) == fn(b) for r in Q for a, b in zip(r, r[1:]) if a and b); o = g(R); v = []
    for _ in range(1000):
        Q = [r[:] for r in R]; [rng.shuffle(r) for r in Q]; v.append(g(Q))
    m, s, zz = z(o, v); print(f"   {f:20s} {o} vs {m:.1f} ± {s:.1f}  z {zz:+.1f}")
print("NUMBERS 3. Repeated strokes in running text (a tally should fall: one, then two, then three)")
W = [w for l in read("ZL") for s in l["segs"] for w in s if ok(w)]
for ch in "ie": c = collections.Counter(len(x) for w in W for x in re.findall(ch + "+", w)); print("  ", ch, {k: c[k] for k in sorted(c)})
print("NUMBERS 4. Kinds of word: how many different words in 28,000?  ", len(set(W[:28000])))
