"""How much could 'oror sheey' beside German/Latin words tell us?  How many words does the crib touch,
and where does the pair's vocabulary live?"""
import re, collections
from common import read, ok, FILES, ROOT
L = read("ZL"); W = [w for l in L for s in l["segs"] for w in s if ok(w)]; N = len(W); V = collections.Counter(W)
for w in ("oror", "sheey"): print(w, V[w], "times in running text;", len({l["page"] for l in L for s in l["segs"] if w in s}), "pages")
known = set("oror" + "sheey")
cov = lambda K: sum(c for w, c in V.items() if set(w) <= K) / N
print("words written only with the letters o r s h e y:", f"{cov(set('orshey')):.1%} of tokens")
print("if o, r, sh, ee, y were all known, share of letters known:", f"{sum(c * sum(ch in 'orey' for ch in w) for w, c in V.items()) / sum(len(w) * c for w, c in V.items()):.1%}")
# pattern: XYXY words. How many everyday Latin/German words share the pattern of 'oror' and of the pair?
def pat(w):
    d = {}; return "".join(chr(65 + d.setdefault(c, len(d))) for c in w)
print("pattern of oror:", pat("oror"))
import glob, os
for f in glob.glob(os.path.join(ROOT, "data/raw/**/*"), recursive=True):
    if re.search(r"(pliny|caesar|latin|german|macer|vulg|isidor|ortolf|megen)", os.path.basename(f), re.I) and os.path.isfile(f) and f.endswith(".txt"):
        t = re.findall(r"[a-zäöüß]+", open(f, encoding="utf-8", errors="replace").read().lower()); c = collections.Counter(w for w in t if pat(w) == "ABAB")
        print(f"  {os.path.relpath(f, ROOT)}: {len(t)} words; pattern ABAB: {c.most_common(6)}")
