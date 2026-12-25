import sys,os,re,glob,random
sys.dont_write_bytecode=True; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
import numpy as np, vparse as V
from collections import defaultdict,Counter
R=V.ROOT+"/"
class Lines:
    """full lines by page, each a list of sign widths; the count is words per line"""
    def __init__(s,pages): s.p=[[np.array(l) for l in q] for q in pages]; s.n=np.array([len(l) for q in s.p for l in q]); s.pre=[s.prep(q) for q in s.p]
    def __len__(s): return len(s.n)
    def prep(s,q):
        long=[l for l in q if len(l)>2]; mid=np.concatenate([l[1:-1] for l in long]) if long else np.zeros(0)
        return [len(l) for l in q if len(l)<=2],mid,np.cumsum([l[1:-1].sum() for l in long])
    def refill(s,g):
        o=[]
        for short,mid,cut in s.pre:
            o+=short
            if len(mid): c=np.cumsum(g.permutation(mid)); m=c-np.diff(c,prepend=0)/2; o+=list(2+np.diff(np.searchsorted(m,cut-1e-6),prepend=0))
        return np.array(o)
    def count(s,m,f,g):
        """planted counter: some lines made to hold a multiple of m words (page words shuffled)"""
        P=[]
        for q in s.p:
            w=np.concatenate(q); out=[]
            for l in q:
                n=len(l)
                if g.random()<f: n=max(m,int(round(n/m)*m))
                out.append(g.choice(w,n))
            P.append(out)
        return Lines(P)
def draw(x,kind,g): return x.refill(g) if isinstance(x,Lines) else nudge(x,kind,g)
def bookpages(L,n=30): L=[[len(w)+.8 for w in l] for l in L if l]; return Lines([L[i:i+n] for i in range(0,len(L),n)])
def coll(src="ZL",comma=True,drop=None):
    """{(count,group): [(value,sheet)]}"""
    o=defaultdict(list)
    for p in V.load(src,comma):
        s=p["sheet"]
        if s==drop: continue
        Q=V.paragraphs(p); g=["all"]+(["scribe"+p["H"]] if p["H"] in "123" else [])+(["starred"] if p["I"]=="S" else [])
        for t,w,*_ in p["loci"]:
            if t=="Cc": o["words/ring","all"].append((len(w),s))
        if not Q: continue
        def add(k,v):
            for x in g: o[k,x].append((v,s))
        add("pars/page",len(Q)); add("lines/page",sum(map(len,Q))); add("words/page",sum(len(w) for q in Q for w,_ in q))
        for q in Q:
            add("lines/par",len(q)); add("words/par",sum(len(w) for w,_ in q))
        ls=[[len(x)+.8 for x in w] for q in Q for w,c in q[1:-1] if not c]
        if ls: add("words/line",ls)
    return {k:(Lines([v for v,_ in x]) if k[0]=="words/line" else np.array([v for v,_ in x])) for k,x in o.items() if len(x)>=15}
def nudge(x,kind,g):
    y=x-1+g.random(len(x))
    if kind=="words/line": s=1.; m=y.mean(); y=m+(y-m+g.normal(0,s,len(x)))/np.sqrt(1+s*s/max(y.var(),1e-9)) if y.var()>.05 else y
    else: y=np.log(np.maximum(y,.03)); s=.18; m=y.mean(); y=np.exp(m+(y-m+g.normal(0,s,len(x)))/np.sqrt(1+s*s/max(y.var(),1e-9)))
    return np.maximum(1,np.ceil(y)).astype(int)
_K={}
def ker(M,kind):
    if (M,kind) not in _K:
        n=np.arange(1,M+1)[:,None]; t=np.arange(1,M+1)[None,:]; s=np.maximum(1.,.18*n) if kind!="words/line" else 1.
        k=np.exp(-.5*((t-n)/s)**2); k[np.arange(M),np.arange(M)]*=1; _K[M,kind]=k/k.sum(1,keepdims=True)
    return _K[M,kind]
MM=np.arange(2,31)
def raw(x,kind,M):
    O=np.bincount(np.minimum(x,M),minlength=M+1)[1:]; E=O@ker(M,kind); z=np.where(E>=3,(O-E)/np.sqrt(np.maximum(E,1e-9)),np.nan)
    c=np.cos(2*np.pi*np.arange(1,M+1)[None,:]/MM[:,None]); w=(c@(O-E))/np.sqrt(len(x))
    return np.concatenate([z,w])
def judge(D,B=2000,seed=1):
    g=np.random.default_rng(seed); Z=[];lab=[];N=[]
    for (k,gr),x in D.items():
        y=x.n if isinstance(x,Lines) else x; M=int(y.max()*1.5)+3; r=raw(y,k,M); n=np.array([raw(draw(x,k,g),k,M) for _ in range(B)])
        with np.errstate(all="ignore"):
            ok=np.isfinite(n).mean(0)>.5; mu=np.nanmean(n,0); sd=np.maximum(np.nanstd(n,0),1e-3)
        # a wave shorter than the spread allows only
        ok&=np.concatenate([np.ones(M,bool),MM<=max(3,y.mean()*1.2)])
        Z.append(np.nan_to_num((r-mu)/sd,nan=-9)[ok]); N.append(np.nan_to_num((n-mu)/sd,nan=-9)[:,ok])
        l=[f"{k} {gr}: total {i}" for i in range(1,M+1)]+[f"{k} {gr}: multiples of {m}" for m in MM]; lab+=[a for a,b in zip(l,ok) if b]
    Z=np.concatenate(Z); N=np.concatenate(N,1); mx=N.max(1); a=np.argsort(-Z)[:6]
    return ((mx>=Z.max()).sum()+1)/(B+1),[(lab[i],round(float(Z[i]),1),round(float(((mx>=Z[i]).sum()+1)/(B+1)),4)) for i in a],len(Z)
def show(n,D,B=2000,top=3):
    p,t,k=judge(D,B); print(f"{n:44s} tries {k:4d} p={p:.4f} | "+"; ".join(f"{a} z={z} p={q}" for a,z,q in t[:top]),flush=True); return p,t
def plant(x,m,f,g,total=None):
    x=x.copy(); i=g.random(len(x))<f; x[i]=total if total else np.maximum(m,np.rint(x[i]/m)*m).astype(int); return x
def lists():
    for f in sorted(glob.glob(R+"data/raw/lists/*.xml")):
        t=open(f,encoding="utf8").read(); t=t[t.find("<body"):]; 
        t=re.sub(r"<(\w+:)?expan>.*?</(\w+:)?expan>","",t,flags=re.S)
        recs=re.split(r"<div[ >]",t); D=defaultdict(list)
        for q in recs:
            L=[re.sub(r"<[^>]*>","",re.sub(r"<lb[^>]*break=.no.[^>]*/>","",a)).split() for a in re.split(r"<lb[^>]*/>",q)]; L=[a for a in L if a]
            if len(L)<2: continue
            D["lines/par"].append(len(L)); D["words/par"].append(sum(map(len,L))); D["words/line"]+=[len(a) for a in L[1:-1]]
        yield os.path.basename(f),{(k,"all"):np.array(v) for k,v in D.items() if len(v)>=30}
def stanzas(f):
    c=0;o=[]
    for l in open(f,encoding="utf8"):
        if l.strip(): c+=1
        elif c: o.append(c);c=0
    return np.array(o)
def recipes():
    sys.path.insert(0,R+"lists"); import texts as X, xml.etree.ElementTree as ET
    allp=[]
    for m in X.MSS:
        U=X.manuscript(m); D={}
        L=Lines([[[len(w)+.8 for w,_ in r[1]] for r in v] for v in U.values()])
        if len(L)>60: D["words/line","all"]=L
        b=ET.parse(X.D+m+".xml").getroot().find(".//"+X.N+"body"); c=[]
        for e in b.iter():
            if e.tag in(X.N+"p",X.N+"ab"):
                t=ET.tostring(e,encoding="unicode"); t=re.sub(r"<(\w+:)?(note|expan|fw)\b.*?</(\w+:)?\2>","",t,flags=re.S); t=re.sub(r"<(\w+:)?lb[^>]*break=.no.[^>]*>\s*","",t); n=len(re.sub(r"<[^>]*>","",re.sub(r"<(\w+:)?[lpc]b[^>]*>"," ",t)).split())
                if 4<n<1500: c.append(n)
        allp+=c
        if len(c)>=30: D["words/par","all"]=np.array(c)
        if D: yield "recipes "+m,D
    yield "recipes pooled",{("words/par","all"):np.array(allp)}
def paras():
    for f in sorted(glob.glob(R+"data/raw/medieval_books/*.txt")):
        c=[len(q.split()) for q in re.split(r"\n\s*\n",open(f,encoding="utf8",errors="replace").read())]; c=[x for x in c if 7<x<1500]
        if len(c)>=80: yield "paragraphs "+os.path.basename(f)[:30],{("words/par","all"):np.array(c)}
if __name__=="__main__":
    g=np.random.default_rng(4)
    if sys.argv[1]=="practice2":
        D={k:x for k,x in coll().items() if k[0]=="words/line"}
        for i in range(8): show(f"layout refilled by width {i}, no counter",{k:x.count(1,0,g) for k,x in D.items()},400,1)
        for m in(5,7,8,10,12):
            for f in(.1,.2,.4):
                X=dict(D)
                for k in D: X[k]=D[k].count(1,0,g)
                X["words/line","scribe3"]=D["words/line","scribe3"].count(m,f,g); show(f"planted scribe 3 words/line x{m} {f}",X,400,1)
        for f in sorted(glob.glob(R+"recut/texts3/*.txt")):
            if "seam" in f or "voyn" in f or "latin" in f: continue
            show("lines of "+os.path.basename(f),{("words/line","all"):bookpages([l.split() for l in open(f,encoding="utf8")])},1000,2)
        for n,X in list(recipes())+list(paras()): show(n,X,1000,2)
    if sys.argv[1]=="paras":
        for n,X in list(recipes())+list(paras()):
            X={k:v for k,v in X.items() if k[0]!="words/line"}
            if X: show(n+f" ({len(list(X.values())[0])})",X,1000,2)
    if sys.argv[1]=="voynich":
        L=[a for a in sys.argv[2:]]
        for src in("ZL","IT"):
            for c in(True,False):
                D={k:x for k,x in coll(src,c).items() if k[0] not in L}; show(f"Voynich {src}, uncertain spaces {'counted' if c else 'ignored'}",D,2000,6)
                if k_:= [k for k in coll(src,c) if k[0] in L]: show("   (blind part, no verdict) ",{k:x for k,x in coll(src,c).items() if k in k_},1000,3)
