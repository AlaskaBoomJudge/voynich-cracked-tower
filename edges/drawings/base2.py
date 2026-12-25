"""Amended score: ordinary spaces are weighted so that place in line, the look of the left word's end and the look of the
right word's start all have the same shares as at the drawings (raking). Only the pairing can then differ."""
from base import *
ltype=lambda w:(endcore(w)!=w,endcore(w)[-1]); rtype=lambda w:(split(w)[0],split(w)[1][0])
code=lambda v:np.unique(np.array([str(x) for x in v]),return_inverse=True)[1]
def rake(g,o,cols,it=40):
    """weights for rows o so each column's shares match rows g"""
    w=np.ones(len(o)); T=[]
    for c in cols:
        n=c.max()+1; t=np.bincount(c[g],minlength=n).astype(float); s=np.bincount(c[o],minlength=n); w[(t[c[o]]==0)]=0; t[s==0]=0; T.append((c[o],t/t.sum(),n))
    for _ in range(it):
        for c,t,n in T: b=np.bincount(c,w,n); w=w*np.where(b[c]>0,t[c]/np.maximum(b[c],1e-12),0)
    return w/w.sum()*len(o)
class Score:
    def __init__(s,P,fns,match=True,raked=True):
        K=np.array([p[3] for p in P]); s.S=code([p[1] for p in P]); pg=code([p[0] for p in P]); s.K=K; s.E={}
        gp=np.unique(pg[K=="g"]); inn=np.isin(pg,gp); s.g=np.flatnonzero(K=="g"); s.o=np.flatnonzero((K=="o")&inn); s.e=np.flatnonzero((K=="e")&inn)
        place=code([(p[5],p[6],p[7]) for p in P]); lt=code([ltype(p[8]) for p in P]); rt=code([rtype(p[9]) for p in P])
        s.v=np.ones(len(P)); s.v[s.o]=rake(s.g,s.o,[place,lt,rt] if match else [place])
        f=np.random.default_rng(0).permutation(s.S.max()+1)%6
        for name,fn in fns.items():
            A=code([fn[0](p[8]) for p in P]);B=code([fn[1](p[9]) for p in P]);na,nb=A.max()+1,B.max()+1;E=np.full(len(P),np.nan);T=[]
            for k in range(6):
                t=(K=="o")&(f[s.S]!=k); N=np.bincount(A[t]*nb+B[t],minlength=na*nb).reshape(na,nb).astype(float);q=N.sum(0)+.5;q/=q.sum();T.append(np.log2((N+40*q)/(N.sum(1,keepdims=True)+40)/q))
            for ix0 in(s.g,s.o,s.e):
                od=ix0[np.argsort(pg[ix0],kind="stable")]
                for ix in np.split(od,np.flatnonzero(np.diff(pg[od]))+1):
                    ix=ix[s.v[ix]>0]
                    if len(ix)<2: continue
                    M=T[f[s.S[ix[0]]]][A[ix]][:,B[ix]];d=M.diagonal();v=s.v[ix]; E[ix]=d-(M@v-d*v)/(v.sum()-v)
            s.E[name]=E
    def calc(s,name,w=None,sub=None):
        E=s.E[name];ok=~np.isnan(E);w=np.ones(len(E)) if w is None else w;r=[]
        for ix in(s.g if sub is None else sub,s.o,s.e): ix=ix[ok[ix]];u=w[ix]*s.v[ix]; r.append((u*E[ix]).sum()/max(u.sum(),1e-9))
        return r[0],r[1],r[2],r[0]/r[1],r[2]/r[1]
    def boot(s,name,n=2000,seed=0,sub=None):
        rg=np.random.default_rng(seed);us=np.unique(s.S[s.g]);B=[]
        for _ in range(n): c=np.bincount(rg.choice(us,len(us)),minlength=s.S.max()+1).astype(float); B.append(s.calc(name,c[s.S],sub))
        return np.array(B)
FN={"off":VO,"raw":RAW}
