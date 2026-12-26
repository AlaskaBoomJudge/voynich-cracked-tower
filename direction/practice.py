import core,random,sys,json,re
from core import *
R=ROOT
T1=R/"battle/texts";T2=R/"battle/round2/texts"
fs=lambda d,n:[(d/f"{n}.{r}.txt",r[0]) for r in ("A1","A2","B1","B2")]
def selfcite(seed):
    L=[[enc(w) for w in l.split()] for l in open(R/f"data/raw/rt2026/data__controls__selfcitation__selfcite_seed{seed}.txt",encoding="utf8") if l.strip()]
    pg=[L[i:i+25] for i in range(0,len(L),25)]
    return [("T",f"s{i//4}",f"p{i}",[(l,l[0][0] in "pf") for l in x]) for i,x in enumerate(pg)]
def shuffled(seed):
    r=random.Random(seed);o=[]
    for st,sh,p,L in voynich():
        w=[x for l,_ in L for x in l];r.shuffle(w);it=iter(w);o.append((st,sh,p,[([next(it) for _ in l],t) for l,t in L]))
    return o
def books():
    for f in sorted((R/"data/raw/medieval_books").glob("*.txt")):
        w=re.findall(r"[^\W\d_]+",f.read_text(encoding="utf8",errors="replace").lower())
        if len(w)>=30000: yield f.stem,layout(w)
NB=None
def planted(dose,taste,seed):
    """a changed copy of a word up to 3 lines back is written over the shuffled word"""
    global NB
    r=random.Random(seed);bk=shuffled(seed+500);C=Counter(w for *_,L in bk for l,_ in L for w in l if "?" not in w)
    if NB is None:
        V=sorted(C);S=neighbors(V);k=Counter()
        for a in S:
            for b in S[a]: k[change(V[a],V[b])]+=1
        NB=(V,{V[a]:[V[b] for b in S[a]] for a in S},[(x.split()[0],x.split()[1],n) for x,n in k.items()])
    V,S,K=NB;kw=[n for *_,n in K]
    def careless(w):
        for _ in range(200):
            c,pl,_=r.choices(K,kw)[0];pos={"front":[0],"end":[len(w)-1],"inside":range(1,len(w)-1)}[pl]
            if c[0]=="+": i={"front":0,"end":len(w)}.get(pl);i=r.randrange(1,max(2,len(w))) if i is None else i;return w[:i]+c[1]+w[i:]
            s=c[1] if c[0]=="-" else c[0];p=[i for i in pos if w[i]==s]
            if p and len(w)>1:i=r.choice(p);return w[:i]+("" if c[0]=="-" else c[2])+w[i+1:]
        return w
    for *_,L in bk:
        for i,(l,t) in enumerate(L):
            for c in range(len(l)):
                if r.random()<dose:
                    src=[w for x,_ in L[max(0,i-3):i] for w in x]+l[:c];src=[w for w in src if "?" not in w and len(w)>2]
                    if not src: continue
                    w=r.choice(src)
                    if not taste:l[c]=careless(w)
                    elif S.get(w): q=S[w];l[c]=r.choices(q,[C[x] for x in q])[0]
    return bk
def markelov(seed):
    from ring import settings,vs,T,halves,ROUNDS,OLD_LSW
    o=[]
    for r in ("A1","A2","B1","B2"):
        if r not in SET: SET[r]=settings(r)
        par,lsw,_=SET[r];g,q=ROUNDS[r];learn,judged=halves(g,q);vs.Scribe.LINE_START_WEIGHTS=lsw or OLD_LSW
        for b in vs.Scribe(T.words_of(learn[:1]),par,random.Random(seed)).write(judged):
            for p in b["pages"]: o.append((r[0],r[0]+"".join(b["key"]),p["name"],[([enc("".join(w)) for w in l],bool(ps)) for ps,l in p["lines"] if l]))
    return o
SET={}
def jobs(which):
    if which=="copy":
        for s in (1,2,3): yield "timm",selfcite(s)
        for i in range(20): yield "skribe",battle(fs(T2,"skribe_as_published"),i)
        for n in ("markelov","markelov_repairs_our_change","markelov_all_sheets_as_memory_our_change"): yield n+" (disk)",battle(fs(T1,n))
        sys.path[:0]=[str(R/"battle"),str(R/"copying"),str(R/"src")]
        for i in range(20): yield "markelov fresh",markelov(9000+i)
    else:
        for n in ("letter_chain","big_wheel","shuffled_words"): yield n,battle(fs(T1,n))
        for i in range(20): yield "voynich shuffled",shuffled(i)
        for n,b in books(): yield "book "+n,b
        for d in (.05,.1,.2):
            for t in (0,1):
                for i in range(6): yield f"planted {d} "+("tasteful" if t else "careless"),planted(d,t,i)
        for i in range(10): yield "e3",battle(fs(T2,"e3_published"),i)
        for i in range(10): yield "jackdaw",battle(fs(T2,"jackdaw"),i)
if __name__=="__main__":
    w=sys.argv[1];D=[]
    for n,b in jobs(w):
        o=Test(b).run();D.append((n,o));print(n,sum(len(l) for *_,L in b for l,_ in L),line(o),flush=True)
        json.dump(D,open(R/f"direction/practice_{w}.json","w"))
