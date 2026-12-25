import re,sys,os,glob,numpy as np
from collections import Counter,defaultdict
from scipy.optimize import nnls
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(H,"..","..")
FN={"ZL":R+"/data/raw/zl/ZL3b-n.txt","IT":R+"/replication/IT2a-n.txt"}
def join(w): return w.replace("cth","T").replace("ckh","K").replace("cph","P").replace("cfh","F").replace("ch","C").replace("sh","S")
def parts(w):
    n=len(w)
    if n==1: return w,"",w
    if n==2: return w[0],"",w[1]
    k=2 if n>=6 else 1
    return w[:k],w[k:-k],w[-k:]
def clean(t):
    t=re.sub(r"<->",".",t); t=re.sub(r"<[^>]*>","",t); t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t); t=re.sub(r"@\d+;","?",t); t=re.sub(r"[{}'!]","",t)
    return [join(x) for x in re.split(r"[.,\s]+",t) if x]
def load(ed):
    """pages: name, meta, items (type, words, top, end)"""
    zl=open(FN["ZL"],encoding="utf8",errors="replace").read()
    meta={m[1]:dict(re.findall(r"\$(\w)=(\S)",m[2])) for m in re.finditer(r"(?m)^<(f[^.>,\s]+)>\s*<!([^>]*)>",zl)}
    out=[];cur=None
    for l in open(FN[ed],encoding="utf8",errors="replace"):
        m=re.match(r"<(f[^.>,\s]+)>",l)
        if m: cur=dict(n=m[1],m=meta.get(m[1],{}),it=[]); out.append(cur); continue
        m=re.match(r"<f[^>]*?,[^A-Za-z]*([A-Z]\w?)[^>]*>\s*(.*)",l)
        if m and cur: 
            w=clean(m[2])
            if w: cur["it"].append((m[1],w,"<%>" in m[2],"<$>" in m[2]))
    return out
SEC=[]
def feats(units,d=20):
    """units: list of word lists -> whitened unit means X (n x d), N, word-level features"""
    c=[Counter(),Counter(),Counter()]
    allw=Counter(w for u in units for w in u)
    for w,k in allw.items():
        for j,p in enumerate(parts(w)): c[j][p]+=k
    ix={}
    for j in range(3):
        for p,_ in c[j].most_common(20): ix[j,p]=len(ix)
    V=list(allw); vi={w:i for i,w in enumerate(V)}; G=np.zeros((len(V),len(ix)))
    for i,w in enumerate(V):
        for j,p in enumerate(parts(w)):
            if (j,p) in ix: G[i,ix[j,p]]=1
    b=np.array([allw[w] for w in V],float); b/=b.sum(); G-=b@G; s=np.sqrt(b@G**2); G=G[:,s>.03]/s[s>.03]
    e,U=np.linalg.eigh((G*b[:,None]).T@G); U=U[:,::-1][:,:d]; e=e[::-1][:d]; ok=e>1e-6; Y=G@U[:,ok]/np.sqrt(e[ok])
    if Y.shape[1]<d: Y=np.pad(Y,((0,0),(0,d-Y.shape[1])))
    SEC.clear(); X=np.zeros((len(units),d)); Xa=X.copy(); Xb=X.copy(); N=np.array([len(u) for u in units])
    for i,u in enumerate(units):
        y=Y[[vi[w] for w in u]]; SEC.append((y-y.mean(0)).T@(y-y.mean(0))); X[i]=y.mean(0); Xa[i]=y[::2].mean(0); Xb[i]=y[1::2].mean(0)
    return X,Xa,Xb,N,(V,b,Y)
class Design:
    """groups g (centred), pools s (pairs only inside a pool), nuis: list of n x n kernels, looks: list of (name, pool or None, n x n kernel)"""
    def __init__(s,g,pool,nuis,looks,N):
        s.n=len(g); s.g=np.array(g); s.pool=np.array(pool); s.N=np.array(N,float); s.nuis=nuis; i,j=np.triu_indices(s.n,1); k=s.pool[i]==s.pool[j]; s.i,s.j=i[k],j[k]; s.w=s.N/(s.N+100); W=s.w[s.i]*s.w[s.j]; s.W=W
        s.ps=sorted(set(pool)); s.pm={p:s.pool[s.i]==p for p in s.ps}; s.F=np.array([K[s.i,s.j] for K in nuis]).T
        s.names=[]; C=[]
        for nm,p,K in looks:
            c=K[s.i,s.j].astype(float)
            z=np.zeros(len(c))
            for q in (s.ps if p is None else [p]):
                m=s.pm[q]; A=np.c_[np.ones(m.sum()),s.F[m]]; sw=np.sqrt(W[m]); co=np.linalg.lstsq(A*sw[:,None],c[m]*sw,rcond=None)[0]; z[m]=W[m]*(c[m]-A@co)
            v=np.sqrt((z**2/W).sum())
            if v<1e-6 : continue
            C.append(z/v); s.names.append(nm)
        s.C=np.array(C); s.gs=[np.flatnonzero(s.g==x) for x in sorted(set(g))]
    def cen(s,X):
        X=X.copy()
        for q in s.gs: w=s.N[q]; X[...,q,:]-=np.einsum("i,...ij->...j",w,X[...,q,:])[...,None,:]/w.sum()
        return X
    def P(s,X): return np.einsum("...ij,...ij->...i",X[...,s.i,:],X[...,s.j,:])
    def fit(s,X,Xa,Xb):
        """level strengths per pool, and the directions in which units differ"""
        X=s.cen(X); a=s.cen(Xa); b=s.cen(Xb); p=s.P(X); th={}; s.Mp={}; s.Np={}; sec=np.array(SEC)
        for q in s.ps:
            u=s.pool==q; M=(a[u]*s.w[u][:,None]).T@b[u]; M=(M+M.T)/2; e,U=np.linalg.eigh(M); e=np.clip(e+min(0,e[0]),0,None)+1e-9*max(e.max(),1e-9)+1e-12; s.Mp[q]=U*np.sqrt(e/e.sum()); c=sec[u].sum(0)/max(1,(s.N[u]-1).sum()); s.Np[q]=np.linalg.cholesky(c+1e-9*np.eye(len(c)))
            m=s.pm[q]; sw=np.sqrt(s.W[m]); A=np.c_[np.ones(m.sum()),-np.ones(m.sum()),s.F[m]]; co=nnls(A*sw[:,None],p[m]*sw)[0][2:]; u=s.pool==q; nn=s.w[u]; same=((a[u]*b[u]).sum(1)*nn).sum()/nn.sum(); th[q]=np.r_[co,max(0,same-co.sum())]
        s.th=th; return p@s.C.T
    def null(s,rng,B=1000):
        d=s.Mp[s.ps[0]].shape[0]; Q=[]
        for q in s.ps:
            u=np.flatnonzero(s.pool==q); K=sum(t*k[np.ix_(u,u)] for t,k in zip(s.th[q],s.nuis))+(s.th[q][-1]+1e-9)*np.eye(len(u)); e,U=np.linalg.eigh((K+K.T)/2); Q.append((u,U*np.sqrt(np.clip(e,0,None)),s.Mp[q].T,s.Np[q].T))
        out=[]
        for k in range(0,B,100):
            X=np.empty((100,s.n,d))
            for u,L,M,Nz in Q: X[:,u]=np.matmul(np.matmul(L,rng.standard_normal((100,len(u),d))),M)+np.matmul(rng.standard_normal((100,len(u),d)),Nz)/np.sqrt(s.N[u])[None,:,None]
            out.append(s.P(s.cen(X))@s.C.T)
        return np.concatenate(out)
    def test(s,units,rng,B=1000,post=None):
        X,Xa,Xb,N,_=feats(units); t=s.fit(X,Xa,Xb); O=s.null(rng,B); 
        if post: t=post(t[None])[0]; O=post(O)
        mu,sd=O.mean(0),O.std(0); z=(t-mu)/sd; Zm=((O-mu)/sd).max(1); return ((Zm>=z.max()).sum()+1)/(B+1),z,((O>=t).sum(0)+1)/(B+1)
eq=lambda a:(np.array(a)[:,None]==np.array(a)[None]).astype(float)
def lag(p): p=np.array(p,float); return np.abs(p[:,None]-p[None])
# ---- made-up texts: words drawn from a stock (tilted by settings u) ----
def stock(units,g):
    """real word stock of each group, with 8 directions for tilting"""
    _,_,_,_,(V,b,Y)=feats(units); vi={w:i for i,w in enumerate(V)}; Y=Y[:,:8]; S={}
    for x in set(g):
        c=np.full(len(V),1e-9)
        for u,h in zip(units,g):
            if h==x:
                for w in u: c[vi[w]]+=1
        S[x]=c/c.sum()
    return np.array(V,object),Y,S
def draw(rng,st,g,N,u):
    V,Y,S=st; out=[]
    for i,n in enumerate(N): p=S[g[i]]*np.exp(np.clip(Y@u[i],-6,6)); p/=p.sum(); out.append([V[k] for k in rng.choice(len(V),int(n),p=p)])
    return out
def pour(src,N,rng):
    t=int(sum(N)); a=rng.integers(0,max(1,len(src)-t)); o=[]
    for n in N: o.append(src[a:a+n]); a+=n
    return o
def chain(units,rng,n):
    c=defaultdict(Counter)
    for u in units:
        for w in u:
            x="^^"+w+"$"
            for k in range(2,len(x)): c[x[k-2:k]][x[k]]+=1
    T={k:(list(v),np.array(list(v.values()))/sum(v.values())) for k,v in c.items()}; o=[]
    while len(o)<n:
        s="^^"
        while s[-1]!="$" and len(s)<16: a,p=T[s[-2:]]; s+=a[rng.choice(len(a),p=p)]
        o.append(s[2:].rstrip("$") or "o")
    return o
def books():
    B={}
    for f in ("latin_herbarium_egerton747","castilian_macer_herbolario_ms","italianmed_aldobrandino_libro_cura_malattie","castilian_lapidario_alfonso_x","castilian_medicina_tratados_menores","latin_platearius_practica","italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento","castilian_picatrix","latin_michael_scot_liber_introductorius","castilian_libros_saber_astronomia"):
        w=re.findall(r"[^\W\d_]+",open(R+f"/data/raw/medieval_books/{f}.txt",encoding="utf8",errors="replace").read().lower()); B[f]=w
    C={f"copy{i}":[join(w) for w in re.findall(r"[a-z]+",open(R+f"/data/raw/rt2026/data__controls__selfcitation__selfcite_seed{i}.txt",encoding="utf8",errors="replace").read())] for i in(1,2,3)}
    for i in(1,2): C[f"copy{i+3}"]=[join(w) for w in open(R+f"/recut/texts/selfcopy_{i}.txt",encoding="utf8").read().split()]
    return B,C
