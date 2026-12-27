"""Own loader: words per sheet for ZL and IT2a (IT loader borrowed from oneline/attack_text/base.py), sheet list from oneline/sheets.json"""
import sys,json,re; sys.path+=["order"]
import numpy as np; from collections import Counter,defaultdict
from base_it import itpages
from lib import PG
SH=json.load(open("oneline/sheets.json")); N=len(SH); nm=np.array([s["g"] for s in SH]); grp=np.array([s["H"]+s["g"] for s in SH]); IA=np.where(nm=="A-plants")[0]; IB=np.where(nm=="B-bathing")[0]
def text(src):
    P={n:[l for l,_,_ in L] for n,L in PG.items()} if src=="ZL" else itpages(); o=[]   # rows: sheet,page idx,line in page,word in line,line length,word
    for i,s in enumerate(SH):
        for j,p in enumerate(s["pages"]):
            for k,l in enumerate(P.get(p,[])):
                for q,w in enumerate(l): o.append((i,j,k,q,len(l),w))
    return o
SER=["k","t","p","f","ch/sh","-y","-n","-r","-l","qo-","len"]
def val(w):
    if not w or "?" in w: return [np.nan]*11
    h=lambda x:float(any(c in w for c in x)); c,s="C" in w,"S" in w
    return [h("kK"),h("tT"),h("pP"),h("fF"),float(c) if c!=s else np.nan]+[float(w[-1]==x) for x in "ynrl"]+[float(w[:2]=="qo"),float(len(w))]
def pairs(T,keep):
    C=[Counter() for _ in range(N)]
    for i,j,k,q,n,w in T:
        if k%2 in keep and 0<q<n-1: C[i].update(w[a:a+2] for a in range(len(w)-1) if "?" not in w[a:a+2])
    return C
def prof(C,V=None):
    V=V or sorted({x for c in C for x in c}); X=np.array([[c[x] for x in V] for c in C],float); return np.sqrt(X/X.sum(1,keepdims=True)),V
def place(X,IA=IA,IB=IB):
    r=[]
    for i in range(len(X)): a=X[IA[IA!=i]].mean(0); d=X[IB[IB!=i]].mean(0)-a; r.append((X[i]-a)@d/(d@d))
    return np.array(r)
