import re, os, sys, unicodedata, collections
R="PROJECT/"
D=R+"data/raw/rt2026/"
VF={"ZL":R+"data/raw/zl/ZL3b-n.txt","IT":R+"replication/IT2a-n.txt"}
def ivtff(name, join=False):
    """list of lines: dict page,H,L,I,Q,B,kind,first,last,segs (list of lists of words or None if unreadable)"""
    out=[];att={}
    for raw in open(VF[name],encoding="utf-8",errors="replace"):
        m=re.match(r"<(f\w+)>\s*<!(.*)>",raw)
        if m: att=dict(re.findall(r"\$(\w)=(\w)",m[2])); continue
        m=re.match(r"<(f\w+)\.([^,>]+),(.)(\w)(\w)[^>]*>\s+(.*)",raw)
        if not m: continue
        t=m[6]; first="<%>" in t; last="<$>" in t
        t=re.sub(r"<!.*?>","",t).replace("<->","|").replace("<~>","|")
        t=re.sub(r"<[^>]*>","",t); t=re.sub(r"\[([^\]:]*):[^\]]*\]",r"\1",t)
        t=re.sub(r"@(\d+);",lambda x:chr(0xE000+int(x[1])),t); t=re.sub(r"[{}']","",t)
        if join: t=t.replace(",","")
        segs=[[w if "?" not in w else None for w in re.split(r"[.,\s]+",s) if w] for s in t.split("|")]
        segs=[s for s in segs if s]
        if segs: out.append(dict(page=m[1],kind=m[4]+m[5],K=m[4],first=first,last=last,segs=segs,**att))
    return out
def paras(name,join=False,**kw):
    return [l for l in ivtff(name,join) if l["K"]=="P" and all(l.get(k)==v for k,v in kw.items())]
def flat(l): return [w for s in l["segs"] for w in s]
UN=[("cth","T"),("ckh","K"),("cph","P"),("cfh","F"),("ch","C"),("sh","S")]
def units(w):
    for a,b in UN: w=w.replace(a,b)
    return w
def cl(w): return "".join(c for c in unicodedata.normalize("NFC",w.lower()) if c.isalpha())
def words(f,tess=False):
    t=open(f,encoding="utf-8",errors="replace").read()
    if tess: t="\n".join(re.sub(r"^<[^>]*>","",x) for x in t.splitlines())
    return [c for c in map(cl,re.findall(r"[^\W\d_]+",t)) if c]
def natlines(f):
    L=[[c for c in map(cl,re.findall(r"[^\W\d_]+",x)) if c] for x in open(f,encoding="utf-8",errors="replace")]
    return [l for l in L if l]
def texts():
    T={}
    C=[]
    for i in (1,2,3): C+=words(D+f"data__voynich-units__latin__caesar.de_bello_gallico.part.{i}.tess",True)
    T["Latin Caesar"]=C
    T["Latin Pliny herbs"]=words(D+"data__voynich-units__herbal__pliny_the_elder.naturalis_historia.part.5.books_21-25.tess",True)
    T["Italian"]=words(D+"data__voynich-units__italian__26166.txt")[1500:]
    T["German"]=words(D+"lm_german.txt")[1500:]
    T["Hebrew"]=words(D+"lm_hebrew.txt")[1500:]
    return T
def gens():
    G={}
    G["Naibbe cipher"]=natlines(D+"data__controls__naibbe__naibbe_caesar_ciphertext_lines.txt")
    for i in (1,2,3): G[f"self-citation {i}"]=natlines(D+f"data__controls__selfcitation__selfcite_seed{i}.txt")
    return G
def corema(written=True):
    """{ms:[(page,line words)]} medieval German recipe manuscripts with real line breaks"""
    sys.path.insert(0,R+"lists"); import texts as X
    U={}
    for m in X.MSS:
        for (q,p),L in X.manuscript(m,written).items():
            U.setdefault(m,[]).extend((p,[w for w,_ in r]) for _,r in L)
    return U
if __name__=="__main__":
    for n in VF:
        L=paras(n); print(n,len(L),"lines",sum(len(flat(l)) for l in L),"words",collections.Counter((l.get("H"),l.get("L")) for l in L), "interrupted",sum(len(l["segs"])>1 for l in L), collections.Counter(l["kind"] for l in L))
    for k,v in texts().items(): print(k,len(v),v[5000:5010])
    for k,v in gens().items(): print(k,len(v),sum(map(len,v)),v[50][:8])
    c=corema()
    for k,v in c.items(): print(k,len(v),sum(len(l) for _,l in v),v[20])
