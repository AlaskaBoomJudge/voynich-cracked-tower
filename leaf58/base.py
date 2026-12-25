import sys,re,numpy as np
from collections import Counter,defaultdict
sys.path[:0]=["pixels","weirdpages"]
import core
meta=core.meta; LEAF=("f58r","f58v"); N=370
def flat(L): return [w for q,_,_ in L for w in q if "?" not in w]
def grp(n):
    m=meta[n]; h,l,i=m.get("H"),m.get("L"),m["I"]
    if n in LEAF: return "leaf"
    if h=="1" and l=="A": return "A1"
    if h=="3" and i=="S": return "S3"
    if n=="f115r": return "S3"
    if h=="2": return "B2bath" if i=="B" else "B2herb" if i=="H" else "B2other"
    return {"3":"B3herb","4":"H4","5":"H5"}.get(h,"?")
class Bk:
    def __init__(s,f="ZL"):
        s.P,_=core.load(f,mn=1); s.O,_=core.load(f,other=True,mn=1); s.pg={n:flat(L) for n,L in s.P}; s.L=dict(s.P)
        g=defaultdict(list)
        for n in s.pg:
            for w in s.pg[n]: g[grp(n)].append((w,n))
        s.g=g; s.blocks={}
        for k,v in g.items():
            if k=="leaf": continue
            m=round(len(v)/N)
            if m<1: m=1
            c=np.linspace(0,len(v),m+1).astype(int); s.blocks[k]=[[w for w,_ in v[a:b]] for a,b in zip(c,c[1:])]
        s.r,s.v=s.pg["f58r"],s.pg["f58v"]
    def ref(s,ks,skip=()): return [w for k in ks for i,b in enumerate(s.blocks[k]) if (k,i) not in skip for w in b]
def pairs(ws):
    c=Counter()
    for w,n in (ws.items() if isinstance(ws,dict) else ((w,1) for w in ws)):
        for a,b in zip("^"+w,w+"$"): c[a+b]+=n
    return c
def js(a,b):
    K=list(set(a)|set(b)); p=np.array([a.get(k,0) for k in K],float); q=np.array([b.get(k,0) for k in K],float); p/=p.sum(); q/=q.sum(); m=(p+q)/2
    h=lambda x:-(x[x>0]*np.log2(x[x>0])).sum()
    return h(m)-(h(p)+h(q))/2
