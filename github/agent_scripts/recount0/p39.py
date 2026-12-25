"""words of a page's own: seen k+ times on the page and on no other page of the same set"""
import random, collections, bisect
from base import *
rng=random.Random(11)
def core(w):
    w=re.sub(r"^q","",units(w)); w=re.sub(r"e+","e",w); w=re.sub(r"i+","i",w); return w
def own(P,k,f=None,minlen=1):
    P=[[f(w) if f else w for w in p if len(w)>=minlen] for p in P]
    C=[collections.Counter(p) for p in P]; T=collections.Counter()
    for c in C: T.update(c)
    o=[(w,n) for c in C for w,n in c.items() if n>=k and T[w]==n]
    return len(o)/len(P),o
def shuf(P,G):
    """deal words again among pages of a group"""
    out=list(P)
    for g in set(G):
        ix=[i for i,x in enumerate(G) if x==g]; pool=[w for i in ix for w in P[i]]; rng.shuffle(pool); c=0
        for i in ix: out[i]=pool[c:c+len(P[i])];c+=len(P[i])
    return out
def rep(nm,P,G,fs=(("exact",None),)):
    for fn,f in fs:
        r=[]
        for k in (2,3,4):
            o,l=own(P,k,f); N=[own(shuf(P,G),k,f)[0] for _ in range(100)]; m=sum(N)/100; sd=(sum((x-m)**2 for x in N)/99)**.5
            r.append(f"{k}+ times {o:.2f} v dealt {m:.2f} (z {(o-m)/max(sd,1e-9):+.1f})")
        print(f"{nm:34s} {fn:8s} pages {len(P)} med words {sorted(map(len,P))[len(P)//2]} | "+" | ".join(r)+" | e.g. "+", ".join(f"{w}x{n}" for w,n in sorted(own(P,3,f)[1],key=lambda x:-x[1])[:6]),flush=True)
sizes=None
for n in VF:
    for nm,cond in (("herbal all",lambda l:l.get("I")=="H"),("herbal hand 1",lambda l:l.get("I")=="H" and l.get("H")=="1"),("herbal not hand 1",lambda l:l.get("I")=="H" and l.get("H")!="1")):
        D_=collections.OrderedDict();g={}
        for l in paras(n):
            if cond(l): D_.setdefault(l["page"],[]).extend(w for w in flat(l) if w); g[l["page"]]=(l.get("H"),l.get("Q"),l.get("B")) 
        P=list(D_.values()); rep(f"{n} {nm}",P,[g[p] for p in D_],(("exact",None),("core",core)))
        if nm=="herbal all" and n=="ZL": sizes=list(map(len,P))
# Pliny on herbs: chapters from the reference tag
f=D+"data__voynich-units__herbal__pliny_the_elder.naturalis_historia.part.5.books_21-25.tess"; ch=collections.OrderedDict()
for x in open(f,encoding="utf-8",errors="replace"):
    m=re.match(r"<([^>]*)>\s*(.*)",x)
    if m: ch.setdefault(re.sub(r"\s+","",m[1]),[]).extend(cl(w) for w in re.findall(r"[^\W\d_]+",m[2]))
ks=list(ch); print("Pliny refs",ks[:6],len(ks))
stem=lambda w:w[:5]
def fit(units_,sizes):
    """glue whole consecutive entries until the page size is reached, so that sizes match herbal pages"""
    out=[];cur=[];i=0
    for u in units_:
        cur=cur+u
        if len(cur)>=sizes[i%len(sizes)]: out.append(cur[:sizes[i%len(sizes)]]);cur=[];i+=1
    return out
P=fit(list(ch.values()),sizes)[:129]; rep("Pliny herbs, pages cut to size",P,[i//4 for i in range(len(P))],(("exact",None),("5 letters",stem)))
T=texts()
for k in ("Latin Caesar","Italian","German"):
    W=T[k];P=[];c=0
    for s in sizes:
        if c+s>len(W): break
        P.append(W[c:c+s]);c+=s
    rep(k+" (no entries)",P,[i//4 for i in range(len(P))])
sys.path.insert(0,R+"lists"); import texts as X
L=[]
for u in X.linnaeus().values(): L+=[w for _,r in u for w,_ in r]
P=[];c=0
for s in sizes: P.append(L[c:c+s]);c+=s
rep("Linnaeus plant list, cut to size",P,[i//4 for i in range(len(P))])
A=[]
for u in X.apicius().values(): A+=[w for _,r in u for w,_ in r]
P=[];c=0
for s in sizes:
    if c+s<=len(A): P.append(A[c:c+s]);c+=s
rep("Apicius recipes, cut to size",P,[i//4 for i in range(len(P))])
for m in ("b4","gr1"):
    W=[w for _,l in corema()[m] for w in l];P=[];c=0
    for s in sizes:
        if c+s<=len(W): P.append(W[c:c+s]);c+=s
    rep(f"recipes {m}, cut to size",P,[i//4 for i in range(len(P))])
G=gens()
for k in ("Naibbe cipher","self-citation 1","self-citation 2","self-citation 3"):
    W=[w for l in G[k] for w in l];P=[];c=0
    for s in sizes: P.append(W[c:c+s]);c+=s
    rep(k,P,[i//4 for i in range(len(P))])
# planted: put a made-up name into each herbal page 4 times
D_=collections.OrderedDict()
for l in paras("ZL"):
    if l.get("I")=="H": D_.setdefault(l["page"],[]).extend(w for w in flat(l) if w)
for r in (2,4):
    P=[p[:-r]+[f"name{i}"]*r for i,p in enumerate(D_.values())]; print("planted",r,"times:",[round(own(P,k)[0],2) for k in (2,3,4)])
