import sys,os,re,glob,random
sys.dont_write_bytecode=True; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
import numpy as np, vparse as V
from collections import defaultdict,Counter
R=V.ROOT+"/"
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
            for w,c in q[1:-1]:
                if not c: add("words/line",len(w))
    return {k:np.array([v for v,_ in x]) for k,x in o.items() if len(x)>=15}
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
        M=int(x.max()*1.5)+3; r=raw(x,k,M); n=np.array([raw(nudge(x,k,g),k,M) for _ in range(B)])
        with np.errstate(all="ignore"):
            ok=np.isfinite(n).mean(0)>.5; mu=np.nanmean(n,0); sd=np.maximum(np.nanstd(n,0),1e-3)
        # a wave shorter than the spread allows only
        ok&=np.concatenate([np.ones(M,bool),MM<=max(3,x.mean()*1.2)])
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
if __name__=="__main__":
    g=np.random.default_rng(3)
    if sys.argv[1]=="practice":
        D=coll(); print({k:len(v) for k,v in D.items()})
        for i in range(10): show(f"nudged layout {i}, nothing planted",{k:nudge(x,k[0],g) for k,x in D.items()},400,1)
        for kind in("words/line","words/par","lines/par","words/page"):
            for m in(7,10,12) if kind!="lines/par" else (3,4,7):
                for f in(.2,.4):
                    X={k:nudge(x,k[0],g) for k,x in D.items()}
                    for gr in("scribe3","scribe1"): X[kind,gr]=plant(X[kind,gr],m,f,g)
                    show(f"planted {kind} x{m} {f}",X,400,1)
        X={k:nudge(x,k[0],g) for k,x in D.items()}; X["words/par","scribe3"]=plant(X["words/par","scribe3"],0,.1,g,28); show("planted words/par 28, 0.1",X,400,1)
        for f in sorted(glob.glob(R+"recut/texts3/*.txt")):
            if "seam" in f or "voyn" in f or "latin" in f: continue
            show("lines of "+os.path.basename(f),{("words/line","all"):np.array([len(l.split()) for l in open(f,encoding="utf8") if l.strip()])},1000,2)
        for n,X in lists():
            if X: show("recipes "+n,X,1000,2)
        for f in("latin_verse/hymns.txt","latin_verse/archpoet_songs.txt","old_turkish/turkish_yunus_emre_ilahiler.txt"):
            x=stanzas(R+"data/raw/"+f); print(Counter(x.tolist()).most_common(5)); show("stanzas "+f,{("lines/par","all"):x},1000,2)
    if sys.argv[1]=="voynich":
        for src in("ZL","IT"):
            for c in(True,False):
                D=coll(src,c); p,t=show(f"Voynich {src}, uncertain spaces {'counted' if c else 'ignored'}",D,2000,6)
