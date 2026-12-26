"""Own reader and helpers, nothing imported from switch116/run.py"""
import re,os,sys,json,math; import numpy as np; from collections import OrderedDict,Counter,defaultdict
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
def enc(t):
    for a,b in(("cth","T"),("ckh","K"),("cph","P"),("cfh","F"),("ch","C"),("sh","S")): t=t.replace(a,b)
    return t
def clean(t,comma=True):
    t=re.sub(r"<[-~]>",".",t); t=re.sub(r"<[^>]*>","",t); t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t); t=re.sub(r"@\d+;","*",t); t=re.sub(r"[{}'\s]","",t)
    if not comma: t=t.replace(",","")
    return [w for w in re.split(r"[.,]",enc(t)) if w]
def read(name="ZL",comma=True):
    """page -> dict(L=lines of words, st=paragraph start flags, meta)"""
    f={"ZL":"data/raw/zl/ZL3b-n.txt","IT":"replication/IT2a-n.txt","RF":"replication/RF1b-er.txt"}[name]; P=OrderedDict(); meta={}
    for l in open(os.path.join(R,f),encoding="latin-1"):
        m=re.match(r"<(f\w+)>\s+<!(.*)>",l)
        if m: meta[m[1]]=dict(re.findall(r"\$(\w)=(\w)",m[2])); continue
        m=re.match(r"<(f\w+)\.\w+,.(P\w)[^>]*>\s+(.*)",l)
        if not m: continue
        w=clean(m[3],comma)
        if not w: continue
        d=P.setdefault(m[1],dict(L=[],st=[])); d["L"].append(w); d["st"].append("<%>" in m[3])
    for p in P: P[p]["meta"]=meta.get(p,{}); P[p]["st"][0]=True
    return P
def par(st): return np.cumsum(st)-1
xl=lambda a:np.where(a>0,a*np.log(np.maximum(a,1e-9)),0.)
def g2(c,d):
    """G of 2x2 tables, last axis = two outcomes"""
    h=lambda z:xl(z[...,0])+xl(z[...,1])-xl(z.sum(-1)); return 2*(h(c)+h(d)-h(c+d))
def Gc(X,m=5):
    X=np.asarray(X,float); c=X.cumsum(-2); t=c[...,-1:,:]; c=c[...,m-1:X.shape[-2]-m,:]; return g2(c,t-c)
cn=lambda w,s:sum(w.count(c) for c in s)
kt=lambda w:(cn(w,"kK"),cn(w,"tT")); ed=lambda w:(int(w.endswith("edy")),int(w.endswith("ey")))
tab=lambda L,f:np.array([[sum(f(w)[j] for w in l) for j in(0,1)] for l in L],float)
