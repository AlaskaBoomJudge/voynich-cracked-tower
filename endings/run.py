import json,re,sys,random,numpy as np
from collections import Counter,defaultdict
sys.path.insert(0,"vowels"); import find as F
j=json.load(open("tinyai/zl.json",encoding="utf8")); vo=[(n,[l for l,_,_ in L if l]) for n,L in j["PG"]]; st={n:j["meta"][n].get("L") for n,_ in vo}
nw=sum(len(l) for _,L in vo for l in L)
def pour(W):
    it=iter(W); o=[]
    for n,L in vo:
        q=[]
        for l in L:
            x=[w for _,w in zip(range(len(l)),it)]
            if x: q.append(x)
        if q: o.append((n,q))
    return o
def words(p):
    import unicodedata; t=unicodedata.normalize("NFD",open(p,encoding="utf8",errors="ignore").read().lower()); return [list(w) for w in re.findall(r"[a-z]+","".join(c for c in t if not unicodedata.combining(c)))]
def shuf(T,s=0):
    r=random.Random(s); o=[]
    for n,L in T:
        w=[x for l in L for x in l]; r.shuffle(w); i=iter(w); o.append((n,[[next(i) for _ in l] for l in L]))
    return o
def battle(p):
    o=[];cur=None
    for l in open(p,encoding="utf8"):
        if l.startswith("@page"): cur=[];o.append((f"{len(o)}",cur))
        elif l[:2] in("P ","L ") and cur is not None: cur.append([F.tr(w) for w in l[2:].split() if F.tr(w)])
    o=[(n,[l for l in L if l]) for n,L in o]; c=0; q=[]
    for x in o:
        q.append(x); c+=sum(map(len,x[1]))
        if c>=nw: break
    return q
def prep(T,k,lag=1,strict=False):
    end=lambda w:"".join(w[-k:]); C=Counter(end(w) for _,L in T for l in L for w in l); top=[e for e,_ in C.most_common(25)]; ix={e:i for i,e in enumerate(top)}
    P=[]
    for n,L in T:
        for l in L:
            for a in range(len(l)-lag): b=a+lag; P.append((n,ix.get(end(l[a]),25),ix.get(end(l[b]),25),"".join(l[b][:2 if strict else 1]),b==len(l)-1))
    pg=np.array([p[0] for p in P]); e1=np.array([p[1] for p in P]); e2=np.array([p[2] for p in P]); key={}; g=np.array([key.setdefault((p[0],p[3],p[4]),len(key)) for p in P]); return top,pg,e1,e2,g
def tab(a,b): return np.bincount(a*26+b,minlength=676).reshape(26,26).astype(float)
def score(T,k=2,lag=1,strict=False,R=60,split=None,seed=0):
    top,pg,e1,e2,g=prep(T,k,lag,strict); rng=np.random.default_rng(seed); pages=sorted(set(pg)); pi=np.searchsorted(pages,pg); NP=len(pages)
    def bypage(b): return np.bincount(pi*676+e1*26+b,minlength=NP*676).reshape(NP,26,26).astype(np.float32)
    O=bypage(e2); S=[]
    base=np.argsort(g,kind="stable")
    for _ in range(R): o=np.lexsort((rng.random(len(g)),g)); b=np.empty_like(e2); b[base]=e2[o]; S.append(bypage(b))
    S=np.array(S); same=np.eye(26,dtype=bool); same[25,25]=False; res=[]
    sp=split(pages) if split else [rng.permutation(NP) for _ in range(20)]
    for q in sp:
        A,B=(q[:NP//2],q[NP//2:]) if not split else q
        for tr,te in ((A,B),(B,A)) if not split else ((A,B),):
            o=O[tr].sum(0); x=S[:,tr].sum((0,1))/R; r=np.log2((o+2)/(x+2)); n=O[te].sum(); s=S[:,te].sum(1); v=[]
            for m in (same,~same): m=m*r; v+=[(O[te].sum(0)*m).sum()/n,(s*m).sum((1,2))/n]
            res.append((v[0]-v[1].mean(),v[2]-v[3].mean(),(v[0]-v[1].mean())/v[1].std(),(v[2]-v[3].mean())/v[3].std()))
    a=np.mean(res,0); o=O.sum(0); x=S.sum((0,1))/R; z=(o-x)/np.sqrt(S.sum(1).var(0)+1); top=(top+["."]*26)[:26]; c=sorted(((z[i,k_],top[i],top[k_],int(o[i,k_]),x[i,k_]) for i in range(25) for k_ in range(25) if i!=k_),reverse=True)[:8]
    return 1000*a[0],1000*a[1],a[2],a[3],c
M="data/raw/medieval_books/"
T=[("Latin herbal",pour(words(M+"latin_herbarium_egerton747.txt"))),("Latin medicine",pour(words(M+"latin_platearius_practica.txt"))),("Latin verse",pour(words(M+"latin_macer_floridus.txt"))),("Italian",pour(words(M+"italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento.txt"))),("Castilian",pour(words(M+"castilian_macer_herbolario_ms.txt"))),("German",pour(words("data/raw/rt2026/lm_german.txt"))),("Voynich",vo),("Voynich A",[x for x in vo if st[x[0]]=="A"]),("Voynich B",[x for x in vo if st[x[0]]=="B"]),
("skribe (B1)",battle("battle/round2/texts/skribe_as_published.B1.txt")),("skribe (A1)",battle("battle/round2/texts/skribe_as_published.A1.txt")),("Timm copier",pour([F.tr(w) for w in re.findall(r"[a-z]+",open("data/raw/rivals/timm/generated_text.txt",encoding="utf8").read())])),("Naibbe Latin",pour(F.vf("data/raw/rt2026/data__controls__naibbe__greshko_nathist_output_ciphertext.txt")))]
if __name__=="__main__":
    print("thousandths of a bit per pair: same ending | different endings (z over chance)")
    for n,t in T:
        l=f"{n:16s} words {sum(len(l) for _,L in t for l in L):6d}"
        for lab,kw in(("1 sign",dict(k=1)),("2 signs",{}),("2 strict",dict(strict=True)),("3 signs",dict(k=3)),("2 apart",dict(lag=2)),("3 apart",dict(lag=3))):
            s=score(t,**kw); l+=f" | {lab} {s[0]:5.1f} {s[1]:5.1f} ({s[3]:4.1f})"
            if lab=="2 signs": best=s[4]
        s=score(shuf(t)); l+=f" | shuffled {s[0]:4.1f} {s[1]:4.1f} ({s[3]:4.1f})"; print(l,flush=True); print("      "+", ".join(f"-{a} -{b} {o} v {x:.0f}" for _,a,b,o,x in best),flush=True)
    for a,b in(("A","B"),("B","A")):
        f=lambda P:[(np.array([i for i,p in enumerate(P) if st[p]==a]),np.array([i for i,p in enumerate(P) if st[p]==b]))]; s=score(vo,split=f); print("learned on",a,"tested on",b,"same %.1f different %.1f (z %.1f)"%(s[0],s[1],s[3]))
        h=lambda P:f(P); s=score(T[0][1],split=h); print("   Latin, same page split: same %.1f different %.1f (z %.1f)"%(s[0],s[1],s[3]))
