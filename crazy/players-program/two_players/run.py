import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
from common import *
WD={3:-.5,4:1,5:-1,6:1,7:-.5}
CD={d:(-1)**d*(.5 if d in(3,13) else 1) for d in range(3,14)}
def feats(T,w,keep=40):
    f=T.V; c=np.bincount(w,minlength=len(f)); tot=c.sum()
    D=defaultdict(set)
    for i,x in enumerate(f):
        if x:
            ks=["^"+x[0],"^"+x[:2],x[-1]+"$",x[-2:]+"$","len%d"%min(len(x),8),"w="+x]+["has"+q for q in x]
            for k in ks: D[k].add(i)
    M=[]
    for k,v in D.items():
        v=list(v); n=c[v].sum()
        if .008*tot<n<.95*tot: a=np.zeros(len(f)); a[v]=1; M.append(a)
    X=np.array(M).T; p=c/tot; p[0]=0;p=p/p.sum(); X=X-p@X
    S=(X*p[:,None]).T@X; e,U=np.linalg.eigh(S); o=np.argsort(-e)[:keep]; o=o[e[o]>1e-6]
    X=X@U[:,o]/np.sqrt(e[o]); X[0]=0
    return X.astype(np.float32)
class Score:
    def __init__(s,T):
        s.T=T;s.X=feats(T,T.w0);s.ns=T.sheet.max()+1
        ok=T.w0>0; idx=np.arange(T.N); s.pW=[];s.pC=[]
        inn=T.inner
        # W pairs: same line, both inner
        for P,DD,cross in((s.pW,WD,0),(s.pC,CD,1)):
            for d,wt in DD.items():
                i=idx[:-d];j=i+d; k=inn[i]&inn[j]&(T.par[i]==T.par[j])&(T.line[j]-T.line[i]==cross); i=i[k]
                P.append((d,wt/max(1,len(i)),i))
        s.con=[np.where(T.sheet==q)[0] for q in range(s.ns)]
        s.R=np.where(inn&(T.pos>=2)&(T.pos<=T.n-3))[0]; s.sgn=(1-2*(T.pos[s.R]%2)).astype(np.float32)
        s.shR=T.sheet[s.R]
        # centre signs inside sheet
        for q in range(s.ns):
            k=s.shR==q
            if k.any(): s.sgn[k]-=s.sgn[k].mean()
        rng=np.random.default_rng(5); s.sp=np.array([rng.permutation(s.ns)<s.ns//2 for _ in range(20)])
    def mats(s,Y,P):
        F=Y.shape[1];M=np.zeros((s.ns,F,F),np.float32);sh=s.T.sheet
        for d,wt,i in P:
            i=i[np.argsort(sh[i],kind="stable")];b=np.searchsorted(sh[i],np.arange(s.ns+1)); A=Y[i];B=Y[i+d]
            for q in range(s.ns):
                if b[q+1]>b[q]: M[q]+=wt*(A[b[q]:b[q+1]].T@B[b[q]:b[q+1]])
        return (M+M.transpose(0,2,1))/2*1000
    def ho(s,M):
        tot=M.sum(0);A=np.einsum("ks,sab->kab",s.sp.astype(np.float32),M);B=tot-A;r=[]
        for P,Q in((A,B),(B,A)):
            e,U=np.linalg.eigh(P);a=U[:,:,-1]; r.append(np.einsum("ka,kab,kb->k",a,Q,a).mean())
        return np.mean(r)
    def __call__(s,w):
        Y=s.X[w]; g=np.zeros((s.ns,Y.shape[1])); Z=Y[s.R]*s.sgn[:,None]
        np.add.at(g,s.shR,Z); R=(g.sum(0)**2).sum()-(g**2).sum()
        return np.array([s.ho(s.mats(Y,s.pW)),R/len(s.R),s.ho(s.mats(Y,s.pC))])
def test(name,lines,K=99,seed=1,log=None,verbose=False):
    rng=np.random.default_rng(seed);T=Text(lines);w=T.fit(rng);S=Score(T);o=S(T.w0);N=[]
    T.sweep(w,T.gline,rng,100)
    for _ in range(K): T.sweep(w,T.gline,rng,25);N.append(S(w))
    N=np.array(N);z=(o-N.mean(0))/N.std(0);p=(1+(N>=o).sum(0))/(K+1)
    t=f"{name:44s} {T.N:6d} words {S.ns:3d} sheets | "+" | ".join(f"{n} z {a:+6.1f} p {b:.4f}" for n,a,b in zip(("W any start","R restart","C carry on"),z,p))+f" | misfit join {T.fitcheck['LF']:.3f} like {T.fitcheck['S']:.4f}"
    print(t,flush=True)
    if log: open(log,"a",encoding="utf8").write(t+"\n")
    return z,p
def fakebase(lines,seed):
    """a chance copy of a text, as lines again"""
    rng=np.random.default_rng(seed);T=Text(lines);w=T.fit(rng,30);T.sweep(w,T.gline,rng,100); return T,w
def back(T,w,lines):
    o=[];i=0
    for sh,p,segs in lines:
        q=[]
        for g in segs: q.append([T.V[k] for k in w[i:i+len(g)]]);i+=len(g)
        o.append((sh,p,q))
    return o
def players(lines,A,B,own=1.,lapse=.1,restart=True,seed=0):
    """fill the frame `lines` with words of two stocks in turn; own = share of a player's words from the own stock"""
    r=np.random.default_rng(seed);t=0;o=[];pp=None
    for sh,p,segs in lines:
        if restart or p!=pp: t=0
        pp=p;q=[]
        for g in segs:
            h=[]
            for _ in g:
                s=t if r.random()<.5+own/2 else 1-t
                h.append((A,B)[s][r.integers(len((A,B)[s]))])
                if r.random()>lapse: t=1-t
            q.append(h)
        o.append((sh,p,q))
    return o
