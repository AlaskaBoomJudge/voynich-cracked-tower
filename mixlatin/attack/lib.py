"""Attack on mixlatin: own measures. Only the text loaders and the no-message texts come from mixlatin/run.py (mx)."""
import sys,importlib.util; import numpy as np; from collections import Counter,defaultdict
sys.path.insert(0,"mixlatin"); sp=importlib.util.spec_from_file_location("mx","mixlatin/run.py"); mx=importlib.util.module_from_spec(sp); sys.modules["mx"]=mx; sp.loader.exec_module(mx)
def dist(a,b,cap=3):
    if abs(len(a)-len(b))>=cap: return cap
    p=list(range(len(b)+1))
    for i,x in enumerate(a):
        q=[i+1]
        for j,y in enumerate(b): q.append(min(p[j+1]+1,q[-1]+1,p[j]+(x!=y)))
        p=q
    return min(p[-1],cap)
class Text:
    """words as numbers by frequency; -1 = damaged. place: first, second, last, middle"""
    def __init__(s,L,K=200,win=5):
        s.L=L; W=[w for x in L for w in x["w"]]; bad=np.array([b or "?" in w for x in L for w,b in zip(x["w"],x["bad"])]); C=Counter(w for w,b in zip(W,bad) if not b); s.T=[w for w,_ in C.most_common()]; ix={w:i for i,w in enumerate(s.T)}; s.K=K
        s.ty=np.array([-1 if b else ix[w] for w,b in zip(W,bad)]); n=np.array([len(x["w"]) for x in L]); s.li=np.repeat(np.arange(len(L)),n); s.j=np.concatenate([np.arange(k) for k in n]); s.last=np.concatenate([np.arange(k)==k-1 for k in n]); s.top=np.repeat([bool(x["top"]) for x in L],n)
        s.pg=np.unique([x["p"] for x in L],return_inverse=True)[1][s.li]; s.sh=np.unique([x["s"] for x in L],return_inverse=True)[1][s.li]; s.b=np.unique([x["b"] for x in L],return_inverse=True)[1][s.li]
        nt=defaultdict(int); bl=[]
        for x in L: bl.append(-1 if x["top"] else nt[x["p"]]//win); nt[x["p"]]+=not x["top"]
        pl=np.where(s.last&(s.j>0),3,np.minimum(s.j,2)); s.g=np.unique(s.pg*100000+(np.array(bl)[s.li]+1)*10+pl,return_inverse=True)[1]; s.o=np.argsort(s.g,kind="stable")
        T=s.T[:K]; s.D=np.array([[dist(a,b) for b in T] for a in T]) if K<=300 else None
    def shuf(s,r): p=np.empty(len(s.g),int); p[s.o]=np.lexsort((r.random(len(s.g)),s.g)); return s.ty[p]
def splits(t,n=3,seed=5):
    ns=t.sh.max()+1; b=np.zeros(ns,int); b[t.sh]=t.b; H=[]
    for q in range(n):
        r=np.random.default_rng(seed+q); h=np.zeros(ns,int); k=0
        for c in range(b.max()+1):
            for i in r.permutation(np.flatnonzero(b==c)): h[i]=k%2; k+=1
        H.append(h)
    return H
def bunch(t,masks,lags=(1,2,3),n=100,seed=1,line=False,keep=None,nexp=20):
    """learn on half of the sheets the one direction in which the K commonest words bunch; score it on the other half against shuffles inside 5 lines and place.
    masks: dict name -> K x K True where a word pair may count. Returns z per mask, and counts of pairs by spelling distance: seen, expected"""
    r=np.random.default_rng(seed); K=t.K; ns=t.sh.max()+1; ok=np.ones(len(t.ty),bool) if keep is None else keep; P=[]
    for g in lags:
        i=np.flatnonzero((t.li if line else t.pg)[g:]==(t.li if line else t.pg)[:-g]); i=i[ok[i]&ok[i+g]]; P.append((i,i+g))
    a=np.concatenate([p[0] for p in P]); b=np.concatenate([p[1] for p in P]); H=np.array(splits(t)); code=(H*(2**np.arange(len(H)))[:,None]).sum(0); nc=2**len(H); cc=code[t.sh[a]]
    f=np.maximum(np.bincount(t.ty[(t.ty>=0)&ok&(t.ty<K)],minlength=K),1).astype(float); sc=1/np.sqrt(f)
    def cnt(ty):
        x,y=ty[a],ty[b]; m=(x>=0)&(y>=0)&(x<K)&(y<K); c=np.bincount(cc[m]*K*K+x[m]*K+y[m],minlength=nc*K*K).reshape(nc,K,K).astype(np.float32); return c
    half=[[c for c in range(nc) if (c>>q&1)==s] for q in range(len(H)) for s in(0,1)]
    R=cnt(t.ty); E=sum(cnt(t.shuf(r)) for _ in range(nexp))/nexp; U={}
    for k,m in masks.items():
        U[k]=[]
        for h in half: M=(R[h].sum(0)-E[h].sum(0)); M=(M+M.T)*sc*sc[:,None]*m; v,u=np.linalg.eigh(M); U[k].append(u[:,-1]*sc)
    def sco(C):
        o=[]
        for k,m in masks.items(): o.append([float(u@((C[half[i^1]].sum(0)*m)@u)) for i,u in enumerate(U[k])])
        return np.array(o)
    def kinds(C): S=C.sum(0); return [float(S[t.D==d].sum()) for d in range(4)]
    s0=sco(R); S=[];Q=[]
    for _ in range(n): C=cnt(t.shuf(r)); S.append(sco(C)); Q.append(kinds(C))
    S=np.array(S); Z=lambda x:((x-S.mean(0))/(S.std(0)+1e-9)).sum(-1); z0=Z(s0); zz=np.array([Z(x) for x in S]); z=(z0-zz.mean(0))/zz.std(0); Q=np.array(Q)
    conc=[float(np.mean([np.sort((u/sc)**2)[::-1][:5].sum() for u in U[k]])) for k in masks]
    return dict(z=dict(zip(masks,z.tolist())),kinds=dict(seen=kinds(R),exp=Q.mean(0).tolist(),sd=Q.std(0).tolist()),top5=dict(zip(masks,conc)))
def M4(t): return {"all":np.ones((t.K,t.K)),"no repeats":(t.D>0)*1.,"no 1-sign neighbors":(t.D>1)*1.,"no 2-sign neighbors":(t.D>2)*1.}

def theirs(L,lags,seed=1,n=100):
    """their test 1, unchanged except for which neighbors count in 'run'. Returns z: common words line, run; spelling line, run"""
    import inspect
    if lags not in _th:
        s=inspect.getsource(mx.test1); a,b=s.split("c0=(",1); b=b.replace("for g in(1,2,3)","for g in "+repr(lags)); assert repr(lags) in b; ns=dict(vars(mx)); exec(a+"c0=("+b,ns); _th[lags]=ns["test1"]
    d=mx.prep(L); d["L"]=L; return _th[lags](d,n,np.random.default_rng(seed))[0]
_th={}
