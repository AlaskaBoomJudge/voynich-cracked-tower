"""which tests stay when each number may count once (correlation over all texts above the cut, kept in the oldest list)"""
from ajlib import *
def keep(cut,ids=RK+SD):
    out={}
    for r in RS:
        n=len(A34); V=np.array([[m.get(t,np.nan) for t in KEY[r]] for i in ids for m in M[i,r]],float); V=np.where(np.isfinite(V),V,np.nanmean(np.where(np.isfinite(V),V,np.nan),0)); s=V.std(0); C=np.abs(np.corrcoef(np.where(s>0,V,np.random.default_rng(0).normal(size=V.shape)).T)); g=list(range(V.shape[1]))
        for a in range(n,V.shape[1]):
            for c in range(a+1,V.shape[1]):
                if C[a,c]>cut: x,y=g[a],g[c]; g=[min(x,y) if v in(x,y) else v for v in g]
        out[r]={KEY[r][j] for j in range(n,V.shape[1]) if g[j]==j}
    return out
KEEP={"lists, one copy of each number (.9999):":keep(.9999),"lists, one copy (.99):":keep(.99),"lists, one copy (.95):":keep(.95)}
