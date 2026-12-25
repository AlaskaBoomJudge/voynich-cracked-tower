"""Darkness of each word after removing which signs it has, its size, and the page's smooth light pattern."""
from rows import *
SG='o e a i n y d l r s c h k t p f m g q'.split()
def clean(P,deg=2):
    """adds r['z'] = list of darkness residuals (positive = darker), None when missing"""
    X=[];y=[];where=[]
    for p,v in P.items():
        for k,r in enumerate(v['rows']):
            r['z']=[None]*len(r['w'])
            for i,w in enumerate(r['w']):
                if w and w[3]:
                    t=w[5]; X.append([t.count(s)/len(t) for s in SG]+[1/len(t),len(t),float(t.startswith('q'))]); y.append(-w[3]); where.append((p,k,i,(w[0]+w[1])/2,w[2] or 0))
    X=np.array(X);y=np.array(y);pg=np.array([w[0] for w in where])
    def dem(M):
        M=M.copy()
        for p in set(pg): m=pg==p; M[m]-=M[m].mean(0)
        return M
    A,b=dem(X),dem(y); c=np.linalg.solve(A.T@A+5*np.eye(A.shape[1]),A.T@b); e=b-A@c
    xy=np.array([w[3:] for w in where]);xy[:,1]=[P[w[0]]['rows'][w[1]]['w'][w[2]][6-4] or np.nan for w in where]
    for p in set(pg):
        m=(pg==p); ok=m&np.isfinite(xy[:,1]); 
        u=(xy-np.nanmean(xy[ok],0))/1000
        T=lambda q:np.stack([u[q,0]**i*u[q,1]**j for i in range(deg+1) for j in range(deg+1-i)],1)
        if ok.sum()<30: e[m]=np.nan; continue
        cc=np.linalg.lstsq(T(ok),e[ok],rcond=None)[0]; e[ok]-=T(ok)@cc; s=np.std(e[ok]); e[ok]=np.clip(e[ok]/s,-3,3); e[m&~ok]=np.nan
    for w,v in zip(where,e):
        if np.isfinite(v): P[w[0]]['rows'][w[1]]['z'][w[2]]=float(v)
    return P
