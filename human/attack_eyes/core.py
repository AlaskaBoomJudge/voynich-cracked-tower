"""Own recount of the line-above curves. Written without using human/measure.py's field/stat code."""
import os,sys,json,gzip,difflib,random; os.environ.setdefault("OMP_NUM_THREADS","1"); sys.path[:0]=["battle/round2","battle","human","pen","copying","src"]
import numpy as np, base
if os.environ.get("ATT_READ")=="IT2a": base.LINES=base.T.format(base.T.load(base.ROOT/"replication/IT2a-n.txt"))
from base import sheets
ROOT=base.ROOT; GR=("home","stars","bath")
BOX=json.loads(gzip.decompress((ROOT/"interruptions/boxes.json.gz").read_bytes()))
bad=lambda w:any(u[0] in "{@*?" for u in w)
def signx(L): 
    o=[]
    for _,l in L:
        n=np.array([len(w) for w in l],float); o.append(np.cumsum(n+1)-1-n/2)
    return o
def realx(p):
    """ink centers per word (nan if not matched), in units of the page's mean width of one sign plus its share of space; None if no boxes"""
    b=BOX.get(p["name"])
    if not b: return None
    t=["".join(w) for _,l in p["lines"] for w in l]; m=difflib.SequenceMatcher(None,t,[q[0] for q in b],autojunk=False); x=np.full(len(t),np.nan); y=x.copy()
    for i,j,n in m.get_matching_blocks():
        if n>=2:
            for k in range(n): x[i+k]=b[j+k][1]+b[j+k][3]/2; y[i+k]=b[j+k][2]
    o=[];c=0; sx=signx(p["lines"]); X=[];r=[]
    for (_,l),s in zip(p["lines"],sx):
        v=x[c:c+len(l)].copy(); yy=y[c:c+len(l)]; c+=len(l)
        if np.isfinite(yy).any(): v[np.abs(yy-np.nanmedian(yy))>25]=np.nan
        o.append(v); d=np.diff(v)/np.diff(s) if len(l)>1 else np.array([]); r+=list(d[np.isfinite(d)&(d>0)])
    if not r: return None
    u=np.median(r); return [v/u for v in o]
def sim(W,kind):
    if kind=="pairs":
        ix={};R=[]
        for i,w in enumerate(W):
            q=("#",)+w+("#",); R+=[(i,ix.setdefault(z,len(ix))) for z in zip(q,q[1:])]
        M=np.zeros((len(W),len(ix))); np.add.at(M,tuple(np.array(R).T),1); M/=np.linalg.norm(M,axis=1)[:,None]; return M@M.T
    from functools import lru_cache
    U=sorted(set(W)); k={u:i for i,u in enumerate(U)}; j=np.array([k[w] for w in W]); D=np.eye(len(U))
    if kind=="same": return D[j][:,j]
    def lev(a,b):
        p=list(range(len(b)+1))
        for i,x in enumerate(a,1):
            q=[i]
            for n,y in enumerate(b,1): q.append(min(q[-1]+1,p[n]+1,p[n-1]+(x!=y)))
            p=q
        return p[-1]
    for a in range(len(U)):
        for b in range(a):
            if kind=="near": v=float(abs(len(U[a])-len(U[b]))<=1 and lev(U[a],U[b])<=1)
            else: v=1-lev(U[a],U[b])/max(len(U[a]),len(U[b]))
            D[a,b]=D[b,a]=v
    return D[j][:,j]
# masks of the sideways offset (below minus above)
def masks(d,c=0): e=d-c; return np.array([abs(e)<=4,(e<=-10)&(e>=-30),(e>=10)&(e<=30),(d<=-5)&(d>=-30),(d>=5)&(d<=30),abs(d)<=30])
EDG=np.arange(-32,33,4.)
def page(p,X=None,kind="pairs",shift=None,edges=True):
    """-> S[down 0..9 , mask , (sum,count)], H fine curve, par[(down, same paragraph?)]"""
    L=p["lines"]; X=X or signx(L); w=[];x=[];li=[];pa=[];k=0
    for i,(ps,l) in enumerate(L):
        k+=ps
        if ps: continue
        for j in range(1,len(l)-1):
            if len(l[j])>1 and not bad(l[j]) and np.isfinite(X[i][j]): w.append(l[j]);x.append(X[i][j]);li.append(i);pa.append(k)
    if len(w)<30 or len(L)<6: return None
    C=sim(w,kind); x=np.array(x);li=np.array(li);pa=np.array(pa); dl=li[None]-li[:,None]; F=abs(dl)>=4; n=F.sum(1)
    if (n==0).all(): return None
    m=np.where(n>0,(C*F).sum(1)/np.maximum(n,1),np.nan); V=C-m[:,None]-m[None]+C[F].mean(); a,b=np.where((dl>0)&(dl<10)); v=V[a,b]; ok=np.isfinite(v); a,b,v=a[ok],b[ok],v[ok]; D=dl[a,b]; d=x[b]-x[a]
    S=np.zeros((10,6,2)); M=masks(d)
    for q in range(1,10):
        z=M&(D==q); S[q]=np.c_[(z*v).sum(1),z.sum(1)]
    H=np.zeros((10,len(EDG)-1,2)); hb=np.digitize(d,EDG)-1; g=(hb>=0)&(hb<len(EDG)-1); np.add.at(H,(D[g],hb[g]),np.c_[v[g],np.ones(g.sum())])
    Q=np.zeros((10,2,2)); g=abs(d)<=30; np.add.at(Q,(D[g],(pa[a]==pa[b])[g].astype(int)),np.c_[v[g],np.ones(g.sum())]); return S,H,Q
def stat(S,down=(1,),far=(5,6,7,8,9)):
    """S [...,10,6,2] already summed over pages -> peak, slope, level x100"""
    def s(T): r=T[...,0]/T[...,1]; return np.stack([r[...,0]-(r[...,1]+r[...,2])/2,r[...,3]-r[...,4],r[...,5]],-1)
    a=s(S[...,list(down),:,:].sum(-3)); return 100*(a-(s(S[...,list(far),:,:].sum(-3)) if far else 0))
def boot(S,n=1000,cl=None,**k):
    S=np.array(S); r=np.random.default_rng(3); cl=np.arange(len(S)) if cl is None else np.unique(cl,return_inverse=True)[1]; G=np.zeros((cl.max()+1,)+S.shape[1:]); np.add.at(G,cl,S)
    b=np.array([stat(G[r.integers(0,len(G),len(G))].sum(0),**k) for _ in range(n)]); return stat(S.sum(0),**k),np.nanpercentile(b,[2.5,97.5],0),np.nanstd(b,0)
def show(n,S,**k): v,q,s=boot(S,**k); print(f"{n:42s}","  ".join(f"{t} {v[i]:+.2f} [{q[0][i]:+.2f},{q[1][i]:+.2f}]" for i,t in enumerate(("peak","slope","level"))),len(S),"pages",flush=True); return v
def book(g): return [(p,(g,i)) for i,b in enumerate(sheets(g)) for p in b["pages"]]
