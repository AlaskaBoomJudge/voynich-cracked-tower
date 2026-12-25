"""Reads learn/layout files and writes texts. Reads nothing else: no transcription, no judged words.
A rare sign ({cto}, @152;) travels as ONE stand-in letter, so the programs see one sign."""
import re
from pathlib import Path
B=Path(__file__).resolve().parents[3]; RIV=B.parent/"data/raw/rivals"; OUT=B/"round2/texts"
RARE=re.compile(r"\{[^}]*\}|@\d+;")
class Code:
    def __init__(s): s.e={}; s.d={}
    def enc(s,w):
        def f(m):
            g=m[0]
            if g not in s.e: c=chr(0xE000+len(s.e)); s.e[g]=c; s.d[c]=g
            return s.e[g]
        return RARE.sub(f,w)
    def dec(s,w): return "".join(s.d.get(c,c) for c in w)
def read(path,code=None):
    """-> list of (tag, words): tag is P, L, or the literal @text/@sheet/@page line"""
    o=[]
    for r in Path(path).read_text(encoding="utf8").splitlines():
        if not r.strip() or r[0]=="#": continue
        if r[0]=="@": o.append((r,None)); continue
        ws=r[2:].replace("."," ").split(); o.append((r[0],[code.enc(w) for w in ws] if code else ws))
    return o
def paragraphs(rows):
    """paragraphs of lines of words; a new one starts at P and at a new page"""
    o=[]; new=True
    for k,ws in rows:
        if ws is None: new=True; continue
        if k=="P" or new: o.append([])
        o[-1].append(ws); new=False
    return o
def fill(rows,paras,code,n):
    it=iter([l for p in paras for l in p]); o=[]
    for k,ws in rows:
        if ws is None: o.append(f"@text {n}" if k.startswith("@text") else k); continue
        l=next(it); assert len(l)==len(ws) and all(l); o.append(k+" "+" ".join(code.dec(w) for w in l))
    assert next(it,None) is None; return "\n".join(o)+"\n"
