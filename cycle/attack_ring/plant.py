from base import *
import zlib
from itertools import combinations
# My own planting: totals are measured on the finished pages and scaled until right (the study's were not).
def pm(G,H): p=G.base*np.exp(np.clip(H-(H@G.base)[:,None],-6,6)); return (p/p.sum(1,keepdims=True))@G.Z
def cen_(G,Y):
    Y=Y-Y.mean(0)
    if G.cen: 
        c=np.array(G.cen)
        for k in set(G.cen): Y[c==k]-=Y[c==k].mean(0)
    return Y
def tot(G,H): return (cen_(G,pm(G,H))**2).sum(1).mean()
def fit(G,H0,H,target):
    lo,hi=0,4
    for _ in range(18):
        m=(lo+hi)/2
        if tot(G,H0+m*H)<target: lo=m
        else: hi=m
    return m*H
def target(G):
    N=lambda C:cen_(G,C@G.Z/np.maximum(C.sum(1),1)[:,None]); return float((N(G.CA)*N(G.CB)).sum(1).mean())
def unit(U): U=U-U.mean(0); return U/np.sqrt((U**2).sum(1).mean())
def wheelpart(G,r,kind,K,st=None,ang=None):
    if st is None: st=r.integers(0,K,G.n)
    if kind=="u": return unit(r.standard_normal((K,8))[st])@G.dirs(8,r).T
    S=sorted({c for x in G.V for c in x}); ph=dict(zip(S,r.uniform(0,2*np.pi,len(S)))); Y=np.array([[sum(np.cos(ph[c]) for c in x),sum(np.sin(ph[c]) for c in x)] for x in G.V]); Y-=G.base@Y; e,Q=np.linalg.eigh((Y*G.base[:,None]).T@Y); Y=Y@Q/np.sqrt(e)
    an=2*np.pi*st/K if ang is None else ang; return unit(np.c_[np.cos(an),np.sin(an)])@Y.T
def back(G,r,kind):
    if kind=="real":   # real pages' own differences
        N=(G.CA+G.CB).sum(1); E=cen_(G,(G.CA+G.CB)@G.Z/N[:,None]); T=target(G); return (E*(T/(T+G.Z.shape[1]/N))[:,None])@G.Z.T
    u=sorted(set(G.sheets)); ix=[u.index(x) for x in G.sheets]   # "sheet": 70% shared by the sheet, 30% page
    a=unit(r.standard_normal((len(u),6))[ix])@G.dirs(6,r).T; b=unit(r.standard_normal((G.n,6)))@G.dirs(6,r).T; return np.sqrt(.7)*a+np.sqrt(.3)*b if kind=="sheet" else b
def plant(G,r,s,kind="w",K=12,bg="real",st=None,ang=None):
    T=target(G); H=np.zeros((G.n,len(G.V)))
    if G.cen:
        c=np.array(G.cen); M=(G.CA+G.CB)@G.Z/(G.CA+G.CB).sum(1)[:,None]
        for k in set(G.cen): H[c==k]=(M[c==k].mean(0)-M.mean(0))@G.Z.T
    if s>0: H=H+fit(G,H,wheelpart(G,r,kind,K,st,ang),s*T)
    if s<1: H=H+fit(G,H,back(G,r,bg),T)
    return G.draw(H,r)
def twin(CA,CB,Z,sheets,quires,cen=None):   # own version of the study's "twin" score
    _,V,_=prep(CA,CB,Z,6,cen); f=lambda C:C@Z/np.maximum(C.sum(1),1)[:,None]@V
    a,b=f(CA),f(CB); a=a-a.mean(0); b=b-b.mean(0)
    if cen is not None:
        c=np.array(cen)
        for k in set(cen): a[c==k]-=a[c==k].mean(0); b[c==k]-=b[c==k].mean(0)
    q=np.array(quires); s=np.array(sheets); d=((a[:,None]-a[None])**2).sum(2); d[q[:,None]==q[None]]=1e9; j=d.argmin(1); S=(a*b).sum(1).mean(); g=b@b.T; I=(s[:,None]==s[None])&~np.eye(len(a),dtype=bool); return (b*b[j]).sum(1).mean()/S,g[I].mean()/S
def hole(CA,CB,Z,cen=None):   # own ring sign: pages at even distance from a centre. 1 = clean ring, 2 = plain cloud
    y,_,_=prep(CA,CB,Z,4,cen); return min((lambda r2:(r2**2).mean()/r2.mean()**2)((y[:,list(p)]**2).sum(1)) for p in combinations(range(3),2))
MK=json.load(open("../ring/marks.json")); GC={}
def grp(n,w="ZL"):
    if (n,w) not in GC:
        if n=="1H": GR["1H"]=lambda p:GR["1A"](p) and p["kind"]=="H"
        GC[n,w]=Group(w,n)
    return GC[n,w]
def seed(t): return np.random.default_rng(zlib.crc32(("attack"+repr(t)).encode()))
