import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
from common import *
import numpy as np, functools
W6=np.array([6,5,4,3,2,1.])
@functools.lru_cache(maxsize=None)
def alike(a,b):
    if a==b: return True
    x,y=len(a),len(b)
    if abs(x-y)>1: return False
    if x>y: a,b,x,y=b,a,y,x
    i=0
    while i<x and a[i]==b[i]: i+=1
    return a[i+1:]==b[i+1:] if x==y else a[i:]==b[i+1:]
def al(a,b): return alike(a,b) if a<=b else alike(b,a)
def simmat(words):
    u,t=np.unique(words,return_inverse=True); n=len(u); u=list(map(str,u)); M=np.eye(n)
    for i in range(n):
        for j in range(i): M[i,j]=M[j,i]=alike(u[j],u[i])
    return M[np.ix_(t,t)]
def score_page(p):
    """per line: raw look-alike pairs, expected pairs"""
    L=[l[0] for l in p["lines"]]; w=[x for l in L for x in l]; S=simmat(w); n=len(w); q=(S.sum(1)-1)/max(n-1,1); o=[];i=0
    for l in L:
        k=len(l); o.append(((S[i:i+k,i:i+k].sum()-k)/2,(k-1)/2*q[i:i+k].sum(),k)); i+=k
    return np.array(o)
def prep(P,minl=8):
    P=[p for p in P if len(p["lines"])>=minl and sum(len(l[0]) for l in p["lines"])>=40]
    for p in P:
        s=score_page(p); p["raw"]=s; p["cls"]=np.array([0 if l[1] else 1 if l[2] else 2 for l in p["lines"]])
        p["pz"]=(s[:,0].sum()-s[:,1].sum())/np.sqrt(s[:,1].sum()+1); p["excess"]=s[:,0].sum()/max(s[:,1].sum(),1e-9)
    # even out by scribe: line length (straight line + square) and kind of line
    for h in set(p["hand"] for p in P):
        Q=[p for p in P if p["hand"]==h]; s=np.concatenate([p["raw"] for p in Q]); c=np.concatenate([p["cls"] for p in Q])
        y=(s[:,0]-s[:,1])/np.sqrt(s[:,1]+.5); k=s[:,2]; X=np.c_[np.ones(len(k)),k,k**2,c==0,c==1].astype(float); r=y-X@np.linalg.lstsq(X,y,rcond=None)[0]; r=np.clip(r,-9,np.quantile(r,.99)); i=0
        for p in Q: m=len(p["raw"]); p["r"]=r[i:i+m]; i+=m
    return P
def acc(Z):
    n=Z.shape[-1]; return sum(w*(Z[...,:-d]*Z[...,d:]).sum(-1) for d,w in zip(range(1,7),W6) if n>d)
def lines_test(P,K=5000,seed=1):
    rng=np.random.default_rng(seed); o=0;N=np.zeros(K); lag=np.zeros(6); den=0
    for p in P:
        z=p["r"]-p["r"].mean(); o+=acc(z); N+=acc(rng.permuted(np.tile(z,(K,1)),axis=1)); den+=(z**2).sum()
        for d in range(1,7): lag[d-1]+=(z[:-d]*z[d:]).sum()+(z**2).sum()/len(z)*(len(z)-d)/(len(z)-1)
    return (1+(N>=o-1e-9).sum())/(K+1),(o-N.mean())/N.std(),lag/den
def pages_test(P,K=5000,seed=1):
    """next page on another sheet, same scribe and section; whole sheets trade places"""
    rng=np.random.default_rng(seed); st=[p["hand"]+p["sec"] for p in P]; v=np.array([p["pz"] for p in P])
    for k in set(st):
        m=[i for i,a in enumerate(st) if a==k]; v[m]-=v[m].mean()
    pr=np.array([(i,i+1) for i in range(len(P)-1) if P[i+1]["idx"]==P[i]["idx"]+1 and st[i]==st[i+1] and P[i]["sheet"]!=P[i+1]["sheet"]]); same=np.array([(i,i+1) for i in range(len(P)-1) if P[i+1]["idx"]==P[i]["idx"]+1 and P[i]["leaf"]==P[i+1]["leaf"]])
    if len(pr)<8: return None
    S={}
    for i,p in enumerate(P): S.setdefault((p["sheet"],st[i]),[]).append(i)
    fam={}
    for k,x in S.items(): fam.setdefault((k[1],len(x)),[]).append(x)
    f=lambda u:(u[pr[:,0]]*u[pr[:,1]]).sum(); o=f(v); N=np.empty(K)
    for q in range(K):
        u=v.copy()
        for F in fam.values():
            for a,b in zip(F,rng.permutation(len(F))):
                u[a]=v[F[b]]
        N[q]=f(u)
    return (1+(N>=o-1e-9).sum())/(K+1),(o-N.mean())/N.std(),np.corrcoef(v[pr[:,0]],v[pr[:,1]])[0,1],np.corrcoef(v[same[:,0]],v[same[:,1]])[0,1],len(pr)
