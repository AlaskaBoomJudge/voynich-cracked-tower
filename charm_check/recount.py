import re, sys, collections
raw = open(sys.argv[1], encoding="utf-8", errors="replace").read().splitlines()
LOC = re.compile(r"^<(f\d+[rv]\d?)\.(\d+),([^>]*?)(P[01])>\s+(.*)$")
def clean(t):
    t = re.sub(r"<!.*?>", "", t)
    prev = None
    while prev != t:
        prev = t
        t = re.sub(r"\[([^\]:]*):[^\]]*\]", r"\1", t)
    t = re.sub(r"@\d+;", "*", t).replace("{", "").replace("}", "").replace("'", "")
    return t
lines = []   # (page, [segments of words], ends_paragraph)
for r in raw:
    m = LOC.match(r)
    if not m: continue
    t = clean(m.group(5))
    end = "<$>" in t
    t = t.replace("<%>", "").replace("<$>", "")
    segs = [[w for w in re.split(r"[.,]", s) if w] for s in t.split("<->")]
    segs = [s for s in segs if s]
    if segs: lines.append((m.group(1), segs, end))
pages = {p for p, segs, _ in lines if len(segs) > 1}
print("paragraph lines", len(lines), "pages with a drawing break", len(pages), "lines with a break", sum(len(s) > 1 for p, s, _ in lines))
ok = lambda w: re.fullmatch(r"[a-z]+", w) is not None
cnt = collections.Counter()
solo = collections.Counter()
for p, segs, end in lines:
    for si, seg in enumerate(segs):
        for wi, w in enumerate(seg):
            last_in_seg = wi == len(seg) - 1
            if not last_in_seg: kind = "ordinary"
            elif si < len(segs) - 1: kind = "drawing"
            else: kind = "paragraph end" if end else "wrap"
            # standalone s/l/r before an ordinary space, next word starts with q (whole book)
            if kind == "ordinary" and w in ("s", "l", "r") and ok(seg[wi + 1]):
                solo["n"] += 1; solo["q"] += seg[wi + 1].startswith("q")
            if p not in pages or not ok(w): continue
            m = re.search(r"([rls])(y?)$", w)
            if m: cnt[(kind, "y" if m.group(2) else "-")] += 1
for kind in ("ordinary", "drawing", "wrap", "paragraph end"):
    y, n = cnt[(kind, "y")], cnt[(kind, "y")] + cnt[(kind, "-")]
    print(f"  {kind:14s} final y after r/l/s: {y}/{n} = {y / n:.1%}")
print("standalone s, l or r before an ordinary space:", solo["n"], " next word starts with q:", solo["q"])
# how often does any word start with q after an ordinary space, for scale
tot = q = 0
for p, segs, end in lines:
    for seg in segs:
        for a, b in zip(seg, seg[1:]):
            if ok(a) and ok(b): tot += 1; q += b.startswith("q")
print(f"any word after an ordinary space starts with q: {q}/{tot} = {q / tot:.1%}")
