import os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ.setdefault(k,"1")
import json,re,zipfile,glob,numpy as np, scipy.sparse as sp
from collections import Counter,defaultdict
D=os.path.dirname(os.path.abspath(__file__))
sg=lambda x:1/(1+np.exp(-np.clip(x,-30,30)))
# ---------- texts: list of (page, sheet, scribe, style, kind, [(words,top,end)])
J=json.load(open("tinyai/zl.json",encoding="utf8")); META=J["meta"]
def dress(PG): return [(n,str(META[n].get("Q"))+str(META[n].get("B")),str(META[n].get("H")),str(META[n].get("L")),str(META[n].get("I")),[tuple(l) for l in L]) for n,L in PG]
def pour(w):
    it=iter(w); return dress([[n,[([next(it) for _ in l],t,e) for l,t,e in L]] for n,L in J["PG"]])
def it2a():
    import sys; sys.path.insert(0,"choice"); os.environ["X"]="1"
    from base import clean,join
    out=[];cur=None
    for l in open("replication/IT2a-n.txt",encoding="utf8",errors="replace"):
        m=re.match(r"<(f[^.>,\s]+)>",l)
        if m: cur=(m[1],[]); out.append(cur); prev=True; continue
        m=re.match(r"<(f[^>,]*?),[@+*=&~/!]*(P\w*)[^>]*>\s*(.*)",l)
        if not m or cur is None: continue
        t=m[3]; top="<%>" in t or prev; end="<$>" in t; prev=end
        q=[join(x) for x in re.split(r"[.,\s|]+",clean(t)) if x]
        if q: cur[1].append((q,top,end))
    return dress([p for p in out if p[0] in META and sum(len(l[0]) for l in p[1])>=30])
def words(f,skip=1500,mod=True):
    t=open("data/raw/medieval_books/"+f,encoding="utf8",errors="replace").read()[skip:].lower()
    if mod: t=t.replace("j","i").replace("v","u")
    return re.findall(r"[^\W\d_]+",t)
def ms(pages): # real manuscripts with own pages; 4 pages = a "sheet"
    o=[]
    for i,(n,L) in enumerate(pages):
        L=[re.findall(r"[^\W\d_]+",re.sub(r"[\u0300-\u036f\u1dc0-\u1dff]","",l)) for l in L]; L=[l for l in L if l]
        if len(L)>5: o.append((n,str(i//4),"1","A","T",[(l,j==0,j==len(L)-1) for j,l in enumerate(L)]))
    return o
def uni(s): return [re.sub(r"&\w+;"," ",x) for x in re.findall(r"<TextLine.*?</TextLine>",s,re.S) for x in re.findall(r"<Unicode>([^<]*)</Unicode>",x)[-1:]]
def eva(f):
    w=[x.replace("cth","T").replace("ckh","K").replace("cph","P").replace("cfh","F").replace("ch","C").replace("sh","S") for x in open("recut/texts/"+f+".txt",encoding="utf8").read().split()]; o=[];i=0
    for p in dress(J["PG"]):
        if i+sum(len(l[0]) for l in p[5])>len(w): break
        q=[]
        for l in p[5]: q.append((w[i:i+len(l[0])],l[1],l[2])); i+=len(l[0])
        o.append(p[:5]+(q,))
    return o
def text(n):
    if n in("selfcopy_1","seam_ZL_23_1"): return eva(n)
    P="data/raw/scribal/"
    if n=="ZL": return dress(J["PG"])
    if n=="IT": return it2a()
    if n=="latin": return dress(json.load(open("tinyai/latin.json",encoding="utf8"))["PG"])
    if n=="bacon": return pour(words("latin_bacon_secretum_secretorum.txt"))
    if n=="chirino": return pour(words("castilian_chirino_espejo_menor_dano_medicina.txt",mod=False))
    if n=="naibbe":
        w=[x.replace("cth","T").replace("ckh","K").replace("cph","P").replace("cfh","F").replace("ch","C").replace("sh","S") for x in open("recut/texts/naibbe.txt",encoding="utf8").read().split()]
        o=[];i=0
        for p in dress(J["PG"]):
            k=sum(len(l[0]) for l in p[5])
            if i+k>len(w): break
            q=[]
            for l in p[5]: q.append((w[i:i+len(l[0])],l[1],l[2])); i+=len(l[0])
            o.append(p[:5]+(q,))
        return o
    if n=="frederick":
        d={}
        for z in "ab":
            Z=zipfile.ZipFile(P+f"frederick463/{z}.zip")
            for f in Z.namelist():
                if f.endswith(".xml") and "Oe_463" in f and not os.path.basename(f).startswith("."): d.setdefault(os.path.basename(f),uni(Z.read(f).decode("utf8")))
        return ms(sorted(d.items()))
    if n=="salamanca":
        fs=[f for f in glob.glob(P+"salamanca2709/*.xml") if "normalized" not in f]
        return ms([(os.path.basename(f),re.findall(r'<String CONTENT="([^"]*)"',open(f,encoding="utf8").read())) for f in sorted(fs,key=lambda f:[int(x) for x in re.findall(r"\d+",os.path.basename(f))])])
    if n=="vienna":
        s=open(P+"vienna2875/cod2875.xml",encoding="utf8").read(); a=[re.sub(r"<[^>]*>","",x) for x in re.split(r"<(?:pb|cb)\b[^>]*>",s)]
        return ms([(str(i),re.split(r"\n",x)) for i,x in enumerate(a)])
def sub(T,f): return [p for p in T if f(p)]
def counts(T): return Counter(c for p in T for l in p[5] for w in l[0] for c in w)
# ---------- uses of a pair
class Uses:
    """all uses of signs in set A (y=0) or B (y=1); picky(page tuple,line)->bool may restrict; keep: random thinning to (na,nb)"""
    def __init__(s,T,A,B,want=None,rng=None):
        A=set(A);B=set(B);AB=A|B; rows=[];fr=[];y=[];wd=[]
        for pi,p in enumerate(T):
            for li,(ws,top,end) in enumerate(p[5]):
                for wi,w in enumerate(ws):
                    if not AB&set(w): continue
                    m="".join("*" if c in AB else c for c in w); n=len(ws)
                    lp="0" if wi==0 else "1" if wi==1 else "e" if wi==n-1 else "d" if wi==n-2 else "m"
                    for i,c in enumerate(w):
                        if c not in AB: continue
                        pr=m[i-1] if i else "^"+(ws[wi-1][-1] if wi else "|"); nx=m[i+1] if i+1<len(w) else "$"+(ws[wi+1][0] if wi+1<n else "|")
                        rows.append((pr,nx,min(i,3),min(len(w)-1-i,3),lp,top,end,(top,wi==0),p[2],p[3],p[4],pi,p[1])); fr.append(m[:i]+"_"+m[i+1:]); y.append(c in B)
        y=np.array(y,int)
        if want is not None:
            k=np.zeros(len(y),bool)
            for v,t in zip((0,1),want):
                q=np.where(y==v)[0]; k[rng.permutation(q)[:t]]=True
            ix=np.where(k)[0]
        else: ix=np.arange(len(y))
        s.y=y[ix]; s.rows=[rows[i] for i in ix]; s.frs=[fr[i] for i in ix]; s.prep()
    def prep(s):
        s.n=len(s.y); s.fr=np.unique(s.frs,return_inverse=True)[1]; s.page=np.array([r[11] for r in s.rows]); u,s.sheet=np.unique([r[12] for r in s.rows],return_inverse=True)
        r=np.random.default_rng(1); s.fold=(r.permutation(len(u))%8)[s.sheet]; s.X={}
    def design(s,strict=False,skip=()):
        k=(strict,tuple(skip))
        if k in s.X: return s.X[k]
        cols=[]
        L=[j for j in range(11) if j not in skip]
        f=[[r[j] for r in s.rows] for j in L]+([[r[0]+r[1] for r in s.rows]] if strict else [])
        for v in f:
            c=Counter(v); u={a:i for i,a in enumerate(a for a,b in c.items() if b>=8)}
            if len(u)<2: continue
            z=[(i,u[a]) for i,a in enumerate(v) if a in u]; i,jj=zip(*z); cols.append(sp.csr_matrix((np.ones(len(i)),(i,jj)),(s.n,len(u))))
        s.X[k]=sp.hstack([sp.csr_matrix(np.ones((s.n,1)))]+cols).tocsr(); return s.X[k]
    def with_y(s,y):
        import copy; o=copy.copy(s); o.y=np.asarray(y,int); return o
def fit(X,y,lam=1.,it=12):
    b=np.zeros(X.shape[1]); R=np.full(X.shape[1],lam); R[0]=1e-3; m=np.clip(y.mean(),.01,.99); b[0]=np.log(m/(1-m)); XT=X.T.tocsr()
    for _ in range(it):
        p=sg(X@b); g=XT@(y-p)-R*b; H=(XT@X.multiply((p*(1-p))[:,None]).tocsr()).toarray()+np.diag(R); d=np.linalg.solve(H,g); st=min(1,4/np.abs(d).max()); b+=st*d
        if np.abs(d).max()<1e-3: break
    return b
TAUS=(.1,.25,.5,.75,1,1.5,2,3,5)
def frame_fit(eta,y,f,nf):
    """best spread tau (Laplace marginal likelihood) and shrunk frame numbers"""
    best=None; u=np.zeros(nf); seen=np.bincount(f,minlength=nf)>0; ll0=-np.logaddexp(0,np.where(y==1,-eta,eta)).sum(); best=(ll0,0.,np.zeros(nf))
    for t in TAUS:
        for _ in range(25):
            p=sg(eta+u[f]); g=np.bincount(f,y-p,nf)-u/t**2; h=np.bincount(f,p*(1-p),nf)+1/t**2; d=np.clip(g/h,-1.5,1.5); u=u+d
            if np.abs(d).max()<1e-3: break
        e=eta+u[f]; h=np.bincount(f,sg(e)*(1-sg(e)),nf)+1/t**2
        L=-np.logaddexp(0,np.where(y==1,-e,e)).sum()-(u**2).sum()/2/t**2-.5*np.log(h[seen]*t**2).sum()
        if L>best[0]: best=(L,t,u.copy())
    return best
def score(U,strict=False,skip=(),page=True,full=False):
    y=U.y; n=U.n; pi=y.mean(); X=U.design(strict,skip)
    if page:
        c=np.bincount(U.page,minlength=U.page.max()+1)[U.page]-1; a=np.bincount(U.page,y,U.page.max()+1)[U.page]-y; z=np.log((a+3*pi)/(c-a+3*(1-pi)))-np.log(pi/(1-pi)); X=sp.hstack([X,sp.csr_matrix(z[:,None])]).tocsr()
    eta=np.zeros(n)
    for k in range(8):
        te=U.fold==k
        if te.any(): eta[te]=X[te]@fit(X[~te],y[~te])
    eta=np.clip(eta,-6,6); nf=U.fr.max()+1; lb=np.logaddexp(0,np.where(y==1,-eta,eta))/np.log(2); lf=lb.copy(); seen=np.zeros(n,int); ts=[]
    for k in range(8):
        te=U.fold==k
        if not te.any(): continue
        tr=~te; _,t,u=frame_fit(eta[tr],y[tr],U.fr[tr],nf); ts.append(t); e=eta[te]+u[U.fr[te]]; lf[te]=np.logaddexp(0,np.where(y[te]==1,-e,e))/np.log(2); seen[te]=np.bincount(U.fr[tr],minlength=nf)[U.fr[te]]
    ok=seen>=2; p=sg(eta); q=np.zeros(nf); q1=np.zeros(nf); np.add.at(q,U.fr,np.log(np.clip(1-p,1e-9,1))); np.add.at(q1,U.fr,np.log(np.clip(p,1e-9,1)))
    both=((np.bincount(U.fr,y,nf)>0)&(np.bincount(U.fr,1-y,nf)>0)).sum(); E=(1-np.exp(q)-np.exp(q1)).sum()
    o=dict(n0=int((y==0).sum()),n1=int(y.sum()),S=100*(lb[ok].sum()-lf[ok].sum())/max(lb[ok].sum(),1e-9),gain=(lb[ok]-lf[ok]).mean() if ok.any() else 0.,open=lb[ok].mean() if ok.any() else 0.,seen=ok.mean(),tau=float(np.mean(ts)),R=both/max(E,1e-9),both=int(both),E=E)
    if full: o["p"]=p; o["lb"]=lb; o["lf"]=lf; o["ok"]=ok
    return o
# ---------- planted twins
KINDS=("free","page","scribe","word end","line start","para top","neighbors","neighbor pair","mild habit","strong habit","all+mild habit")
def plant(U,kind,share,rng):
    n=U.n; r=U.rows; e=np.zeros(n)
    def lab(v,sd):
        u,i=np.unique(np.array([str(x) for x in v]),return_inverse=True); return rng.normal(0,sd,len(u))[i]
    if kind in("page","all+mild habit"): e+=lab(U.page,1.2)
    if kind=="scribe": e+=lab([a[8] for a in r],1.5)
    if kind in("word end","all+mild habit"): e+=np.array([5.*(a[3]==0) for a in r])*(1 if kind=="word end" else .3)
    if kind=="line start": e+=np.array([4.*(a[4]=="0" and a[2]==0) for a in r])
    if kind=="para top": e+=np.array([4.*bool(a[5]) for a in r])
    if kind in("neighbors","all+mild habit"): e+=lab([a[0] for a in r],1.5)+lab([a[1] for a in r],1.5)
    if kind=="neighbor pair": e+=lab([a[0]+a[1] for a in r],1.5)
    if "habit" in kind:
        top=[a for a,_ in Counter(U.frs).most_common(40)]; top={a:(rng.normal(0,3) if kind=="strong habit" else rng.normal(0,1.5)*(rng.random()<.5)) for a in top}; e+=np.array([top.get(f,0.) for f in U.frs])
    lo,hi=-15,15
    for _ in range(50):
        c=(lo+hi)/2
        if sg(c+e).mean()<share: lo=c
        else: hi=c
    return (rng.random(n)<sg(c+e)).astype(int)
