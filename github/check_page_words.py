"""Do herbal pages have words of their own? (GitHub fact P39, recounted.)
A page's 'own word': seen 2+ times there and on no other herbal page. Compared with the same
words dealt out again over pages of the same language (A or B), and with real books cut to the same page sizes."""
import re, random, collections, os, sys
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,"..","lists"))
R=random.Random(1)
def voynich(p):
    pages=collections.OrderedDict(); meta={}; cur=None
    for l in open(p,encoding="latin-1"):
        m=re.match(r"<(f\w+)>\s*<!(.*?)>",l)
        if m: cur=m[1]; meta[cur]=dict(re.findall(r"\$(\w)=(\w)",m[2])); continue
        m=re.match(r"<(f\w+)\.\d+\w*,.P\w>\s+(.*)",l)
        if not m: continue
        t=re.sub(r"<->"," ",m[2]); t=re.sub(r"<.*?>","",t); t=re.sub(r"\[(.*?):.*?\]",r"\1",t); t=re.sub(r"@\d+;","*",t)
        t=re.sub(r"[{}']","",t); w=[x for x in re.split(r"[.,\s]+",t) if x and not re.search(r"[*?]",x)]
        pages.setdefault(m[1],[]).extend(w)
    return [(meta[k].get("L","?"),v) for k,v in pages.items() if meta.get(k,{}).get("I")=="H" and len(v)>=20]
def own(pp):
    c=[collections.Counter(p) for p in pp]; df=collections.Counter(w for x in c for w in x)
    return sum(1 for x in c for w,n in x.items() if n>1 and df[w]==1)/len(pp)
def dealt(lab,pp,n=200):
    v=[]
    for _ in range(n):
        q=[None]*len(pp)
        for L in set(lab):
            I=[i for i in range(len(pp)) if lab[i]==L]; b=[w for i in I for w in pp[i]]; R.shuffle(b); k=0
            for i in I: q[i]=b[k:k+len(pp[i])]; k+=len(pp[i])
        v.append(own(q))
    m=sum(v)/n; return m,(sum((x-m)**2 for x in v)/n)**.5
def show(name,lab,pp):
    m,s=dealt(lab,pp); print(f"{name:34s} pages {len(pp):3d}  own words per page {own(pp):.2f}   dealt again {m:.2f} (sd {s:.2f})",flush=True)
size=None
for n,p in (("Voynich herbal, ZL","../data/raw/zl/ZL3b-n.txt"),("Voynich herbal, IT","../replication/IT2a-n.txt")):
    d=voynich(os.path.join(H,p)); size=size or [len(v) for _,v in d]; show(n,[a for a,_ in d],[v for _,v in d])
import texts
print("texts.py offers:",[x for x in dir(texts) if callable(getattr(texts,x)) and not x.startswith("_")])
def cut(ws):
    out=[];k=0
    for s in size:
        if k+s>len(ws): break
        out.append(ws[k:k+s]); k+=s
    return out
def flat(x):
    if isinstance(x,str): yield x
    elif isinstance(x,dict):
        for y in x.values(): yield from flat(y)
    elif isinstance(x,(list,tuple)):
        for y in x: yield from flat(y)
for a in sys.argv[1:]:
    f=getattr(texts,a); w=list(flat(f() if callable(f) else f)); pp=cut(w)
    if pp: show(a,["x"]*len(pp),pp)
