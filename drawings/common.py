"""Shared reader for the drawing tests. Stdlib only. Own parser, no code shared with the other studies."""
import re, os, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = {"ZL": "data/raw/zl/ZL3b-n.txt", "IT": "replication/IT2a-n.txt", "RF": "replication/RF1b-er.txt"}
LOC = re.compile(r"^<(f\d+[rv]\d?)\.(\d+)[a-z]?,([^>]*?)(P[01b-z]?)>\s+(.*)$")
def clean(t):
    t = re.sub(r"<!.*?>", "", t); prev = None
    while prev != t:
        prev = t; t = re.sub(r"\[([^\]:]*):[^\]]*\]", r"\1", t)
    return re.sub(r"@\d+;", "*", t).replace("{", "").replace("}", "").replace("'", "")
def ok(w): return re.fullmatch(r"[a-z]+", w) is not None
def read(name="ZL", join=False):
    """Lines as dicts: page, segs (list of word lists split at drawings), first (opens a paragraph), last."""
    out = []; prev_end = True; prev_page = None; hdr = {}
    info = {}
    for r in open(os.path.join(ROOT, FILES[name]), encoding="utf-8", errors="replace").read().splitlines():
        h = re.match(r"^<(f\d+[rv]\d?)>\s*(.*)$", r)
        if h: info[h.group(1)] = dict(re.findall(r"\$([A-Z])=(\w)", h.group(2))); continue
        m = LOC.match(r)
        if not m: continue
        t = clean(m.group(5)); end = "<$>" in t; start = "<%>" in t
        t = t.replace("<%>", "").replace("<$>", "")
        if join: t = t.replace(",", "")
        segs = [[w for w in re.split(r"[.,]", s) if w] for s in re.split(r"<->|<~>", t)]
        segs = [s for s in segs if s]
        if not segs: continue
        out.append(dict(page=m.group(1), n=int(m.group(2)), segs=segs, first=start or prev_end or m.group(1) != prev_page,
                        last=end, hand=info.get(m.group(1), {}).get("H", "?"), lang=info.get(m.group(1), {}).get("L", "?")))
        prev_end = end; prev_page = m.group(1)
    return out
