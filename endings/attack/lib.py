"""Own loader, own scorer. Nothing imported from endings/run.py."""
import os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[k]="1"
import re,random,unicodedata,numpy as np
from collections import Counter,defaultdict
TWO=(("cth","T"),("ckh","K"),("cph","P"),("cfh","F"),("ch","C"),("sh","S"))
def one(w):
    for a,b in TWO: w=w.replace(a,b)
    return w
META={}
for m in re.finditer(r"(?m)^<(f\w+)>\s*<!([^>]*)>",open("data/raw/zl/ZL3b-n.txt",encoding="utf8",errors="replace").read()): META[m[1]]=dict(re.findall(r"\$(\w)=(\w)",m[2]))
def voy(src="ZL",gaps=False):
    """[(page,[line,...])], paragraph text; gaps=True cuts a line where a drawing interrupts it"""
    d={}
    for l in open({"ZL":"data/raw/zl/ZL3b-n.txt","IT":"replication/IT2a-n.txt"}[src],encoding="utf8",errors="replace"):
        m=re.match(r"<(f\w+)\.(\w+),.(\w+)>\s*(.*)",l)
        if not m or m[3][0]!="P": continue
        t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",re.sub(r"<[^>]*>","",m[4].replace("<->","|" if gaps else "."))); t=re.sub(r"[{}']","",re.sub(r"@\d+;","?",t))
        for part in t.split("|"):
            w=[one(x) for x in re.split(r"[.,\s]+",part) if x]
            if w: d.setdefault(m[1],[]).append(w)
    return list(d.items())
V=voy(); NW=sum(len(l) for _,L in V for l in L)
def words(p):
    t=unicodedata.normalize("NFD",open(p,encoding="utf8",errors="ignore").read().lower()); return re.findall(r"[a-z]+","".join(c for c in t if not unicodedata.combining(c)))
def pour(W,shape=None):
    i=0;o=[]
    for n,L in shape or V:
        q=[]
        for l in L:
            if W[i:i+len(l)]: q.append(W[i:i+len(l)])
            i+=len(l)
        if q: o.append((n,q))
    return o
B="data/raw/medieval_books/"
BOOK={"Latin herbal":B+"latin_herbarium_egerton747.txt","Latin medicine":B+"latin_platearius_practica.txt","Latin verse":B+"latin_macer_floridus.txt","Italian":B+"italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento.txt","Castilian":B+"castilian_macer_herbolario_ms.txt","German":"data/raw/rt2026/lm_german.txt"}
def fake(p,only=True):
    d=[]
    for l in open(p,encoding="utf8",errors="ignore"):
        if l.startswith("@page"): d.append((str(len(d)),[]))
        elif l[:2] in("P ","L ") and d and l[2:].split(): d[-1][1].append([one(w) for w in l[2:].split()])
    return cut([x for x in d if x[1]])
def cut(d):
    c=0;o=[]
    for x in d:
        o.append(x); c+=sum(map(len,x[1]))
        if c>=NW: break
    return o
def load(n):
    if n in BOOK: return pour(words(BOOK[n]))
    if n=="Voynich": return V
    if n in "ABH1H2H3" and n: return [x for x in V if META[x[0]].get("L" if n in "AB" else "H")==n[-1]]
    if n=="IT2a": return voy("IT")
    if n=="skribe": return fake("battle/round2/texts/skribe_as_published.B1.txt")
    if n=="skribeA": return fake("battle/round2/texts/skribe_as_published.A1.txt")
    if n=="Timm": return pour([one(w) for w in re.findall("[a-z]+",open("data/raw/rivals/timm/generated_text.txt",encoding="utf8").read())])
    if n=="Naibbe": return pour([one(w) for l in open("data/raw/rt2026/data__controls__naibbe__greshko_nathist_output_ciphertext.txt",encoding="utf8",errors="ignore") if l[0] not in "#@" for w in re.findall("[a-z]+",re.sub(r"^[PL] ","",l))])
last=lambda k:(lambda w:w[-k:])
# what stays fixed when the second word trades places: x = dict(a,b,pg,i,n,ln)
CT={"none":lambda x:(x["pg"],),
"place":lambda x:(x["pg"],x["i"]+1==x["n"]-1),
"start1":lambda x:(x["pg"],x["b"][:1],x["i"]+1==x["n"]-1),
"start2":lambda x:(x["pg"],x["b"][:2],x["i"]+1==x["n"]-1),
"start3":lambda x:(x["pg"],x["b"][:3],x["i"]+1==x["n"]-1),
"start1+first word's start":lambda x:(x["pg"],x["b"][:1],x["a"][:1],x["i"]+1==x["n"]-1),
"start1+exact place":lambda x:(x["pg"],x["b"][:1],min(x["i"],4),min(x["n"]-x["i"],4)),
"start1+near lines":lambda x:(x["pg"],x["b"][:1],x["i"]+1==x["n"]-1,x["ln"]//5),
"start1+length":lambda x:(x["pg"],x["b"][:1],x["i"]+1==x["n"]-1,min(len(x["b"]),7)),
"start2+first word's start":lambda x:(x["pg"],x["b"][:2],x["a"][:1],x["i"]+1==x["n"]-1),
"start2+length":lambda x:(x["pg"],x["b"][:2],x["i"]+1==x["n"]-1,min(len(x["b"]),7))}
def pairs(T,lag=1,keep=None):
    return [x for n,L in T for ln,l in enumerate(L) for i in range(len(l)-lag) for x in [dict(a=l[i],b=l[i+lag],pg=n,i=i,n=len(l),ln=ln)] if keep is None or keep(x)]
def code(P,end,top=25):
    ea=[end(x["a"]) for x in P]; eb=[end(x["b"]) for x in P]; t=[e for e,_ in Counter(ea+eb).most_common(top)]; ix={e:i for i,e in enumerate(t)}; return t,np.array([ix.get(e,top) for e in ea]),np.array([ix.get(e,top) for e in eb])
def ids(k):
    d={}; return np.array([d.setdefault(x,len(d)) for x in k])
def shuffle(b,g,rng):
    o=np.lexsort((rng.random(len(g)),g)); z=np.empty_like(b); z[np.argsort(g,kind="stable")]=b[o]; return z
def core(t,a,b,g,pg,R=40,splits=10,seed=1):
    """thousandths of a bit per pair above chance, learned on half the pages and paid out on the other half"""
    rng=np.random.default_rng(seed); K=max(len(t),max(a.max(),b.max()))+1; N=pg.max()+1; f=lambda b:np.bincount(pg*K*K+a*K+b,minlength=N*K*K).reshape(N,K,K).astype(np.float32)
    O=f(b); S=np.array([f(shuffle(b,g,rng)) for _ in range(R)]); eye=np.eye(K,dtype=bool); eye[K-1,K-1]=False; M=(eye,~eye); npg=O.sum((1,2)); real=np.zeros((2,N)); null=np.zeros((2,R)); per=np.zeros((2,2*splits)); q=0
    for _ in range(splits):
        o=rng.permutation(N)
        for tr,te in ((o[:N//2],o[N//2:]),(o[N//2:],o[:N//2])):
            r=np.log2((O[tr].sum(0)+2)/(S[:,tr].sum((0,1))/R+2)); n=npg[te].sum()
            for m in (0,1):
                w=r*M[m]; x=np.tensordot(O[te],w,2); s=np.tensordot(S[:,te],w,2); e=s.mean(0); real[m,te]+=(x-e)/splits; per[m,q]=(x-e).sum()/n; null[m]+=(s.sum(1)-e.sum())/n/(2*splits)
            q+=1
    out={}
    for m,k in ((0,"same"),(1,"diff")):
        rat=1000*real[m].sum()/npg.sum(); d=1000*real[m]/npg.sum(); out[k]=1000*per[m].mean(); out[k+"_se"]=np.sqrt(((d-rat*npg/npg.sum())**2).sum()); out[k+"_z"]=per[m].mean()/null[m].std()
    out["n"]=len(a); o=O.sum(0); x=S.sum((0,1))/R; z=(o-x)/np.sqrt(S.sum(1).var(0)+1); out["O"],out["X"],out["Z"],out["t"]=o,x,z,t
    # share of second words that could have had another ending; ending uncertainty left inside its own trading group
    G=defaultdict(Counter)
    for i,j in zip(g,b): G[i][j]+=1
    out["free"]=sum(1-sum((c/n)**2 for c in C.values())*1 if n>1 else 0 for C in G.values() for n in [sum(C.values())] for _ in [0] for __ in range(n))/len(b); return out
def score(T,end=last(2),ctrl="start1",lag=1,keep=None,top=25,**k):
    P=pairs(T,lag,keep); t,a,b=code(P,end,top); return core(t,a,b,ids(map(CT[ctrl],P)),ids(x["pg"] for x in P),**k)
def shuf(T,s=0):
    r=random.Random(s);o=[]
    for n,L in T:
        w=[x for l in L for x in l]; r.shuffle(w); i=iter(w); o.append((n,[[next(i) for _ in l] for l in L]))
    return o
def show(s): return f"{s['same']:6.1f} | {s['diff']:6.1f} +- {s['diff_se']:4.1f} (z {s['diff_z']:4.1f})"
def cells(s,k=8,same=False):
    t=s["t"]; c=sorted(((s["Z"][i,j],i,j) for i in range(len(t)) for j in range(len(t)) if same or i!=j),reverse=True)[:k]; return ", ".join(f"-{t[i]} -{t[j]} {int(s['O'][i,j])} v {s['X'][i,j]:.0f}" for _,i,j in c)
