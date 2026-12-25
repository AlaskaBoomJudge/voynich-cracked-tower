"""The score. Works on pages=[dict(page,sheet,lines=[dict(L,R,C,W,end,draw,ok,...)])]. All lengths divided by med (typical word width).
P  = space physically left at the line end, against the right edge drawn through nearby lines
N  = shortfall of writing in the line, against what nearby lines hold (undoes stretching and squeezing)
M  = P+N  (main). Link = correlation of M with the width of the next line's first word, both taken against their page mean."""
import numpy as np
def slack(pg,med,drawok=False,full=5):
    L=pg["lines"]; n=len(L); g=lambda k:np.array([d.get(k,np.nan) for d in L],float)
    Lx,Rx,C=g("L"),g("R"),g("C"); body=np.array([d["ok"] and not d["end"] and (drawok or not d["draw"]) for d in L])
    out=[]
    # drop far short lines (drawing to the right, broken lines) from edge estimate: robust by median of neighbours
    for i in range(n):
        if not body[i]: continue
        J=[j for j in range(max(0,i-full),min(n,i+full+1)) if j not in(i,i+1) and body[j]]
        if len(J)<4: continue
        J=np.array(J); mR=np.median(Rx[J]); J=J[np.abs(Rx[J]-mR)<1.5*med]
        if len(J)<4: continue
        X=np.c_[np.ones(len(J)),J-i]; A=np.linalg.inv(X.T@X+np.diag([1e-9,20.]))@X.T
        r=(A@Rx[J])[0]; l=(A@Lx[J])[0]; c=(A@C[J])[0]
        P=(r-Rx[i])/med; N=((r-Lx[i])*c/(r-l)-C[i])/med
        if abs(P)<1.5 and abs(N)<3: out.append((i,P,N))
    return out
def table(pages,med,key="W",drawok=False,ks=(1,)):
    """rows: page index, sheet, i, P, N, then the wanted word widths (key, in med units)"""
    T=[]
    for q,pg in enumerate(pages):
        L=pg["lines"]
        for i,P,N in slack(pg,med,drawok):
            if not L[i+1]["ok"] or (L[i+1]["draw"] and not drawok): continue
            w=L[i+1].get(key)
            if w is None or w!=w: continue
            T.append((q,i,P,N,w/med))
    return np.array(T,float).reshape(-1,5)
def center(q,x):
    x=x.astype(float).copy()
    for p in np.unique(q): x[q==p]-=x[q==p].mean()
    return x
def corr(a,b): return float((a*b).sum()/np.sqrt((a*a).sum()*(b*b).sum()))
def link(T,which="M"):
    s={"P":T[:,2],"N":T[:,3],"M":T[:,2]+T[:,3]}[which]; return corr(center(T[:,0],s),center(T[:,0],T[:,4]))
def full(T,sheets,K=999,seed=0,which="M"):
    """r, page-shuffle p (one sided), 95% range by whole sheets (sheets: page index -> name)"""
    r=np.random.default_rng(seed); q=T[:,0]; s=center(q,{"P":T[:,2],"N":T[:,3],"M":T[:,2]+T[:,3]}[which]); w=center(q,T[:,4]); o=corr(s,w)
    idx=[np.where(q==p)[0] for p in np.unique(q)]; hi=0
    for _ in range(K):
        v=w.copy()
        for ix in idx: v[ix]=w[r.permutation(ix)]
        hi+=corr(s,v)>=o
    U={}
    for ix in idx: U.setdefault(sheets[int(q[ix[0]])],[]).append(ix)
    U=[np.concatenate(u) for u in U.values()]; m=np.array([[(s[u]*w[u]).sum(),(s[u]**2).sum(),(w[u]**2).sum()] for u in U])
    B=m[r.integers(0,len(U),(2000,len(U)))].sum(1); b=B[:,0]/np.sqrt(B[:,1]*B[:,2])
    return dict(r=o,p=(hi+1)/(K+1),lo=float(np.quantile(b,.025)),hi=float(np.quantile(b,.975)),n=len(T),units=len(U))
