"""independent rebuild: tokens -> page sums -> likeness; EXACT leaf re-dealing (all pairings) per group, convolved by sampling 200k"""
import json,re,itertools,difflib,sys,os
import numpy as np
from collections import defaultdict,Counter
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
J=json.load(open("tinyai/zl.json",encoding="utf8")); META=J["meta"]; PG=dict(J["PG"])
def lf(n): return int(re.match(r"f(\d+)",n)[1])
def side(n): return re.match(r"f\d+([rv])",n)[1]
def grp(n):
    m=META.get(n) or {}; 
    if n=="f115r": return "S"
    k=(m.get("L"),m.get("H"),m.get("I")); return {("B","2","H"):"P",("B","2","B"):"M",("B","3","S"):"S",("A","1","H"):"A",("A","1","P"):"J"}.get(k)
def ends(a,b): return lambda w: [(1,w[:-len(a)])] if w.endswith(a) else [(0,w[:-len(b)])] if w.endswith(b) else []
def sign(a,b): return lambda w:[(int(c==a),"") for c in w if c in a+b]
F={"ain":ends("aiin","ain"),"ar/al":ends("ar","al"),"or/ol":ends("or","ol"),"k/t":sign("k","t"),"ch/sh":sign("C","S")}
WID={"C":1.7,"S":1.7,"T":2.2,"K":2.2,"P":2.2,"F":2.2,"i":.5,"n":.8,"m":1.2}
def wid(w): return sum(WID.get(c,1) for c in w)
def toks(f=F["ain"],gs="PMS",pages=None,G=grp):
    pages=pages or PG; T=[]
    for n,L in pages.items():
        g=G(n)
        if not g or g not in gs: continue
        N=len(L); para=0; pi=0; lens=[sum(wid(w)+.8 for w in l[0]) for l in L]; mx=np.percentile(lens,90) if lens else 1
        plen=[];c=0
        for i,l in enumerate(L):
            if l[1]: pi=0
            for j,w in enumerate(l[0]):
                for x,st in f(w):
                    T.append(dict(x=x,w=w,stem=st,page=n,g=g,sheet=(g,META[n]["Q"]+META[n]["B"]),leaf=(g,lf(n)),side=side(n),line=i,pos=j,nw=len(l[0]),fromend=len(l[0])-1-j,ps=bool(l[1]),pe=bool(l[2]),pline=pi,frac=(i+.5)/N,NL=N,len=lens[i],full=lens[i]/mx,xpos=sum(wid(v)+.8 for v in l[0][:j])/mx))
            pi+=1
    return T
def resid(T,cols=None,ridge=1.0):
    """r = (x - fitted)/sd per group. cols: function token-> feature vector (list) or None"""
    r=np.zeros(len(T))
    for g in {t["g"] for t in T}:
        I=[i for i,t in enumerate(T) if t["g"]==g]; x=np.array([T[i]["x"] for i in I],float); f=np.full(len(I),x.mean())
        if cols:
            X=np.array([cols(T[i]) for i in I],float); X=X-X.mean(0); s=X.std(0); X=X[:,s>0]/s[s>0]
            f=f+X@np.linalg.solve(X.T@X+ridge*np.eye(X.shape[1]),X.T@(x-x.mean()))
        r[I]=(x-f)/np.sqrt((x.mean()*(1-x.mean())))
    return r
def pages(T,r):
    D={}
    for t,v in zip(T,r):
        p=D.setdefault((t["g"],t["page"]),dict(name=t["page"],g=t["g"],sheet=t["sheet"],leaf=t["leaf"],side=t["side"],R=0.,n=0,L=defaultdict(lambda:[0.,0,0.])))
        p["R"]+=v;p["n"]+=1;l=p["L"][t["line"]];l[0]+=v;l[1]+=1;l[2]+=v*v
    return list(D.values())
def like(P):
    N=defaultdict(float);W=defaultdict(float)
    def add(k,a,b): N[k]+=a;W[k]+=b
    for p in P:
        S=list(p["L"].values()); add("line",sum((a*a-q)/2 for a,n,q in S),sum(n*(n-1)/2 for a,n,q in S)); add("page",(p["R"]**2-sum(a*a for a,_,_ in S))/2,(p["n"]**2-sum(n*n for _,n,_ in S))/2)
    for p,q in itertools.combinations(P,2):
        if p["g"]!=q["g"]: continue
        k="leaf" if p["leaf"]==q["leaf"] else "sheet" if p["sheet"]==q["sheet"] else "far"; a=p["R"]*q["R"];b=p["n"]*q["n"]; add(k,a,b)
        if k!="leaf":
            d=abs(p["leaf"][1]-q["leaf"][1]); u,v=(p,q) if p["leaf"]<q["leaf"] else (q,p)
            if k=="far" and d==1: add("facing" if u["side"]=="v" and v["side"]=="r" else "nextleaf_notfacing",a,b)
    z=N["far"]/W["far"]; o={k:N[k]/W[k]-z for k in N if W[k] and k!="far"}; o["far0"]=z; return o
def pairings(k,free):
    """all ways to split range(k) into pairs + `free` singles"""
    def rec(S,f):
        if len(S)<f or (len(S)-f)%2: return
        if not S:
            yield []; return
        a=S[0]
        for b in S[1:]:
            for r in rec([c for c in S if c not in(a,b)],f): yield [(a,b)]+r
        if f:
            yield from rec(S[1:],f-1)
    return list(rec(list(range(k)),free))
_PC={}
def leafsum(P):
    o={}
    for g in sorted({p["g"] for p in P}):
        U=sorted({p["leaf"] for p in P if p["g"]==g}); R=np.array([sum(p["R"] for p in P if p["leaf"]==u) for u in U]);n=np.array([sum(p["n"] for p in P if p["leaf"]==u) for u in U]); s=[next(p["sheet"] for p in P if p["leaf"]==u) for u in U]
        o[g]=(U,R,n,s)
    return o
def exact(P,cov=None,samples=100000,seed=1):
    """all leaf re-pairings; same number of pairs as real. returns stat,p,z. several groups: random independent combination"""
    rng=np.random.default_rng(seed); O=[];tR=tN=0; real=[0,0]
    for g,(U,R,n,s) in leafsum(P).items():
        k=len(U); np_=sum(s[i]==s[j] for i,j in itertools.combinations(range(k),2)); key=(k,k-2*np_)
        if np_==0: continue
        if key not in _PC: _PC[key]=np.array(pairings(*key)).reshape(-1,np_,2)
        Q=_PC[key]; A=np.outer(R,R);B=np.outer(n,n).astype(float); O.append((A[Q[...,0],Q[...,1]].sum(1),B[Q[...,0],Q[...,1]].sum(1)))
        I=[(i,j) for i,j in itertools.combinations(range(k),2) if s[i]==s[j]]; real[0]+=sum(A[i,j] for i,j in I);real[1]+=sum(B[i,j] for i,j in I); tR+=(R.sum()**2-(R*R).sum())/2;tN+=(n.sum()**2-(n*n).sum())/2
    st=lambda a,b:a/b-(tR-a)/(tN-b); v=st(*real)
    if len(O)==1: q=st(*O[0])
    else:
        a=b=0
        for x,y in O: i=rng.integers(len(x),size=samples);a=a+x[i];b=b+y[i]
        q=st(a,b)
    return v,float((q>=v-1e-9).mean()),float((v-q.mean())/q.std()),len(q)
def show(lab,T,r=None,gs=None):
    r=resid(T) if r is None else r; P=pages(T,r); t=like(P); e=exact(P)
    print(f"{lab:46s} n{len(T):5d} "+" ".join(f"{k} {t[k]:+.3f}" for k in("line","page","leaf","sheet","facing","nextleaf_notfacing") if k in t)+f" | sheet p {e[1]:.4f} z {e[2]:.2f} | share {t.get('sheet',np.nan)/t['page']:.2f}",flush=True); return t,e
