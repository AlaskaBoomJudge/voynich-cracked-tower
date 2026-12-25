"""Real entry books -> [list of entries, each a list of words]; headings removed."""
import re,xml.etree.ElementTree as ET,unicodedata,random
from lib import R
N="{http://www.tei-c.org/ns/1.0}"; D=R+"data/raw/"; M=D+"medieval_books/"
W=lambda s:re.findall(r"[^\W_]+",s.lower())
def corema(m):
    body=ET.parse(D+f"lists/{m}.xml").getroot().find(".//"+N+"body"); E=[]
    def text(e):
        t=e.tag.replace(N,"") if isinstance(e.tag,str) else ""
        if t in("note","fw","del","desc","am") or e.get("style")=="heading" or(e.get("type")or"").startswith("head"): return ""
        if t=="g": r=(e.get("ref")or"").lstrip("#"); return "s" if r=="slong" else r[0] if r in("inodot","jnodot") else ("".join(e.itertext()) if len("".join(e.itertext()))<3 and "".join(e.itertext()).isalpha() else "")
        s=("" if e.get("break")=="no" else " ") if t in("lb","cb","pb") else ""
        s+=e.text or ""
        for c in e: s+=text(c)+(c.tail or "")
        return s
    def walk(e):
        for c in e:
            t=c.tag.replace(N,"") if isinstance(c.tag,str) else ""
            if t=="seg" and c.get("style")!="heading" and c.get("type") is None:
                w=W(text(c)); E.append(w)
            elif t in("ab","hi","p","div"): walk(c)
    walk(body); return E
def apicius():
    t=open(D+"lists/pg16439.txt",encoding="utf-8-sig").read(); t=t[t.index("LIB"):]
    P=[p for p in re.split(r"\n\s*\n",t) if not re.search(r"\b(EV|Hum|Sch|om|Gsg|EV2|Vollm|codd?)\b|\|",p)]
    t="\n".join(re.sub(r"\s{4,}\d+\s*$","",x) for p in P for x in p.split("\n"))
    E=re.split(r"\(\d+\w?\)",t)[1:]; return [W(re.sub(r"\+[^+]*\+"," ",re.sub(r"\+\d+\+"," ",e))) for e in E]
def rd(f): return open(M+f+".txt",encoding="utf8").read()
def guerrini(): return [W(e.split("\n",1)[-1]) for e in re.split(r"\n\s*\d+ *\(",rd("italianmed_frammento_libro_cucina_sec14_guerrini"))[1:]]
def paras(f,cut=None):
    return [W(p) for p in re.split(r"\n\s*\n",rd(f)) if len(W(p))>=15]
def frati():
    E=[];c=[]
    for p in re.split(r"\n\s*\n",rd("italianmed_libro_di_cucina_sec14_frati_casanatense")):
        if len(W(p))<12: 
            if c: E.append(c);c=[]
        else: c=c+W(p)
    return E+[c]
def linnaeus():
    t=open(D+"lists/pg20771.txt",encoding="utf-8-sig").read(); P=re.split(r"\n\s*\n",t); return [W(p) for p in P if re.match(r"\s*\d+\. ",p)]
def macer_es():
    return [W(x) for x in re.split(r"capitulo \S+ ",rd("castilian_macer_herbolario_ms"))[1:]]
BOOKS={**{"corema_"+m:(lambda m=m:corema(m)) for m in "b1 b4 br1 gr1 h3 h4 ka1 m5 m10 m11 sb3 w1 w4 wo4".split()},"apicius":apicius,"guerrini":guerrini,"frati":frati,"colori":lambda:paras("italianmed_libro_dei_colori_sec15"),"galante":lambda:paras("italianmed_ricettario_galante_sec16"),"egerton_herbs":lambda:paras("latin_herbarium_egerton747"),"trotula":lambda:paras("latin_trotula"),"macer_es":macer_es,"linnaeus":linnaeus}
if __name__=="__main__":
    for k,f in BOOKS.items():
        E=f(); L=sorted(map(len,E)); print(k,len(E),"median",L[len(L)//2],"within 14-115:",sum(14<=x<=115 for x in L),"|"," ".join(E[len(E)//2][:14]),"||"," ".join(E[len(E)//2+1][:8]))
