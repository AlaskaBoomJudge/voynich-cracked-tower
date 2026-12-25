import re, collections, xml.etree.ElementTree as ET, unicodedata, os, random
import numpy as np
R="PROJECT/"
ZL=R+"data/raw/zl/ZL3b-n.txt"; IT=R+"replication/IT2a-n.txt"; RT=R+"data/raw/rt2026/"; LI=R+"data/raw/lists/"
def signs(w):
    for a,b in (("cth","T"),("ckh","K"),("cph","P"),("cfh","F"),("ch","C"),("sh","S")): w=w.replace(a,b)
    return w
class L:  # one written line
    __slots__="page lang hand sec words gap first last para no typ".split()
def voy(path,comma=True):
    """words: list of str or None(unreadable); gap: set of i where a drawing sits between word i and i+1"""
    out=[]; meta={}; para=0
    for raw in open(path,encoding="utf-8",errors="replace"):
        m=re.match(r"<(f\w+)>\s*<!(.*)>",raw)
        if m: meta={k:v for k,v in re.findall(r"\$(\w)=(\S)",m[2])}; continue
        m=re.match(r"<(f\w+)\.(\d+)\w*,.(P[01])[^>]*>\s+(.*)",raw)
        if not m: continue
        t=m[4]; first="<%>" in t; last="<$>" in t
        t=re.sub(r"<!.*?>","",t).replace("<->",".|.").replace("<~>",".|.")
        t=re.sub(r"<[^>]*>","",t); t=re.sub(r"\[([^\]:]*):[^\]]*\]",r"\1",t)
        t=re.sub(r"@(\d+);",lambda x:chr(0xE000+int(x[1])),t); t=re.sub(r"[{}']","",t)
        if not comma: t=t.replace(",","")
        ws,g=[],set()
        for x in re.split(r"[.,\s]+",t):
            if not x: continue
            if x=="|":
                if ws: g.add(len(ws)-1)
            else: ws.append(None if "?" in x else signs(x))
        if not ws: continue
        if first or (out and out[-1].page!=m[1]) : para+=1
        l=L(); l.page=m[1]; l.no=int(m[2]); l.typ=m[3]; l.lang=meta.get("L","?"); l.hand=meta.get("H","?"); l.sec=meta.get("I","?")
        l.words=ws; l.gap=g; l.first=first; l.last=last; l.para=para; out.append(l)
        if last: para+=1
    return out
def mk(page,words,first,para,no):
    l=L(); l.page=page; l.no=no; l.typ="P0"; l.lang=l.hand=l.sec="-"; l.words=words; l.gap=set(); l.first=first; l.last=False; l.para=para; return l
N="{http://www.tei-c.org/ns/1.0}"
BOOKS="b1 b3 b4 br1 gr1 h3 h4 ka1 m5 m10 m11 mi1 sb3 w1 w4 wo4".split()
def corema(name,written=False):
    body=ET.parse(LI+name+".xml").getroot().find(".//"+N+"body"); s=[]
    def walk(e,inw,am):
        t=e.tag.replace(N,"") if isinstance(e.tag,str) else ""
        if t in("note","fw","del","desc","figure","teiHeader",""): return
        if t=="ex" and written: return
        if t=="am" and not written: return
        if t=="g":
            r=(e.get("ref") or "").lstrip("#")
            if am: s.append(chr(0xE000+sum(map(ord,r))%3000))
            elif r=="slong": s.append("s")
            elif r in("inodot","jnodot"): s.append(r[0])
            else:
                x="".join(e.itertext()); s.append(x if len(x)<3 else "")
            return
        if t=="pb": s.append("\x03"+(e.get("n") or "")+"\x04")
        if t in("lb","cb"): s.append("\x01" if (inw or e.get("break")=="no") else "\n")
        if t=="seg": s.append("\x02")
        inw2=inw or t in("w",)
        f=lambda x: re.sub(r"\s+","" if inw2 else " ",x)
        if e.text: s.append(f(e.text))
        for c in e:
            walk(c,inw2,am or t=="am")
            if c.tail: s.append(f(c.tail))
    walk(body,False,False); x="".join(s); x=re.sub(r"\s*\x01\s*","\x01",x)
    out=[]; page="0"; para=0; first=True; no=0; cur=[]
    def flush():
        nonlocal cur,first,no
        if cur: no+=1; out.append(mk(page,cur,first,para,no)); cur=[]; first=False
    for tok in re.findall(r"\x03[^\x04]*\x04|\x02|\n|[^\s\x02\x03]+",x):
        if tok[0]=="\x03": flush(); page=tok[1:-1]
        elif tok=="\x02":
            flush(); para+=1; first=True      # a recipe starting mid-line opens a new record
        elif tok=="\n": flush()
        else:
            p=tok.split("\x01")
            w="".join(c for c in unicodedata.normalize("NFC","".join(p).lower()) if c.isalnum() or 0xE000<=ord(c)<0xF000)
            if w: cur.append(w)
            if len(p)>1: flush()
    flush(); return out
def words_of(f):
    if f=="linnaeus": t="".join(gut(LI+x) for x in("pg20771.txt","pg27049.txt"))
    elif f=="notoria":
        t=re.sub(r"<[^>]*>"," ",open(R+"data/raw/ars_notoria/notoria.htm",encoding="utf-8",errors="replace").read())
    else:
        t=open(f,encoding="utf-8",errors="replace").read()
        if f.endswith(".tess"): t="\n".join(re.sub(r"^<[^>]*>","",x) for x in t.splitlines())
        elif "START OF" in t: t=gut(f)
    return [w for w in re.findall(r"[^\W\d_]+",t.lower())]
def gut(f):
    t=open(f,encoding="utf-8-sig",errors="replace").read(); a=re.search(r"\*\*\* ?START[^\n]*\n",t); b=re.search(r"\*\*\* ?END",t); return t[a.end() if a else 0:b.start() if b else len(t)]
P="data__voynich-units__"
TEXTS={"Pliny":RT+P+"herbal__pliny_the_elder.naturalis_historia.part.5.books_21-25.tess","Italian":RT+P+"italian__26166.txt","Caesar":RT+P+"latin__caesar.de_bello_gallico.part.1.tess","Simplic.":RT+"lm_german.txt","Apicius":LI+"pg16439.txt","Linnaeus":"linnaeus","Notoria":"notoria"}
GEN={"selfcite1":RT+"data__controls__selfcitation__selfcite_seed1.txt","selfcite2":RT+"data__controls__selfcitation__selfcite_seed2.txt","selfcite3":RT+"data__controls__selfcitation__selfcite_seed3.txt","naibbe":RT+"data__controls__naibbe__naibbe_caesar_ciphertext_lines.txt"}
def wrap(w,widths,perpage=30,sg=lambda x:x):
    """flow words into lines of given character widths"""
    out=[];cur=[];n=0;k=0
    for x in w:
        if cur and n+len(x)+1>widths[k%len(widths)]:
            out.append(mk(str(k//perpage),cur,k%8==0,k//8,k));k+=1;cur=[];n=0
        cur.append(sg(x));n+=len(x)+1
    return out
def own(f,perpage=30):
    X=[x.split() for x in open(f,encoding="utf-8")]; return [mk(str(k//perpage),[signs(w) for w in x],k%8==0,k//8,k) for k,x in enumerate(X) if x]
def widths(V): return [sum(len(w or "xxx")+1 for w in l.words) for l in V if len(l.words)>4]
