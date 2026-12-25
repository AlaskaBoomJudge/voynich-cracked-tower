import os
for k in("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[k]="1"
import re,sys,json,numpy as np
from collections import Counter
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(D,"..","..")
SRC={"ZL":"data/raw/zl/ZL3b-n.txt","IT":"replication/IT2a-n.txt"}
def signs(s):
    for a,b in(("cth","T"),("ckh","K"),("cph","P"),("cfh","F"),("ch","C"),("sh","S")): s=s.replace(a,b)
    return s
def load(which):
    P=[];cur=None
    for l in open(os.path.join(R,SRC[which]),encoding="utf8",errors="replace"):
        m=re.match(r"<(f\w+)>\s*<!(.*)>",l)
        if m:
            a=dict(re.findall(r"\$(\w)=(\S)",m[2])); cur=dict(name=m[1],h=a.get("H","?"),sty=a.get("L","?"),kind=a.get("I","?"),q=a.get("Q","?"),sheet=a.get("Q","?")+a.get("B","?"),L=[]); P.append(cur); continue
        m=re.match(r"<f\w+\.\w+,.P.>\s*(.*)",l)
        if not m or cur is None: continue
        t=m[1]
        if "<%>" in t: continue
        t=re.sub(r"<!.*?>","",t); t=t.replace("<->","."); t=re.sub(r"<[^>]*>","",t); t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t); t=re.sub(r"@\d+;?","?",t); t=re.sub(r"[{}']","",t)
        w=[signs(x) for x in re.split(r"[.,\s]+",t) if x][1:-1]
        if w: cur["L"].append(w)
    return [p for p in P if sum(map(len,p["L"]))>=30]
GR={"1A":lambda p:p["h"]=="1" and p["sty"]=="A","2B":lambda p:p["h"]=="2" and p["sty"]=="B","3B":lambda p:p["h"]=="3" and p["sty"]=="B","23B":lambda p:p["h"] in "23" and p["sty"]=="B","all":lambda p:True}
def halves(P): return [[w for l in p["L"][::2] for w in l] for p in P],[[w for l in p["L"][1::2] for w in l] for p in P]
def wfeat(w):
    s={"^"+w[0],w[-1]+"$"}|set(w)|{w[i:i+2] for i in range(len(w)-1)}
    if len(w)>=6: s.add("long")
    return s
def features(vocab,base):
    F=[wfeat(w) for w in vocab]; c=Counter()
    for f,b in zip(F,base):
        for x in f: c[x]+=b
    K=sorted(k for k,v in c.items() if .03<v<.97 and "?" not in k); ix={k:i for i,k in enumerate(K)}; G=np.zeros((len(vocab),len(K)))
    for i,f in enumerate(F):
        for x in f:
            if x in ix: G[i,ix[x]]=1
    G-=base@G; G/=np.sqrt(base@G**2); e,U=np.linalg.eigh((G*base[:,None]).T@G); k=e>.1; Wm=U[:,k]/np.sqrt(e[k])
    return G@Wm,K,G      # whitened word scores, names, plain standardised features
def count(A,ix):
    C=np.zeros((len(A),len(ix)),np.float32)
    for i,a in enumerate(A):
        for w in a: C[i,ix[w]]+=1
    return C
def prep(CA,CB,Z,q,cen=None):
    N=(CA+CB).sum(1); Y=(CA+CB)@Z/N[:,None]; w=N/N.sum(); m=w@Y; Y=Y-m
    if cen is not None:      # take out the mean of each class (style; or style+picture kind)
        c=np.array(cen)
        for k in set(cen): I=c==k; Y[I]-=(w[I]@Y[I])/w[I].sum()
    e,U=np.linalg.eigh((Y*np.sqrt(np.minimum(N,150))[:,None]).T@(Y*np.sqrt(np.minimum(N,150))[:,None])); V=U[:,::-1][:,:q]; y=Y@V
    return y/y.std(0),V,m
def trace(CA,CB,Z):
    N=(CA+CB).sum(1); m=(CA+CB).sum(0)@Z/N.sum(); a=CA@Z/np.maximum(CA.sum(1),1)[:,None]-m; b=CB@Z/np.maximum(CB.sum(1),1)[:,None]-m; return float((a*b).sum(1).mean())
g=24
def design(kind):
    if kind=="curve": t=np.linspace(-1,1,g); return np.c_[np.ones(g),1.7*t,2*(1.5*t**2-.5),2.5*(2.5*t**3-1.5*t),2.9*(4.375*t**4-3.75*t**2+.375)]   # bendy open road
    if kind=="ring": t=np.arange(g)*2*np.pi/g; return np.c_[np.ones(g),np.cos(t),np.sin(t)]
    if kind=="line": t=np.linspace(-1.7,1.7,g); return np.c_[np.ones(g),t]
    if kind[:3]=="arc": h=np.radians(int(kind[3:])/2); t=np.linspace(-h,h,g); return np.c_[np.ones(g),np.cos(t)*1.4,np.sin(t)*1.4]
    return np.eye(int(kind[3:]))
def gauss(y,T):  # held-out loglik, plain cloud; T = train masks (folds x n)
    n,q=y.shape; out=0
    for t in T:
        m=y[t].mean(0); d=y[t]-m; S=(d.T@d+1.0*np.eye(q))/(t.sum()+1); e=y[~t]-m; out+=-.5*(np.einsum("ij,ij->",e@np.linalg.inv(S),e)+(~t).sum()*(np.linalg.slogdet(S)[1]+q*np.log(2*np.pi)))
    return out
def em(y,T,kind,rng,starts=10,it=60,full=False):
    X=design(kind); K,p=X.shape; n,q=y.shape; F=len(T); B=F*starts; M=np.repeat(T,starts,0).astype(float); mix=kind[:3]=="mix"; X2=np.einsum("ka,kb->kab",X,X)
    if mix:
        C=np.empty((B,K,q))
        for b in range(B):   # spread-out seeds
            I=np.flatnonzero(M[b]>0); s=[rng.choice(I)]
            for _ in range(K-1): d=((y[I][:,None]-y[s][None])**2).sum(2).min(1)+1e-9; s.append(rng.choice(I,p=d/d.sum()))
            C[b]=y[s]
    else:
        C=np.zeros((B,p,q))
        for b in range(B):
            O=np.linalg.qr(rng.standard_normal((q,q)))[0]
            if b%starts<6:
                pr=[(0,1),(0,2),(1,2),(1,0),(2,0),(2,1)][b%starts] if q>2 else (0,1); O=np.eye(q)[list(pr)+[j for j in range(q) if j not in pr]]
            C[b,1:]=O[:p-1]*rng.choice([-1,1],(p-1,1))*1.2
    W=np.repeat(np.eye(q)[None]*.4,B,0); lw=np.full((B,K),-np.log(K)); prior=1.0
    def E():
        mu=np.einsum("ka,baq->bkq",X,C); L=np.linalg.cholesky(np.linalg.inv(W)); yl=np.einsum("nq,bqr->bnr",y,L); ml=mu@L
        d=(yl**2).sum(2)[:,:,None]+(ml**2).sum(2)[:,None]-2*yl@ml.transpose(0,2,1); ll=lw[:,None]-.5*d+np.log(np.einsum("bii->bi",L)).sum(1)[:,None,None]-.5*q*np.log(2*np.pi); m=ll.max(2,keepdims=True); s=np.exp(ll-m); t=s.sum(2,keepdims=True); return s/t,(m+np.log(t))[:,:,0],mu
    for _ in range(it):
        r,l,_m=E(); r=r*M[:,:,None]; Nk=r.sum(1); A=np.einsum("bk,kac->bac",Nk,X2)+1e-3*np.eye(p); ry=np.einsum("bnk,nq->bkq",r,y); C=np.linalg.solve(A,np.einsum("ka,bkq->baq",X,ry)); mu=np.einsum("ka,baq->bkq",X,C)
        S=np.einsum("bn,nq,ns->bqs",M,y,y,optimize=True); c=ry.transpose(0,2,1)@mu; S=S-c-c.transpose(0,2,1)+np.einsum("bk,bkq,bks->bqs",Nk,mu,mu,optimize=True); W=(S+prior*.4*np.eye(q))/(M.sum(1)[:,None,None]+prior); W=(W+W.transpose(0,2,1))/2
        if mix: lw=np.log((Nk+1)/(M.sum(1)[:,None]+K))
    r,l,mu=E(); tr=(l*M).sum(1).reshape(F,starts); b=tr.argmax(1)+np.arange(F)*starts
    if full: return dict(resp=r[b[0]],C=C[b[0]],W=W[b[0]],lw=lw[b[0]],X=X,ll=tr.max())
    return float((l[b]*(1-M[b])).sum())
ORD=["line","arc180","arc270","mix2","mix3"]
def folds(sheets,rng,k=5):
    s=np.array(sheets); u=rng.permutation(sorted(set(s))); f={x:i%k for i,x in enumerate(u)}; v=np.array([f[x] for x in s]); return np.array([v!=i for i in range(k)])
def score(CA,CB,Z,sheets,rng,both=True,cen=None):
    T=folds(sheets,rng); o={}
    y,_,_=prep(CA,CB,Z,4,cen); a={"cloud":gauss(y,T)}
    for k in ORD+["ring"]: a[k]=em(y,T,k,rng)
    o["ring"]=a["ring"]-max(v for k,v in a.items() if k!="ring"); o["R"]=a
    if both:
        y,_,_=prep(CA,CB,Z,6,cen); a={"cloud":gauss(y,T)}
        for k in ORD+["curve"]+["mix%d"%k for k in range(4,11)]: a[k]=em(y,T,k,rng,starts=6,it=40)
        hi={k:v for k,v in a.items() if k[:3]=="mix" and int(k[3:])>3}; o["states"]=max(hi.values())-max(v for k,v in a.items() if k not in hi); o["K"]=int(max(hi,key=hi.get)[3:]); o["S"]=a
    return o
# ---- made pages
class Group:
    def __init__(s,which,name):
        s.P=[p for p in load(which) if GR[name](p)]; s.name=name; A,B=halves(s.P); s.V=sorted({w for a in A+B for w in a}); ix={w:i for i,w in enumerate(s.V)}; s.CA,s.CB=count(A,ix),count(B,ix); b=(s.CA+s.CB).sum(0); s.base=(b/b.sum()).astype(float); s.Z,s.K,s.G=features(s.V,s.base); s.NA,s.NB=s.CA.sum(1).astype(int),s.CB.sum(1).astype(int); s.sheets=[p["sheet"] for p in s.P]; s.cen=[p['sty'] for p in s.P] if name=='all' else None; s.T=trace(s.CA,s.CB,s.Z); s.n=len(s.P)
    def draw(s,H,rng):   # H: pages x words log tilt
        p=s.base*np.exp(np.clip(H-(H@s.base)[:,None],-6,6)); p/=p.sum(1,keepdims=True); return np.array([rng.multinomial(a,x) for a,x in zip(s.NA,p)],np.float32),np.array([rng.multinomial(a,x) for a,x in zip(s.NB,p)],np.float32)
    def dirs(s,k,rng): return s.Z@np.linalg.qr(rng.standard_normal((s.Z.shape[1],k)))[0]
    def ou(s,k,rng,L=12):
        d=np.abs(np.subtract.outer(np.arange(s.n),np.arange(s.n))); return np.linalg.cholesky(np.exp(-d/L)+1e-6*np.eye(s.n))@rng.standard_normal((s.n,k))
    def make(s,kind,rng,share=0,K=0,move="page",order="in"):
        n=s.n; T=s.T; H=np.zeros((n,len(s.V)))
        def add(U,var,Y=None): # U pages x k with mean square sum 1
            U=U-U.mean(0); U=U/np.sqrt((U**2).sum(1).mean()); H[:]+=np.sqrt(max(var,0))*U@(s.dirs(U.shape[1],rng) if Y is None else Y).T
        page=lambda v,k=6:add(rng.standard_normal((n,k)),v); drift=lambda v:add(s.ou(3,rng),v)
        two=np.array([p["sty"]=="B" for p in s.P],float)[:,None] if s.name=="all" else (np.arange(n)>=rng.integers(n//4,3*n//4)).astype(float)[:,None]
        if s.name=="all" and kind not in("two","twonoisy"): add(two+1e-9*rng.standard_normal((n,1)),.4*T); T*=.6
        if kind=="drift": drift(.8*T); page(.2*T)
        elif kind=="pagewise": page(T)
        elif kind=="flat2": page(.8*T,2); page(.2*T)
        elif kind=="two": add(two,.7*T); page(.3*T)
        elif kind=="twonoisy": add(two,.4*T); drift(.3*T); page(.3*T)
        elif kind=="gradient":  # families rise and fall in turn along ONE road: horseshoe
            t=(np.argsort(np.argsort(s.ou(1,rng,40)[:,0]))/(n-1)); c=np.linspace(-.1,1.1,7); add(np.exp(-(t[:,None]-c)**2/(2*.18**2)),.8*T); page(.2*T)
        elif kind in("wheel","unrelated"):
            u=sorted(set(s.sheets)); 
            if order=="shuf": u=list(rng.permutation(u))
            pos=[i for x in u for i in range(n) if s.sheets[i]==x]; k=0; st=np.zeros(n,int); last=None
            for i in pos:
                if move=="page": k+=1
                elif move=="sheet": k+=(s.sheets[i]!=last); last=s.sheets[i]
                else: k+=rng.choice([0,1,2,3],p=[.4,.35,.15,.1])
                k=int(k); last=s.sheets[i]; st[i]=k%K
            if kind=="wheel":
                S=sorted({c for w in s.V for c in w}); ph=dict(zip(S,rng.uniform(0,2*np.pi,len(S)))); Y=np.array([[sum(np.cos(ph[c]) for c in w),sum(np.sin(ph[c]) for c in w)] for w in s.V]); Y-=s.base@Y; e,Q=np.linalg.eigh((Y*s.base[:,None]).T@Y); Y=Y@Q/np.sqrt(e); a=2*np.pi*st/K; add(np.c_[np.cos(a),np.sin(a)],share*T,Y)
            else: add(rng.standard_normal((K,8))[st],share*T)
            drift(.4*(1-share)*T); page(.6*(1-share)*T); s.st=st
        return s.draw(H,rng)
def pour(s,W,rng):   # other text in the same page sizes
    W=[w for w in W if w]; need=int(s.NA.sum()+s.NB.sum()); o=int(rng.integers(len(W))); W=(W[o:]+W[:o]); W=(W*(need//len(W)+1))[:need]; V=sorted(set(W)); ix={w:i for i,w in enumerate(V)}; A=[];B=[];i=0
    for a,b in zip(s.NA,s.NB):
        q=W[i:i+a+b]; i+=a+b; L=[q[j:j+6] for j in range(0,len(q),6)]; A.append([w for l in L[::2] for w in l]); B.append([w for l in L[1::2] for w in l])
    CA,CB=count(A,ix),count(B,ix); b=(CA+CB).sum(0).astype(float); b/=b.sum(); return CA,CB,features(V,b)[0]
def words(f):
    t=open(os.path.join(R,f),encoding="utf8",errors="replace").read()
    return [signs(x) for x in t.split()] if any(k in f for k in("seam","selfcopy","naibbe")) else re.findall(r"[^\W\d_]+",t.lower())
