"""Attack. Own reader and own score that needs no matching: for two pairs on one page, is the real pairing better than the swapped one?
Fits one slope b: P(real rather than swapped)=logistic(b*(Mii+Mjj-Mij-Mji)). Word choice at a drawing cancels out exactly. Share = b(drawings)/b(ordinary).
Table M from ordinary spaces on other sheets (leave one sheet out)."""
import re,sys,os
import numpy as np
from collections import defaultdict,Counter
ROOT="../../../"; SRC={"ZL":"data/raw/zl/ZL3b-n.txt","IT":"replication/IT2a-n.txt"}
SUB=(("cth","T"),("ckh","K"),("cph","P"),("cfh","F"),("ch","C"),("sh","S"))
def rows(src,sc):
    out=[];page=None
    for l in open(ROOT+SRC[src],encoding="utf8",errors="replace"):
        if l[0]=="#": continue
        h=re.match(r"<(f[^.>]+)>",l)
        if h:
            v=dict(re.findall(r"\$(\w)=(\S)",l)); page=(h[1],v.get("Q","?")+v.get("B","?"),v.get("H","?")); continue
        t=re.match(r"<f[^>]*,.P.[^>]*>\s+(.*)",l)
        if not t or page is None or page[2] not in sc: continue
        s=t[1]; top="<%>" in s
        s=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",s).replace("<->","|"); s=re.sub(r"<[^>]*>","",s); s=re.sub(r"[{}'\s]","",s)
        for a,b in SUB: s=s.replace(a,b)
        s=re.sub(r"[.,]*\|[.,|]*","|",s); s=re.sub(r"[.,]+",".",s).strip(".|"); tok=re.split(r"([.|])",s)
        out.append((page[0],page[1],top,tok[0::2],tok[1::2]))
    return out
bad=re.compile(r"[?@*!]")
def pr(R):
    P=[]
    for pg,sh,top,w,s in R:
        for i,x in enumerate(s):
            if w[i] and w[i+1] and not bad.search(w[i]+w[i+1]): P.append((pg,sh,x=="|",min(i,4)*5+min(len(w)-2-i,4),w[i],w[i+1],top))
    return P
def conv(R): return [(x["page"],x["sheet"],x["top"],[w or "?" for w in x["w"]],["|" if z=="|" else "." for z in x["sep"]]) for x in R]
def strip(w):
    if w[:2]=="qo" and len(w)>2: return w[2:]
    if w[0] in "oy" and len(w)>1: return w[1:]
    if w[0]=="d" and w[1:2] in tuple("aCS"): return w[1:]
    if w[0]=="s" and w[1:2] in tuple("CS"): return w[1:]
    return w
def end(w): return w[:-1] if len(w)>1 and w[-1]=="y" and w[-2] in "rls" else w
# mode: raw; off = stripped everywhere; gaponly = plain table, sign taken off only at drawings
def signs(p,mode):
    l,r=p[4],p[5]
    if mode=="off" or mode=="gaponly" and p[2]: l,r=end(l),strip(r)
    return l[-1],r[0]
B=np.linspace(-3,6,181)
def fit(P,mode,boot=0,seed=0,keep=None):
    s=[signs(p,mode) for p in P]; cd=lambda v:np.unique(v,return_inverse=True)[1]
    a=cd([x[0] for x in s]);b=cd([x[1] for x in s]);S=cd([p[1] for p in P]);G=cd([p[0] for p in P]);g=np.array([p[2] for p in P]);pl=np.array([p[3] for p in P])
    na,nb=a.max()+1,b.max()+1; o=~g; ALL=np.bincount(a[o]*nb+b[o],minlength=na*nb).reshape(na,nb).astype(float)
    cg=np.bincount(pl[g],minlength=25).astype(float); co=np.bincount(pl[o&np.isin(G,G[g])],minlength=25); wt=np.where(co>0,cg/np.maximum(co,1),0)
    L=np.zeros((2,S.max()+1,len(B)))
    for q in np.unique(G[g]):
        i0=np.flatnonzero(G==q); sh=S[i0[0]]; t=o&(S==sh); N=ALL-np.bincount(a[t]*nb+b[t],minlength=na*nb).reshape(na,nb); m=N.sum(0)+.5;m/=m.sum(); T=np.log((N+40*m)/(N.sum(1,keepdims=True)+40)/m)
        for k in(0,1):
            ix=i0[g[i0]==(k==1)]
            if k==1 and keep is not None: ix=ix[keep[ix]]
            n=len(ix)
            if n<2: continue
            M=T[a[ix]][:,b[ix]]; d=M.diagonal(); D=(d[:,None]+d[None]-M-M.T); w=np.ones(n) if k else wt[pl[ix]]; W=np.sqrt(np.outer(w,w))/(n-1); u=np.triu_indices(n,1); D,W=D[u],W[u]; z=(np.abs(D)>1e-9)&(W>0); D,W=D[z],W[z]
            if not len(D): continue
            if len(D)>400: # bin for speed
                e=np.round(D,2); v,inv=np.unique(e,return_inverse=True); W=np.bincount(inv,W); D=v
            L[k,sh]-=(np.logaddexp(0,-np.outer(D,B))*W[:,None]).sum(0)
    be=lambda c:B[np.argmax(np.tensordot(c,L,(0,1)),1)]
    x=be(np.ones(L.shape[1])); 
    if not boot: return x
    us=np.unique(S[g]); r=np.random.default_rng(seed); Z=np.array([be(np.bincount(r.choice(us,len(us)),minlength=L.shape[1]).astype(float)) for _ in range(boot)]); return x,Z
