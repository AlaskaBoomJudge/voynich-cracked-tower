"""Find runs of magic words by the rule in PROTOCOL.md.  python -B magic/extract.py"""
import os, sys, re, collections, unicodedata
from html.parser import HTMLParser
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "data/raw/")
class H(HTMLParser):
    """text of the innermost blockquotes with no class (the Latin); page numbers and notes skipped"""
    def __init__(s): super().__init__(convert_charrefs=True); s.st, s.out, s.skip, s.prose = [], [], [], []
    def handle_starttag(s, t, a):
        a = dict(a); c = (a.get("class") or "")
        if t == "blockquote": s.st.append([c, []])
        if t in ("em", "sup", "script", "style") and (t != "em" or c == "pg"): s.skip.append(t)
        elif t == "td" and c.lower() == "note": s.skip.append(t)
        if t in ("br", "p") and s.st: s.st[-1][1].append(" ")
    def handle_endtag(s, t):
        if s.skip and s.skip[-1] == t: s.skip.pop()
        if t == "blockquote" and s.st: s.out.append(s.st.pop())
    def handle_data(s, d):
        if not s.skip and s.st: s.st[-1][1].append(d)
def norm(w):
    w = unicodedata.normalize("NFKC", w.lower()).replace("æ", "ae").replace("œ", "oe").replace("ſ", "s").replace("v", "u").replace("j", "i")
    return "".join(c for c in unicodedata.normalize("NFD", w) if c.isalpha())
def blocks():
    raw = open(D + "ars_notoria/notoria.htm", "rb").read()
    try: t = raw.decode("utf-8")
    except UnicodeDecodeError: t = raw.decode("cp1252", "replace")
    p = H(); p.feed(t); out = []
    for c, x in p.out:
        if c: continue
        s = re.sub(r"\[[^\]]{0,12}\]", " ", re.sub(r"\s+", " ", "".join(x))); w = [n for n in map(norm, re.findall(r"[^\W\d_]+(?:[\u0300-\u036f][^\W\d_]*)*", s)) if n]
        if w: out.append(w)
    return out
def lexicon():
    L = set()
    for f in os.listdir(D + "rt2026"):
        if f.endswith(".tess"): L.update(map(norm, re.findall(r"[^\W\d_]+", re.sub(r"(?m)^<[^>]*>", "", open(D + "rt2026/" + f, encoding="utf-8", errors="replace").read()))))
    return L
ENG = set("the and of thy thee thou which who unto hast that all my be with me they his".split())
END = re.compile(r".{2,}(ibus|orum|arum|tionem|tiones|tionis|tione|tio|ntem|ntes|ntia|ntiae|ntur|atur|itur|etur|atus|itus|atum|atis|antur|amus|emus|imus|osus|issime|issima|issimus|abilis|ibilis|itatem|itatis|itas|andum|endum|andam|orem|orum|oris|ator|itor|uisti|asti|isti|eam|iam|iae|ior|iter|que|are|ere|ire|as|is|os|us|um|em|ae)$")
SHORT = set("et in ad me te tu mi mihi tibi per ut de ex ab nos uos tuam tuum tuae tuo tua tui meum meam mea meae qui quae quem quod sancti sancta sancte deus domine pater amen annas hae haec".split())
def runs(maxknown=2, win=8, least=12):
    B = [b for b in blocks() if sum(w in ENG for w in b) < .08 * len(b)]; K = lexicon(); prose = collections.Counter()
    for b in B:                                   # ordinary-prayer parts: windows with mostly known words
        for i in range(0, len(b), 20):
            c = b[i:i + 20]
            if sum(w in K for w in c) >= .5 * len(c): prose.update(c)
    K |= {w for w, n in prose.items() if n >= 3}; R = []
    for bi, b in enumerate(B):
        k = [w in K or w in SHORT for w in b]; pr = [x or bool(END.match(w)) for x, w in zip(k, b)]; good = [False] * len(b)
        for i in range(len(b) - win + 1):
            if sum(k[i:i + win]) <= maxknown: good[i:i + win] = [True] * win
        bad = [False] * len(b)
        for i in range(len(b) - win + 1):
            if sum(k[i:i + win]) > maxknown: bad[i:i + win] = [True] * win
        i = 0
        while i < len(b):                         # longest stretches in which every window passes
            j = i
            while j < len(b) and (j - i + 1 < win or sum(k[j - win + 1:j + 1]) <= maxknown): j += 1
            if j - i >= least and sum(pr[i:j]) <= .4 * (j - i) and sum(k[i:j]) <= maxknown * (j - i) / win + 1: R.append((bi, [w for w in b[i:j] if len(w) > 1])); i = j
            else: i += 1
    return B, K, [(b, r) for b, r in R if len(r) >= least]
if __name__ == "__main__":
    B, K, R = runs(); n = sum(len(r) for _, r in R)
    print(f"Latin blocks {len(B)}, words {sum(map(len, B))}; magic runs {len(R)}, words {n}, still known {sum(w in K for _, r in R for w in r)/max(1, n):.1%}, mean length {sum(len(w) for _, r in R for w in r)/max(1, n):.1f}")
    for b, r in R: print(f"\n[{b}] {len(r)}: " + " ".join(r))
