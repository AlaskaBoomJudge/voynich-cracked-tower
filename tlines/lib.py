"""Lines -> choice counts -> link of neighboring lines, with shuffles. Page = dict(id,sheet,L,H,I,W=[words],top=[bool],par=[paragraph number])"""
import json,re,unicodedata,glob,os,numpy as np
from collections import Counter,defaultdict
def join(w):
    for a,b in(("cth","T"),("ckh","K"),("cph","P"),("cfh","F"),("ch","C"),("sh","S")): w=w.replace(a,b)
    return w
def mk(i,L,m={}):
    k=-1; par=[]; top=[]
    for w,a,e in L: k+=bool(a) or k<0; par.append(k); top.append(bool(a))
    return dict(id=i,sheet=str(m.get("Q"))+str(m.get("B")),L=m.get("L"),H=m.get("H"),I=m.get("I"),W=[l[0] for l in L],top=np.array(top),par=np.array(par))
def zl():
    d=json.load(open("tinyai/zl.json")); return [mk(n,L,d["meta"].get(n,{})) for n,L in d["PG"]]
def it():
    import sys; sys.path.insert(0,"choice"); from base import load,META
    return [mk(n,[(l["w"],l["top"],l["end"]) for l in L],META[n]) for n,L in load("IT")]
# choices: (regex x, regex y)
CH={"t/k":("t","k"),"T/K (benched)":("T","K"),"p/f":("[pP]","[fF]"),"benched/plain tall":("[TKPF]","[tkpf]"),"o/a":("o","a"),"ch/sh":("C","S"),"r/l":("r","l"),"iin/in":("iin","(?<!i)in"),"ee/e":("ee+","(?<!e)e(?!e)"),"qo/o start":("^qo","^o"),"y/other end":("y$","[^y]$"),"d/l":("d","l"),"s/r":("s","r")}
SG="oeyadiClkrnqtSspmTK"
def cnt(W,x,y):
    X=re.compile(x);Y=re.compile(y); mem={}
    def f(w):
        if w not in mem: mem[w]=(len(X.findall(w)),len(Y.findall(w)))
        return mem[w]
    return np.array([[sum(f(w)[0] for w in l),sum(f(w)[1] for w in l)] for l in W],float).reshape(-1,2)
def table(P,choices=None,signs=None,words=lambda l:l):
    """per page: residual r and size n, lines x items"""
    out=[]
    for p in P:
        W=[words(l) for l in p["W"]]; cs=[cnt(W,*c) for c in (choices or {}).values()]
        if signs is not None:
            A=np.array([[sum(w.count(s) for w in l) for s in signs] for l in W],float).reshape(len(W),-1); T=np.array([sum(map(len,l)) for l in W],float)
            cs+=[np.stack([A[:,j],T-A[:,j]],1) for j in range(len(signs))]
        out.append(center(np.stack([c[:,0] for c in cs],1),np.stack([c.sum(1) for c in cs],1),p["top"]))
    return out
def center(x,n,top):
    r=np.zeros_like(x); v=np.zeros_like(x)
    for g in(top,~top):
        if g.any(): q=x[g].sum(0)/np.maximum(n[g].sum(0),1e-9); r[g]=x[g]-q*n[g]; v[g]=np.sqrt(q*(1-q))*n[g]
    return r,v
def pairs(p,d=1,kind="in"):
    k=len(p["W"]); i=np.arange(k-d); j=i+d; b=~p["top"]
    if kind=="in": m=b[i]&b[j]&(p["par"][i]==p["par"][j])
    elif kind=="cross": m=p["par"][i]!=p["par"][j]           # any pair over a border, tops included
    elif kind=="crossbody": m=b[i]&b[j]&(p["par"][i]!=p["par"][j])
    elif kind=="topnext": m=p["top"][i]&b[j]&(p["par"][i]==p["par"][j])
    return i[m],j[m]
def groups(p,how):
    k=len(p["W"]); g=np.where(p["top"],-1,0)
    if how=="par": g=np.where(p["top"],-1,p["par"])
    if how=="block":   # up to 4 neighboring lines inside a paragraph
        g=np.where(p["top"],-1,0); c=0; n=0; prev=None
        for i in range(k):
            if p["top"][i]: continue
            if prev!=p["par"][i] or n==4: c+=1; n=0; prev=p["par"][i]
            g[i]=c; n+=1
    return g
def perms(p,how,R,rng):
    g=groups(p,how); k=len(g); o=np.empty((R,k),int); 
    base=np.argsort(g,kind="stable"); s=np.argsort(rng.random((R,k))+g[None]*2.,axis=1); o[:,base]=s; return o
def stat(P,T,d=1,kind="in",how="page",R=2000,seed=1,dist=None):
    """link, shuffled links (R x items), pair numbers"""
    rng=np.random.default_rng(seed); K=T[0][0].shape[1]; a=np.zeros(K);b=np.zeros(K);A=np.zeros((R,K));B=np.zeros((R,K)); n=0; pp=[]
    for p,(r,v) in zip(P,T):
        i,j=pairs(p,d,kind) if dist is None else tuple(np.concatenate(z) for z in zip(*[pairs(p,q,kind) for q in dist if q<len(p["W"])]or[(np.zeros(0,int),)*2]))
        if not len(i): pp.append((a*0,a*0,a*0,a*0)); continue
        o=perms(p,how,R,rng); n+=len(i); x=(r[i]*r[j]).sum(0); y=(v[i]*v[j]).sum(0); X=np.zeros((R,K));Y=np.zeros((R,K))
        for s in range(0,R,250):
            q=o[s:s+250]; X[s:s+250]=np.einsum("abk,abk->ak",r[q[:,i]],r[q[:,j]]); Y[s:s+250]=np.einsum("abk,abk->ak",v[q[:,i]],v[q[:,j]])
        a+=x;b+=y;A+=X;B+=Y; pp.append((x,y,X.mean(0),Y.mean(0)))
    with np.errstate(all="ignore"): return a/b,A/B,n,pp
def summ(o,N):
    m=N.mean(0); s=N.std(0); return o-m,(o-m)/s,((N>=o).sum(0)+1)/(len(N)+1)
def fmt(e,z,p): return f"{e:+.4f} z {z:+.1f} p {p:.4f}"
def pour(words,P):
    """words in order into the pages and line sizes of P"""
    o=[];c=0
    for p in P:
        W=[]
        for l in p["W"]:
            W.append(words[c:c+len(l)]); c+=len(l)
        if c>len(words): break
        o.append(dict(p,W=W))
    return o
def tok(t):
    t=re.sub(r"(\w)[-¬]\s*\n\s*(\w)",r"\1\2",t); t=unicodedata.normalize("NFD",t.lower()); t="".join(c for c in t if not unicodedata.combining(c)); return [w for w in re.findall(r"[^\W\d_]+",t)]
def fake(f):
    out=[];cur=None; k=0
    for l in open(f,encoding="utf8"):
        l=l.rstrip("\n")
        if l.startswith("@text"): out.append([]); 
        elif l.startswith("@sheet"): sh=l.split()[-1]
        elif l.startswith("@page"): cur=[l.split()[-1],sh,[]]; out[-1].append(cur)
        elif l[:2] in("P ","L ") and cur is not None: cur[2].append(([join(w) for w in re.split(r"[ .]+",re.sub(r"[{}']","",re.sub(r"@\d+;","?",l[2:]))) if w],l[0]=="P",False))
    return [[mk(a,L,dict(Q=s,B="")) for a,s,L in t] for t in out]
