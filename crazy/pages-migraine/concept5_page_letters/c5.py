import sys,os,re,collections
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
from common import *
import numpy as np
MINW=40; NPC=8
def feats(words,signs):
    ix={s:i for i,s in enumerate(signs)}; M=np.zeros((len(words),len(signs)))
    for r,w in enumerate(words):
        for c in w:
            if c in ix: M[r,ix[c]]+=1
    return M
class Book:
    """list of pages: dict(name, sheet, leaf, hand, sec, idx, lines=[list of words])"""
    def __init__(s,P):
        P=[p for p in P if sum(map(len,p["lines"]))>=MINW]; s.P=P; n=len(P)
        c=collections.Counter(x for p in P for l in p["lines"] for w in l for x in w); T=sum(c.values())
        s.signs=[a for a,b in c.most_common() if b/T>.004][:24]
        s.L=[[feats(l,s.signs) for l in p["lines"]] for p in P]
        s.st=[p["hand"]+p["sec"] for p in P]; s.n=np.array([sum(map(len,p["lines"])) for p in P])
        s.pairs=np.array([(i,i+1) for i in range(n-1) if P[i+1]["idx"]==P[i]["idx"]+1])
        sh=collections.OrderedDict()
        for i,p in enumerate(P): sh.setdefault(p["sheet"],collections.OrderedDict()).setdefault(p["leaf"],[]).append(i)
        s.sheets=[list(x.values()) for x in sh.values()]
        s.fam=collections.defaultdict(list)
        for k,x in enumerate(s.sheets): s.fam[tuple(sorted(tuple(sorted(s.st[i] for i in l)) for l in x))].append(k)
        s.WX=[np.concatenate(x) for x in s.L]
        s.Sw=sum(((w-w.mean(0)).T@(w-w.mean(0))) for w in s.WX)/(s.n.sum()-n)
        ev,U=np.linalg.eigh(s.Sw); s.white=U@np.diag(1/np.sqrt(np.maximum(ev,ev.max()*1e-3)))
    def center(s,X):
        X=X.copy()
        for k in set(s.st):
            m=[i for i,a in enumerate(s.st) if a==k]; X[m]-=X[m].mean(0)
        return X
    def half(s,h):
        o=[]
        for x in s.L:
            y=[a for j,a in enumerate(x) if h is None or j%2==h]; y=np.concatenate(y) if y else np.concatenate(x); o.append(y.mean(0) if len(y) else np.zeros(len(s.signs)))
        return s.center(np.array(o)@s.white)*np.sqrt(np.median(s.n))
def kmeans(X,k,rng,re_=6,it=40):
    best=None
    for _ in range(re_):
        C=[X[rng.integers(len(X))]]
        for _ in range(k-1):
            d=np.min(((X[:,None]-np.array(C)[None])**2).sum(2),1); C.append(X[rng.choice(len(X),p=d/d.sum())])
        C=np.array(C)
        for _ in range(it):
            t=((X[:,None]-C[None])**2).sum(2).argmin(1); N=np.array([X[t==j].mean(0) if (t==j).any() else X[rng.integers(len(X))] for j in range(k)])
            if np.allclose(N,C): break
            C=N
        e=((X-C[t])**2).sum()
        if best is None or e<best[0]: best=(e,t)
    return best[1]
def types(B,rng,ks=(1,2,3,4,5,6,8,10,12,14,17,20,23,26),fixed=None):
    X=B.half(None); U=np.linalg.svd(X,full_matrices=False)[2][:NPC]; X=X@U.T
    A=[B.half(0)@U.T,B.half(1)@U.T]; err=[]
    for k in ks:
        e=0
        for a,b in((0,1),(1,0)):
            t=kmeans(A[a],k,rng,3) if k>1 else np.zeros(len(X),int); Y=A[b]
            S=np.zeros((k,Y.shape[1])); np.add.at(S,t,Y); c=np.bincount(t,minlength=k)
            m=np.where((c[t]>1)[:,None],(S[t]-Y)/np.maximum(c[t]-1,1)[:,None],0); e+=((Y-m)**2).sum()
        err.append(e)
    k=fixed or max(2,ks[int(np.argmin(err))])
    return kmeans(X,k,rng,10),k,np.array(err)/err[0]
def shuffles(B,K,rng):
    """slot -> page; sheets trade places in their family, leaves and faces swap"""
    O=np.empty((K,len(B.P)),int); fam=list(B.fam.values())
    for q in range(K):
        o=O[q]
        for f in fam:
            for a,b in zip(f,rng.permutation(f)):
                A=B.sheets[a]; C=[l[::-1] if rng.random()<.5 else l for l in B.sheets[b]]
                if rng.random()<.5: C=C[::-1]
                for x,y in zip([i for l in A for i in l],[i for l in C for i in l]): o[x]=y
    return O
def scores(T,pairs,k):
    """T: rows of type sequences"""
    R=len(T); a=T[:,pairs[:,0]]; b=T[:,pairs[:,1]]; N=np.zeros((R,k*k)); ix=a*k+b
    for r in range(R): N[r]=np.bincount(ix[r],minlength=k*k)
    N=N.reshape(R,k,k); d=np.arange(k); N[:,d,d]=0
    r_=N.sum(2); c_=N.sum(1); E=r_[:,:,None]*c_[:,None,:]; E[:,d,d]=0
    for _ in range(12):
        s=E.sum(2); E*=np.where(s>0,r_/np.maximum(s,1e-9),0)[:,:,None]; s=E.sum(1); E*=np.where(s>0,c_/np.maximum(s,1e-9),0)[:,None,:]
    with np.errstate(all="ignore"): G=2*np.nansum(np.where(N>0,N*np.log(N/E),0),(1,2))
    M=N+N.transpose(0,2,1); D=np.where(M>0,(N-N.transpose(0,2,1))**2/np.maximum(M,1),0).sum((1,2))/2
    return np.c_[G,D]
def test(B,t,k,O):
    S=scores(np.vstack([t[None],t[O]]),B.pairs,k); p=(1+(S[1:]>=S[0]-1e-9).sum(0))/len(S); z=(S[0]-S[1:].mean(0))/np.maximum(S[1:].std(0),1e-9)
    return p,z
def voyb(w,hands=None): return Book([dict(p,lines=[l[0] for l in p["lines"]]) for p in pages(w) if hands is None or p["hand"] in hands])
def comps(B):
    """sheet part and page-in-sheet part of the look, word noise removed (raw feature units)"""
    X=B.center(np.array([w.mean(0) for w in B.WX])); W=np.zeros((X.shape[1],)*2); S=W.copy(); df=0; Nn=W.copy(); m=[]
    for x in B.sheets:
        i=[a for l in x for a in l]; 
        if len(i)>1: Y=X[i]-X[i].mean(0); W+=Y.T@Y; Nn+=sum((1-1/len(i))/B.n[a] for a in i)*B.Sw; df+=len(i)-1
        m.append(X[i].mean(0))
    W=(W-Nn)/df; m=np.array(m); S=m.T@m/len(m)-B.Sw*np.mean([1/sum(B.n[a] for l in x for a in l) for x in B.sheets])-W/3.5
    def psd(A): e,U=np.linalg.eigh(A); return U@np.diag(np.maximum(e,0))@U.T
    return psd(S),psd(W)
def draw(S,m,rng): e,U=np.linalg.eigh(S); return rng.normal(size=(m,len(S)))*np.sqrt(np.maximum(e,0))@U.T
def synth(B,rng,letters=None,mult=1.0,face=0.0,comp=None):
    """Pages with the real sheet pattern. letters: one symbol per page carries the page part. face: extra likeness of consecutive pages."""
    S,W=comp; q=len(B.signs); pool={k:np.concatenate([B.P[i]["lines"][j] for i in range(len(B.P)) if B.st[i]==k for j in range(len(B.P[i]["lines"]))]) for k in set(B.st)}
    F={k:feats(v,B.signs) for k,v in pool.items()}; sh=draw(S,len(B.sheets),rng); D=np.zeros((len(B.P),q))
    for a,x in enumerate(B.sheets):
        for l in x: D[l]+=sh[a]
    if letters is None:
        Z=draw(W,len(B.P),rng)
        if face:
            for i,j in B.pairs: Z[j]=face*Z[i]+np.sqrt(1-face**2)*Z[j]
    else:
        u,t=np.unique(letters,return_inverse=True); C=draw(W,len(u),rng); C-=C[t].mean(0); C*=np.sqrt(np.trace(W)/np.trace(C[t].T@C[t]/len(t))); Z=C[t]*mult
    D+=Z; Si=np.linalg.pinv(B.Sw,rcond=1e-3); P=[]
    for i,p in enumerate(B.P):
        a=F[B.st[i]]@(Si@D[i]); pr=np.exp(np.clip(a-a.max(),-50,0)); pr/=pr.sum(); w=list(rng.choice(pool[B.st[i]],B.n[i],p=pr)); L=[]
        for l in p["lines"]: L.append(w[:len(l)]); w=w[len(l):]
        P.append(dict(p,lines=L))
    return Book(P)
def latin(rng,m):
    s=open(os.path.join(R,"data/raw/medieval_books/latin_herbarium_egerton747.txt"),encoding="utf8").read().lower(); s=re.sub("[^a-z]","",s).replace("j","i").replace("v","u"); a=rng.integers(1000,len(s)-m-1000); return np.array(list(s[a:a+m]))
def recut(B,words):
    P=[];i=0
    for p in B.P:
        L=[]
        for l in p["lines"]: L.append(words[i:i+len(l)]); i+=len(l)
        P.append(dict(p,lines=L))
    return P if i<=len(words) else None
