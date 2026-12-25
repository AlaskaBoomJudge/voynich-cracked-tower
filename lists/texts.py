import os, sys, re, unicodedata, collections; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import xml.etree.ElementTree as ET
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "data/raw/lists/"); N = "{http://www.tei-c.org/ns/1.0}"
MSS = "b1 b3 b4 br1 gr1 h3 h4 ka1 m5 m10 m11 mi1 sb3 w1 w4 wo4".split(); PUA = {}
def sign(ref):
    """one private character per shorthand mark"""
    return PUA.setdefault(ref, chr(0xE000 + len(PUA)))
def manuscript(m, written=True):
    pages, line = {}, [""]; cur = ["0"]
    def brk(no):
        k = cur[0]
        if no: pages.setdefault(k, []).append(line[0] + "\x01"); line[0] = ""
        else: pages.setdefault(k, []).append(line[0]); line[0] = ""
    def walk(e, am=False):
        t = e.tag.replace(N, "") if isinstance(e.tag, str) else ""
        if t in ("note", "fw", "del", "desc", "teiHeader", "figure"): pass
        elif t == "ex" and written: pass
        elif t == "am" and not written: pass
        elif t == "g":
            r = (e.get("ref") or "").lstrip("#")
            if am and written: line[0] += sign(r)
            elif r == "slong": line[0] += "ſ" if written else "s"
            elif r in ("inodot", "jnodot"): line[0] += r[0]
            else: line[0] += "".join(e.itertext()) if len("".join(e.itertext())) < 3 else ""
        else:
            if t in ("lb", "cb", "pb"): brk(e.get("break") == "no")
            if t == "pb": cur[0] = e.get("n") or str(len(pages))
            if e.text: line[0] += e.text.replace("\n", " ") if e.text.strip() or t not in ("choice", "abbr") else ""
            for c in e:
                walk(c, am or t == "am")
                if c.tail: line[0] += re.sub(r"\s+", " ", c.tail) if c.tail.strip() or "\n" not in c.tail else " "
            return
    body = ET.parse(D + m + ".xml").getroot().find(".//" + N + "body"); walk(body); brk(False); U = {}
    keep = lambda w: "".join(c for c in unicodedata.normalize("NFC", w.lower()) if c.isalpha() or c.isdigit() or 0xE000 <= ord(c) < 0xF000 or c == "ſ")
    for k, L in pages.items():
        R = [(False, [(w, False) for w in map(keep, x.replace("\x01", "").split()) if w]) for x in L]; R = [r for r in R if r[1]]
        if sum(len(r) for _, r in R) >= 80: U[m, k] = R
    return U
def gut(f):
    t = open(D + f, encoding="utf-8-sig").read(); a = re.search(r"\*\*\* ?START[^\n]*\n", t); b = re.search(r"\*\*\* ?END", t); return t[a.end():b.start()]
def printed(L, numbers, per=30):
    K = []
    for x in L:
        w = re.findall(r"[^\W\d_]+|\d+|[☉♂♀♃♄☿]" if numbers else r"[^\W\d_]+", x.lower())
        if w: K.append((False, [(c, False) for c in w]))
    return {i: K[i:i + per] for i in range(0, len(K) - per, per) if sum(len(r) for _, r in K[i:i + per]) >= 80}
def linnaeus(numbers=False):
    U = {}
    for f in ("pg20771.txt", "pg27049.txt"):
        L = [x for x in gut(f).splitlines()]; i = next(i for i, x in enumerate(L) if "MONANDRIA" in x or "PENTANDRIA" in x or "TRIANDRIA" in x); U.update({(f, k): v for k, v in printed(L[i:], numbers).items()})
    return U
def apicius():
    P = re.split(r"\n\s*\n", gut("pg16439.txt")); L = []
    for p in P:
        if re.search(r"\b(EV|VE|Hum|Sch|om|Gsg|EV2|Vollm|codd?)\b|\|", p) or len(p.split()) < 12: continue
        L += [re.sub(r"\s\d+\s*$", "", x).replace("+", "") for x in p.splitlines()]
    return printed(L, False)
if __name__ == "__main__":
    for w in (True, False):
        U = {}
        for m in MSS: U.update(manuscript(m, w))
        print("written" if w else "expanded", len(U), "pages", sum(len(r) for L in U.values() for _, r in L), "words"); k = ("w1", list(p for q, p in U if q == "w1")[3])
        for _, r in U[k][:4]: print("   ", " ".join(x for x, _ in r))
    for t, U in (("Linnaeus", linnaeus()), ("Linnaeus with numbers", linnaeus(True)), ("Apicius", apicius())):
        print(t, len(U), "units", sum(len(r) for L in U.values() for _, r in L), "words"); [print("   ", " ".join(x for x, _ in r)) for _, r in list(U.values())[len(U) // 2][:5]]
