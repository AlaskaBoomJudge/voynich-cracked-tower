import re,os,unicodedata,collections
G=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(G,"..")
def tess(p):
    """list of (section, [words])"""
    out=[]
    for l in open(p,encoding="utf-8",errors="replace"):
        m=re.match(r"<(.*?)>\s*(.*)",l)
        if m: out.append((m[1],norm(m[2])))
    return out
def norm(s): return [w.replace("j","i").replace("v","u") for w in re.findall(r"[a-z]+","".join(c for c in unicodedata.normalize("NFD",s.lower().replace("æ","ae").replace("œ","oe")) if not unicodedata.combining(c)))]
def isid(p):
    t=open(p,encoding="utf-8",errors="replace").read(); return [(f"{os.path.basename(p)} {i}",norm(re.sub(r"\b[IVXLC]+\.","",x))) for i,x in enumerate(re.split(r"\[\d+\]",t)) if len(x)>10]
def target(n=38000):
    return cut(tess(os.path.join(R,"data/raw/rt2026/data__voynich-units__herbal__pliny_the_elder.naturalis_historia.part.5.books_21-25.tess")),n)
def cut(S,n):
    o=[];k=0
    for s,w in S:
        if k>=n: break
        o.append((s,w[:n-k])); k+=len(o[-1][1])
    return o
def guide(kind):
    if kind=="same author": return tess(G+"/texts/pliny26-30.tess")[:]
    if kind=="other authors": return [x for i in range(2,7) for x in tess(G+f"/texts/celsus{i}.tess")]+isid(G+"/texts/isidore17.txt")+isid(G+"/texts/isidore4.txt")
