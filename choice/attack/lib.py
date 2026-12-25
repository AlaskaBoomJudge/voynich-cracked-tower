"""Own loader and tools, written from the raw files, not from choice/base.py."""
import os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[k]="1"
import re,numpy as np
from collections import Counter,defaultdict
SRC={"ZL":"data/raw/zl/ZL3b-n.txt","IT":"replication/IT2a-n.txt"}
A="ydstop"
raw=open(SRC["ZL"],encoding="utf8",errors="replace").read()
META={}
for m in re.finditer(r"(?m)^<(f\w+)>\s*<!([^>]*)>",raw): META[m[1]]=dict(re.findall(r"\$(\w)=(\w)",m[2]))
def one(w):
    for a,b in (("cth","T"),("ckh","K"),("cph","P"),("cfh","F"),("ch","C"),("sh","S")): w=w.replace(a,b)
    return w
def lines(src):
    """list of dicts page, words, gap positions, para-first, para-last; scribes 1-3, paragraph text"""
    out=[];last=None;ended=True
    for l in open(SRC[src],encoding="utf8",errors="replace"):
        m=re.match(r"<(f\w+)\.(\w+),.(\w+)>\s*(.*)",l)
        if not m or m[3][0]!="P" or META.get(m[1],{}).get("H") not in ("1","2","3"): continue
        pg,num,_,t=m.groups()
        if pg!=last: ended=True; last=pg
        first="<%>" in t or ended; ended="<$>" in t
        t=t.replace("<->","|"); t=re.sub(r"<[^>]*>","",t); t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t); t=re.sub(r"@\d+;","?",t); t=re.sub(r"[{}']","",t)
        W=[];gap=set()
        for i,part in enumerate(t.split("|")):
            if i: gap.add(len(W))
            W+=[one(x) for x in re.split(r"[.,\s]+",part) if x]
        if W: out.append(dict(pg=pg,num=num,w=W,gap=gap,first=first,last=ended,H=META[pg]["H"],sheet=str(META[pg].get("Q"))+str(META[pg].get("B")),I=META[pg].get("I","?"),L=META[pg].get("L","?")))
    n=Counter()
    for l in out: n[l["pg"]]+=len(l["w"])
    out=[l for l in out if n[l["pg"]]>=30]
    for i,l in enumerate(out): l["up"]=out[i-1] if i and out[i-1]["pg"]==l["pg"] else None
    return out
def core(w):
    """clean case: (sign or '-', rest) else None"""
    if len(w)<2 or "?" in w[:3]: return None
    if w[0] in "CS": return "-",w
    if len(w)>2 and w[0] in A and w[1] in "CS": return w[0],w[1:]
    return None
