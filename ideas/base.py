"""Reader for text and labels. Stdlib only."""
import re, os, sys, collections, random, math
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "drawings"))
from common import clean, ok, read, FILES
from undo import u_y, u_d, u_tall, u_q, u_da, chain, units
core = chain(u_y, u_d, u_tall, u_q, u_da)
def meta(name="ZL"):
    M = {}
    for r in open(os.path.join(ROOT, FILES["ZL"]), encoding="utf-8", errors="replace"):
        h = re.match(r"^<(f\d+[rv]\d?)>\s*(.*)$", r)
        if h: M[h.group(1)] = dict(re.findall(r"\$([A-Z])=(\w)", h.group(2)))
    return M
def labels():
    """(page, type, [words], order) ; first words of an item only when the item is readable"""
    out = []
    for r in open(os.path.join(ROOT, FILES["ZL"]), encoding="utf-8", errors="replace").read().splitlines():
        m = re.match(r"^<(f\d+[rv]\d?)\.(\d+)[a-z]?,(.)(L[a-z0-9])>\s+(.*)$", r)
        if not m: continue
        w = [x for x in re.split(r"[.,]|<->|<~>", clean(m.group(5)).replace("<%>", "").replace("<$>", "")) if x]
        out.append((m.group(1), m.group(4), w, m.group(3)))
    return out
def z(o, v): m = sum(v) / len(v); s = (sum((x - m) ** 2 for x in v) / len(v)) ** .5 or 1; return m, s, (o - m) / s
def tv(A, B):
    a, b = sum(A.values()), sum(B.values()); return sum(abs(A[k] / a - B[k] / b) for k in set(A) | set(B)) / 2
