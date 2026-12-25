from crf import *
def simof(words):
    n=len(words[0]); return np.array([[[like(a,b) for b in w] for a in w] for w in words])
def gapsum(K,per,gaps):
    """K (N,n,n), per (N,M,n) -> per gap (N,M) sum of like minus line mean"""
    N,n=K.shape[:2]; mu=(K.sum((1,2))-n)/(n*(n-1)); ix=np.arange(N)[:,None,None]; o=[]
    for g in gaps:
        o.append((K[ix,per[...,:n-g],per[...,g:]]-mu[:,None,None]).sum(-1) if n>g else np.zeros(per.shape[:2]))
    return np.array(o)
GAPS=(1,2,3,4,5)
def score(parts):
    """parts: list of (words,pages,per). returns page -> [gap][real sum, model mean, n], and pooled per-sample values"""
    pg={}; tot=0; cnt=np.zeros(len(GAPS))
    for w,p,per in parts:
        K=simof(w); n=K.shape[1]; r=gapsum(K,np.arange(n)[None,None].repeat(len(w),0),GAPS)[...,0]; s=gapsum(K,per,GAPS); tot=tot+s.sum(1)
        c=np.array([max(0,n-g) for g in GAPS]); cnt+=c*len(w)
        for q in range(len(w)): v=pg.setdefault(p[q],np.zeros((len(GAPS),3))); v[:,0]+=r[:,q]; v[:,1]+=s[:,q].mean(1); v[:,2]+=c
    return pg,100*tot/cnt[:,None]
def report(name,parts,reps=4000,quiet=False):
    pg,sm=score(parts); A=np.array(list(pg.values())); o=100*A.sum(0)/A[...,2:].sum(0); W=np.random.default_rng(1).multinomial(len(A),[1/len(A)]*len(A),size=reps); B=100*np.tensordot(W,A[...,:2],1)/np.tensordot(W,A[...,2:],1); re_=o[:,0]-o[:,1]; Br=B[...,0]-B[...,1]
    if not quiet:
        print(name); print("   real      "+"  ".join(f"{g}: {o[i,0]:+.2f}               " for i,g in enumerate(GAPS)))
        print("   model     "+"  ".join(f"{g}: {o[i,1]:+.2f} ± {sm[i].std():.2f}        " for i,g in enumerate(GAPS)))
        print("   real-model"+"  ".join(f"{g}: {fmt(re_[i],Br[:,i])}" for i,g in enumerate(GAPS)))
        f=Br[:,1]/B[:,1,0]; print(f"   unexplained share of 2-apart: {re_[1]/o[1,0]:.2f} [{np.quantile(f,.025):.2f},{np.quantile(f,.975):.2f}]   z vs model draws {re_[1]/sm[1].std():.1f}",flush=True)
    return o,re_,Br,B,sm
CL=dict(right=lambda w:units(w)[-2:],left=lambda w:units(w)[:2],fl=lambda w:units(w)[:1]+units(w)[-1:],f1=lambda w:units(w)[0],l1=lambda w:units(w)[-1])
KIND=["qo","ch","o","d","aiin","s","y","l","r"]
def kind(w):
    if w[:1]=="q": return 0
    if w[:2] in("ch","sh"): return 1
    if w[:1]=="o": return 2
    if w[:1]=="d": return 3
    if w[:1]=="a": return 4
    if w[:1]=="s": return 5
    if w[:1]=="y": return 6
    if w[:1] in "lr": return 7
    return 8
CL["kind"]=kind
def mi(parts,A,B,gap,m=None):
    """info between A(x_i), B(x_{i+gap}); m None -> real, else sample number m"""
    J=Counter()
    a,b=np.concatenate([q[0] for q in _seq(parts,A,m,gap)]),np.concatenate([q[1] for q in _seq(parts,B,m,gap)])
    k=a.astype(np.int64)*10000+b; _,j=np.unique(k,return_counts=True); _,ca=np.unique(a,return_counts=True); _,cb=np.unique(b,return_counts=True); n=len(a); H=lambda c:-(c/n*np.log2(c/n)).sum(); return H(ca)+H(cb)-H(j)
_ids={}
def cidarr(w,f):
    k=(id(w),f)
    if k not in _ids:
        t=_ids.setdefault(f,{}); _ids[k]=np.array([[t.setdefault(CL[f](x),len(t)) for x in l] for l in w])
    return _ids[k]
def _seq(parts,f,m,gap):
    for w,p,per in parts:
        c=cidarr(w,f)
        if m is not None: c=np.take_along_axis(c,per[:,m],1)
        if c.shape[1]>gap: yield c[:,:-gap].ravel(),c[:,gap:].ravel()
def trip(parts,f,m):
    o=[]
    for w,p,per in parts:
        c=cidarr(w,f)
        if m is not None: c=np.take_along_axis(c,per[:,m],1)
        if c.shape[1]>2: o.append(np.stack([c[:,:-2].ravel(),c[:,1:-1].ravel(),c[:,2:].ravel()],1))
    return np.concatenate(o)
def cmi(T,mid=None):
    n=len(T); H=lambda X:(lambda c:-(c/n*np.log2(c/n)).sum())(np.unique(X,return_counts=True)[1]); a,b,c=T.T.astype(np.int64); return H(a*10000+b)+H(b*10000+c)-H(b)-H((a*10000+b)*10000+c)
def infos(parts,M=40):
    print("   neighbour info real / model: "+"; ".join(f"{A}-{B} {mi(parts,A,B,1):.3f} / {np.mean([mi(parts,A,B,1,m) for m in range(20)]):.3f}±{np.std([mi(parts,A,B,1,m) for m in range(20)]):.3f}" for A,B in (("right","left"),("fl","fl"),("kind","kind"),("l1","f1"))))
    for f in ("kind","f1","l1","fl"):
        r=cmi(trip(parts,f,None)); s=[cmi(trip(parts,f,m)) for m in range(M)]; r2=mi(parts,f,f,2); s2=[mi(parts,f,f,2,m) for m in range(M)]
        print(f"   {f:5s} I(two back ; word | between): real {r:.4f}  model {np.mean(s):.4f} ± {np.std(s):.4f} (max {max(s):.4f}) z {(r-np.mean(s))/np.std(s):+.1f}    I(two back; word): real {r2:.4f} model {np.mean(s2):.4f} ± {np.std(s2):.4f} z {(r2-np.mean(s2))/np.std(s2):+.1f}",flush=True)
def crossfit(S,lam,M=100,K=5,scales=(1.,),mk_=None,it=80,seed=0,only=None,insample=False,evalmax=12):
    """list over scales of parts"""
    out={s:[] for s in scales}; rng=np.random.default_rng(seed); ths=[]
    for k in range(K) if not insample else [None]:
        tr=[s for s in S if s.leaf%K!=k] if k is not None else S; te=[s for s in S if s.leaf%K==k] if k is not None else S
        m=Model(tr,8,**(mk_ or {})); th=fit(m,m.groups,lam,it) if lam is not None else np.zeros(m.np); ge=m.prep(te,evalmax); ths.append(th)
        for sc in scales:
            for g in ge: out[sc].append((g.words,[s.page for s,_,_ in g.src],sample(m,g,th,M,rng,sc)))
    return out
