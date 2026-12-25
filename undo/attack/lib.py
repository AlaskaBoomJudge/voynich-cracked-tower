"""Shared parts of the attack on undo/edges.py: loader (either transcription), zones, matched rescue test, mixture model."""
import re,numpy as np
from collections import Counter,defaultdict
rng=np.random.default_rng(11)
def join(w): return w.replace("cth","T").replace("ckh","K").replace("cph","P").replace("cfh","F").replace("ch","C").replace("sh","S")
ok=lambda w:"?" not in w and len(w)>1
DF=set("dsytp"); DT=set("ptkf"); DE=set("mgds")
def load(src="ZL",comma="split"):
    """lines: dict(H,L,s,w,top,end,gap,new) ; gap = indices of words right after a drawing"""
    raw=open({"ZL":"data/raw/zl/ZL3b-n.txt","IT":"replication/IT2a-n.txt"}[src],encoding="utf8",errors="replace").read(); O=[];M={};pg=None
    for l in raw.split("\n"):
        m=re.match(r"<(f[^.>,\s]+)>\s*(?:<!([^>]*)>)?",l)
        if m: pg=m[1]; M=dict(re.findall(r"\$(\w)=(\w)",m[2] or "")); continue
        m=re.match(r"<f[^>]*?,[@+*=&~/!]*(P\w*)[^>]*>\s*(.*)",l)
        if not m or M.get("H") not in ("1","2","3"): continue
        t=m[2]; top="<%>" in t; end="<$>" in t; t=re.sub(r"<->",".|",t); t=re.sub(r"<[^>]*>","",t); t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t); t=re.sub(r"@\d+;","?",t); t=re.sub(r"[{}']","",t)
        if comma=="join": t=t.replace(",","")
        q=[x for x in re.split(r"[.,\s]+",t) if x.strip("|")]; g=[j for j,x in enumerate(q) if x[0]=="|" and j]; q=[join(x.replace("|","")) for x in q]
        if q: O.append(dict(p=pg,H=M["H"],L=M.get("L"),s=(M.get("Q"),M.get("B")),w=q,top=top,end=end,gap=g))
    n=Counter(); 
    for l in O: n[l["p"]]+=len(l["w"])
    return [l for l in O if n[l["p"]]>=30]
def recs(LN):
    R=[]
    for i,l in enumerate(LN):
        w=l["w"]
        if len(w)<5: continue
        pv=LN[i-1]["w"][-1] if i and LN[i-1]["p"]==l["p"] and not LN[i-1]["end"] and not l["top"] else None
        for j,x in enumerate(w):
            if ok(x): R.append(dict(H=l["H"],L=l["L"],s=l["s"],p=l["p"],z="T1" if l["top"] and j==0 else "T" if l["top"] else "F" if j==0 else "S" if j==1 else "E" if j==len(w)-1 else "B" if j==len(w)-2 else "I",w=x,pv=pv if j==0 else w[j-1],gap=j in l["gap"],i=i))
    return R
class Look:
    """count of a word inside lines on other sheets"""
    def __init__(s,R): s.t=Counter(r["w"] for r in R if r["z"]=="I"); s.b=Counter((r["s"],r["w"]) for r in R if r["z"]=="I")
    def __call__(s,w,sh): return s.t[w]-s.b[(sh,w)]
drop=lambda w:w[1:]; dropl=lambda w:w[:-1]; drop2=lambda w:w[0]+w[2:]; 
def dropr(w): k=rng.integers(len(w)); return w[:k]+w[k+1:]
KEYS={"sign":lambda w:(w[0],),"sign+length":lambda w:(w[0],min(len(w),8)),"sign+next sign":lambda w:(w[0],w[1]),
      "last":lambda w:(w[-1],),"last+length":lambda w:(w[-1],min(len(w),8)),"length":lambda w:(min(len(w),8),)}
def gap(X,Y,look,fix,key="sign+length",unknown=True,B=400):
    """X = edge records, Y = control records. Share known after the fix, X against Y reweighted to X's mix. 95% range by drawing sheets again."""
    sh=sorted({r["s"] for r in X}|{r["s"] for r in Y},key=str); ix={s:i for i,s in enumerate(sh)}; f=KEYS[key]
    def tab(Q):
        o=[]
        for r in Q:
            k0=look(r["w"],r["s"])>0
            if unknown and k0: continue
            o.append((ix[r["s"]],(r["H"],)+f(r["w"]),k0,look(fix(r["w"]),r["s"])>0))
        return o
    a,b=tab(X),tab(Y); cells=sorted({q[1] for q in a}&{q[1] for q in b},key=str); c={k:i for i,k in enumerate(cells)}
    def arr(o):
        A=np.zeros((3,len(sh),len(cells)))
        for s,k,k0,g in o:
            if k in c: A[0,s,c[k]]+=1; A[1,s,c[k]]+=k0; A[2,s,c[k]]+=g
        return A
    A,Bb=arr(a),arr(b)
    def st(wt):
        p=np.tensordot(A,wt,(1,0)); q=np.tensordot(Bb,wt,(1,0)); u=(p[0]>0)&(q[0]>0); w=p[0]*u; m=np.maximum(q[0],1e-9)
        return np.array([(p[1]*u).sum(),(p[2]*u).sum(),(w*q[1]/m).sum(),(w*q[2]/m).sum()])/max(w.sum(),1)*100
    v=st(np.ones(len(sh))); bs=[st(rng.multinomial(len(sh),np.ones(len(sh))/len(sh)).astype(float)) for _ in range(B)]; g=[(x[1]-x[0])-(x[3]-x[2]) for x in bs]
    d=(v[1]-v[0])-(v[3]-v[2]); return dict(n=int(A[0].sum()),nc=int(Bb[0].sum()),cov=A[0].sum()/max(len(a),1),v=v,d=d,lo=np.percentile(g,2.5),hi=np.percentile(g,97.5))
def show(t,g): v=g["v"]; print(f"  {t:52s} n {g['n']:4d}/{g['nc']:5d}  edge {v[0]:3.0f}->{v[1]:3.0f}%  control {v[2]:3.0f}->{v[3]:3.0f}%  extra gain {g['d']:+5.1f} [{g['lo']:+.0f},{g['hi']:+.0f}]",flush=True)
def js(a,b):
    A,B=sum(a.values()),sum(b.values()); r=0
    for k in set(a)|set(b):
        p,q=a[k]/A,b[k]/B; m=(p+q)/2; r+=(p*np.log2(p/m) if p else 0)/2+(q*np.log2(q/m) if q else 0)/2
    return 100*r
def exc(X,I,w=None,K=20):
    """difference of word features X from I (optionally I weighted), same-size luck taken off"""
    I=list(I); X=list(X); p=np.ones(len(I)) if w is None else np.array(w,float); p/=p.sum(); C=defaultdict(float)
    for a,q in zip(I,p): C[a]+=q
    C2=Counter(C); return js(Counter(X),C2)-np.mean([js(Counter(I[i] for i in rng.choice(len(I),len(X),p=p)),C2) for _ in range(K)])
class Base:
    """probability of an ordinary mid-line word: counts mixed with a three-sign spelling model"""
    def __init__(s,W,lam=.75):
        s.c=Counter(W); s.n=len(W); s.lam=lam; s.t=defaultdict(Counter); s.d=defaultdict(Counter); s.u=Counter()
        for w in W:
            q="^^"+w+"$"
            for i in range(2,len(q)): s.t[q[i-2:i]][q[i]]+=1; s.d[q[i-1]][q[i]]+=1; s.u[q[i]]+=1
        s.m={}; s.N=sum(s.u.values()); s.one=Counter(w[0] for w in W); s.two=Counter(w[:2] for w in W)
    def ch(s,a,b):
        u=(s.u[b]+.1)/(s.N+4); D=s.d[a[1]]; d=(D[b]+2*u)/(sum(D.values())+2); T=s.t[a]; return (T[b]+2*d)/(sum(T.values())+2)
    def __call__(s,w):
        if w not in s.m:
            q="^^"+w+"$"; r=1.
            for i in range(2,len(q)): r*=s.ch(q[i-2:i],q[i])
            s.m[w]=s.lam*s.c[w]/s.n+(1-s.lam)*r
        return s.m[w]
    def p1(s,c): return s.lam*s.one[c]/s.n+(1-s.lam)*s.ch("^^",c)
    def p2(s,cc): return s.lam*s.two[cc]/s.n+(1-s.lam)*s.ch("^^",cc[0])*s.ch("^"+cc[0],cc[1])
def fit_add(X,b,D,it=60):
    """an ordinary word starting with c gets a sign x from D with chance a[c]*q[x|c]"""
    X=[w for w in X if len(w)>1]; h=defaultdict(lambda:.3/len(D)); cs={w[0] for w in X}|{w[1] for w in X}
    for _ in range(it):
        add=Counter();plain=Counter()
        for w in X:
            stay=1-sum(h[(x,w[0])] for x in D); A=stay*b(w); B_=h[(w[0],w[1])]*b(w[1:]) if w[0] in D else 0; g=B_/(A+B_)
            if g: add[(w[0],w[1])]+=g
            plain[w[0]]+=1-g
        for c in cs:
            t=plain[c]+sum(add[(x,c)] for x in D)+1
            for x in D: h[(x,c)]=(add[(x,c)]+.02)/(t)
    return h,sum(add.values())/len(X)
def p_add(w,b,h,D): return (1-sum(h[(x,w[0])] for x in D))*b(w)+(h[(w[0],w[1])]*b(w[1:]) if w[0] in D else 0)
def compare(R,D,z="F",K=5,X=None):
    """bits per word saved on unseen sheets against 'an ordinary mid-line word', per model; plus share of added signs from the add model fitted on everything"""
    out=defaultdict(float);n=0;S=[];tot=0
    for H in sorted({r["H"] for r in R}):
        I=[(r["s"],r["w"]) for r in R if r["z"]=="I" and r["H"]==H]; F=[(r["s"],r["w"]) for r in R if r["z"]==z and r["H"]==H]
        if len(F)<60: continue
        sh=sorted({s for s,_ in I+F},key=str); sh=[sh[i] for i in np.random.default_rng(5).permutation(len(sh))]; fo={s:i%K for i,s in enumerate(sh)}
        for k in range(K):
            b=Base([w for s,w in I if fo[s]!=k]); tr=[w for s,w in F if fo[s]!=k]; te=[w for s,w in F if fo[s]==k]; h,_=fit_add(tr,b,D); c1=Counter(w[0] for w in tr); c2=Counter(w[:2] for w in tr); N=len(tr)
            f1=lambda c:(c1[c]+3*b.p1(c))/(N+3); f2=lambda q:(c2[q]+8*f1(q[0])*b.p2(q)/b.p1(q[0]))/(N+8)
            for w in te:
                p=b(w); n+=1; out["first sign liked/disliked"]+=np.log2(f1(w[0])/b.p1(w[0])); out["first two signs liked/disliked"]+=np.log2(f2(w[:2])/b.p2(w[:2])); out["sign added to ordinary word"]+=np.log2(p_add(w,b,h,D)/p)
        # share: base from other sheets, all edge words together
        w_=[];
        for k in range(K):
            b=Base([w for s,w in I if fo[s]!=k]); w_.append((fit_add([w for s,w in F if fo[s]==k],b,D)[1],sum(fo[s]==k for s,_ in F)))
        S.append((H,sum(a*m for a,m in w_)/sum(m for _,m in w_),len(F)))
    return {k:v/n for k,v in out.items()},S,sum(a*m for _,a,m in S)/sum(m for _,_,m in S)
