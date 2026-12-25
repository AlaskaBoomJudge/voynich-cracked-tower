import sys,os,time; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
from common import *
import subprocess,tempfile
def cands(T,w,mn=40):
    c=np.bincount(w,minlength=len(T.V));D=defaultdict(Counter)
    for i,x in enumerate(T.V):
        if x:
            for q in x: D["sign "+q][i]+=1
            for k in {"starts "+x[0],"starts "+x[:2],"ends "+x[-1],"ends "+x[-2:],"word "+x}: D[k][i]=1
    seen=set();N=[];M=[]
    for k,v in D.items():
        a=np.zeros(len(T.V),np.int16)
        for i,n in v.items(): a[i]=n
        t=a@c
        # the same set of places under two names counts once
        key=(a*(c>0)).tobytes()
        if t>=mn and key not in seen: seen.add(key);N.append(k);M.append(a)
    return N,np.array(M).T
class Prog:
    def __init__(s,T,minw=10):
        s.T=T; s.names,s.X=cands(T,T.w0); c=(s.X[T.w0]).sum(0)
        pn=np.bincount(T.par); s.par=[np.where(T.par==p)[0] for p in range(len(pn)) if pn[p]>=minw]
        keep=np.concatenate(s.par); c=s.X[T.w0[keep]].sum(0); s.c=c
        F=len(c); i,j=np.meshgrid(np.arange(F),np.arange(F),indexing="ij")
        ok=(i!=j)&(c[i]>=40)&(c[j]>=40)&(c[i]<=1.25*c[j])&(c[j]<=1.25*c[i])
        s.i,s.j=i[ok],j[ok]; s.ns=T.sheet.max()+1; s.psh=np.array([T.sheet[p[0]] for p in s.par])
        s.flat=keep; s.st=np.r_[0,np.cumsum([len(p) for p in s.par])]
        rng=np.random.default_rng(5); s.sp=np.array([rng.permutation(s.ns)<s.ns//2 for _ in range(20)])
    def D(s,W):
        """W: draws x words. returns unmatched brackets, draws x sheets x pairs (match.cs)"""
        W=np.array(W)[:,s.flat].astype(np.int32); V,F=s.X.shape; here=os.path.dirname(os.path.abspath(__file__))
        d=tempfile.mkdtemp(); a,b=os.path.join(d,"in"),os.path.join(d,"out")
        with open(a,"wb") as f:
            for x in(np.array([len(W),W.shape[1],V,F,len(s.i),s.ns],np.int32),s.X.astype(np.int16),s.T.par[s.flat].astype(np.int32),s.T.sheet[s.flat].astype(np.int32),s.i.astype(np.int32),s.j.astype(np.int32),W): f.write(np.ascontiguousarray(x).tobytes())
        subprocess.run([os.path.join(here,"match.exe"),a,b],check=True)
        o=np.fromfile(b,np.int32).reshape(len(W),s.ns,len(s.i)).astype(np.int16); os.remove(a);os.remove(b);os.rmdir(d); return o
def groups(T):
    """A: line blocks inside paragraph; B: places across paragraphs of a sheet"""
    fl={};ll={}
    for l,p in zip(T.line,T.par): fl.setdefault(p,l); ll[p]=l
    a=np.array([fl[p] for p in T.par]);b=np.array([ll[p] for p in T.par]); top=T.line==a
    depth=np.where(top,0,1+np.minimum(2,(3*(T.line-a-1)/np.maximum(1,b-a)).astype(int)))
    role=np.where(T.first,0,np.where(T.last,1,2))
    g=T.sheet*100+depth*10+role; g[T.w0==0]=-1
    mid=defaultdict(list)
    idx=[np.where(T.line==l)[0] for l in range(T.line.max()+1)]
    for l,ix in enumerate(idx):
        p=T.par[ix[0]]
        if fl[p]<l<ll[p]: mid[p].append(l)
    return g,idx,fl,ll,[v for v in mid.values() if len(v)>1]
def draws(T,S,w,rng,K):
    g,idx,fl,ll,mid=groups(T); NL=len(idx); A=[];B=[]; wa=w.copy(); wb=T.w0.copy(); T.sweep(wb,g,rng,300)
    for _ in range(K):
        T.sweep(wa,T.gline,rng,20); o=np.arange(NL)
        for v in mid: o[v]=rng.permutation(v)
        A.append(wa[np.concatenate([idx[l] for l in o])])
        T.sweep(wb,g,rng,30); B.append(wb.copy())
    return S.D(A),S.D(B)
def score(S,O,A,B):
    """honest search. O: list of data sets (sheets x pairs). returns score per data set, best pair on everything"""
    h=[]
    for m in S.sp: h+= [m,~m]
    res=np.zeros((len(O),len(h)))
    f=lambda q,m: q[:,m].sum(1).astype(np.float32)
    def zz(o,a,b): return np.minimum((a.mean(0)-o)/(a.std(0)+.5),(b.mean(0)-o)/(b.std(0)+.5))
    Z=[]
    for m in h: Z.append(zz(f(O,m),f(A,m),f(B,m)))
    for k in range(0,len(h),2):
        for x,y in((k,k+1),(k+1,k)):
            t=Z[x].argmax(1); res[:,x]=Z[y][np.arange(len(O)),t]
    al=np.ones(S.ns,bool); z=zz(f(O[:1],al),f(A,al),f(B,al))[0]
    return res.mean(1),z
def test(name,lines,K=99,seed=1,log=None,top=3):
    t0=time.time();rng=np.random.default_rng(seed);T=Text(lines);w=T.fit(rng,40);S=Prog(T);T.sweep(w,T.gline,rng,60)
    A,B=draws(T,S,w,rng,K); O=S.D(T.w0[None]); r,z=score(S,np.concatenate([O,A,B]),A,B)
    pa=(1+(r[1:K+1]>=r[0]).sum())/(K+1);pb=(1+(r[K+1:]>=r[0]).sum())/(K+1)
    un=O[0].sum(0)/(S.c[S.i]+S.c[S.j]); ea=A.sum(1).mean(0)/(S.c[S.i]+S.c[S.j]); eb=B.sum(1).mean(0)/(S.c[S.i]+S.c[S.j]); b=np.argsort(-z)[:top]
    m=un.argmin()
    t=f"{name:42s} {T.N:6d} words {len(S.par):4d} par {S.ns:3d} sheets {len(S.i):5d} pairs | held-out z {r[0]:+6.2f}, p A {pa:.4f} B {pb:.4f} | best: "+"; ".join(f"({S.names[S.i[q]]} , {S.names[S.j[q]]}) z {z[q]:+.1f} unmatched {un[q]:.2f} chance {ea[q]:.2f}/{eb[q]:.2f}" for q in b)+f" | least unmatched ({S.names[S.i[m]]} , {S.names[S.j[m]]}) {un[m]:.2f} | {time.time()-t0:.0f}s"
    print(t,flush=True)
    if log: open(log,"a",encoding="utf8").write(t+"\n")
    return r[0],max(pa,pb)
