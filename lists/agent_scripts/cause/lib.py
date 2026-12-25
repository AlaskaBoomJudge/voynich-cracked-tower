import sys, os, re, collections, functools, random, math
ROOT="PROJECT"
sys.path[:0]=[ROOT+"/lists",ROOT+"/magic",ROOT+"/drawings"]; sys.dont_write_bytecode=True
import numpy as np
from common import read, ok
from run_shared import HM, like
from undo import units
def meta():
    out={}
    for r in open(ROOT+"/data/raw/zl/ZL3b-n.txt",encoding="utf-8",errors="replace"):
        h=re.match(r"^<(f\d+[rv]\d?)>\s*(.*)$",r)
        if h: out[h.group(1)]=dict(re.findall(r"\$([A-Z])=(\w)",h.group(2)))
    return out
META=meta()
def leaf(p): return int(re.match(r"f(\d+)",p).group(1))
class S: pass
def voy(name="ZL",join=False,edges=False):
    """stretches of inner words. Same filter as lists/run.py gaps(): pages >=80 words"""
    U=collections.OrderedDict()
    for l in read(name,join): U.setdefault(l["page"],[]).append(l)
    out=[]
    for p,L in U.items():
        if sum(ok(w) for l in L for s in l["segs"] for w in s)<80: continue
        for l in L:
            k=len(l["segs"]); row=[(w if ok(w) else None,(i==0 and si>0) or (i==len(s)-1 and si<k-1)) for si,s in enumerate(l["segs"]) for i,w in enumerate(s)]
            out+=cutrow(row,p,l["n"],l["first"],l["last"],edges)
    return out
def cutrow(row,p,n,first=False,last=False,edges=False):
    out=[];cur=[];st=0;r=row if edges else row[1:-1]
    for i,(w,b) in enumerate(r+[(None,True)]):
        if w is None or b:
            if len(cur)>=3:
                s=S(); s.w=cur; s.page=p; s.n=n; s.first=first; s.last=last; s.st=st; s.full=[x for x,_ in row]; s.N=len(row); out.append(s)
            cur=[]; st=i+1
        else: cur.append(w)
    return out
def units_to(U): return [s for p,L in U.items() for n,(f,r) in enumerate(L) for s in cutrow(r,p,n,f)]
def allpairs(X):
    """arrays: stretch idx, i, j, page idx, n"""
    a=[];pg={}
    for k,s in enumerate(X):
        n=len(s.w); P=pg.setdefault(s.page,len(pg))
        for i in range(n):
            for j in range(i+1,n): a.append((k,i,j,P,n))
    return np.array(a),pg
def simv(X,A,f=like): return np.array([f(X[k].w[i],X[k].w[j]) for k,i,j,_,_ in A],float)
def excess(A,v,g,mask=None,gdist=None):
    """per-page sums of (v - stretch mean over mask) at gap g, and counts"""
    m=np.ones(len(A),bool) if mask is None else mask
    d=A[:,2]-A[:,1]; K=A[:,0].max()+1; P=A[:,3].max()+1
    s=np.bincount(A[m,0],v[m],K); c=np.bincount(A[m,0],minlength=K); mu=s/np.maximum(c,1)
    q=m&(d==g); r=v[q]-mu[A[q,0]]
    return np.bincount(A[q,3],r,P), np.bincount(A[q,3],minlength=P)
rng=np.random.default_rng(7)
def bs(s,c,B=2000,scale=100):
    P=len(s); W=rng.multinomial(P,np.ones(P)/P,size=B); b=scale*(W@s)/np.maximum(W@c,1); return scale*s.sum()/max(1,c.sum()),*np.percentile(b,[2.5,97.5]),b.std()
def fm(t): return f"{t[0]:+6.2f} [{t[1]:+.2f},{t[2]:+.2f}]"
