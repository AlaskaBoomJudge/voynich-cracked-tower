"""Word copying or sign copying; normal books; real manuscripts in own lines; fakes"""
import sys; sys.path.insert(0,"tlines"); from lib import *
from itertools import combinations
mode=sys.argv[1]
def excess(P,T,d=1,R=0,seed=1,rm=None,how="page"):
    """neighbors minus all line pairs of the same page (exact shuffle mean). rm(p,i,j) -> (words of i to take out, words of j) handled through per-word residuals"""
    K=T[0][0].shape[1]; a=np.zeros(K);b=np.zeros(K);A=np.zeros(K);B=np.zeros(K); rng=np.random.default_rng(seed); XA=np.zeros((R,K));XB=np.zeros((R,K)); n=0
    for p,t in zip(P,T):
        i,j=pairs(p,d)
        if not len(i): continue
        if rm is None: r,v=t[:2]; M=np.einsum("ak,bk->abk",r,r); V=np.einsum("ak,bk->abk",v,v)
        else: M,V=rm(p,t)
        ix=np.where(~p["top"])[0]; m=len(ix); g=groups(p,how); n+=len(i)
        a+=M[i,j].sum(0); b+=V[i,j].sum(0)
        if how=="page": q=np.ix_(ix,ix); dg=M[ix,ix].sum(0); dv=V[ix,ix].sum(0); A+=(M[q].sum((0,1))-dg)/(m*(m-1))*len(i); B+=(V[q].sum((0,1))-dv)/(m*(m-1))*len(i)
        if R:
            o=perms(p,how,R,rng); XA+=M[o[:,i],o[:,j]].sum(1); XB+=V[o[:,i],o[:,j]].sum(1)
    with np.errstate(all="ignore"):
        e=a/b-(A/B if how=="page" else (XA/XB).mean(0))
        if not R: return e,n
        N=XA/XB; return e,(a/b-N.mean(0))/N.std(0),((N>=a/b).sum(0)+1)/(R+1),n
def lev1(a,b):
    if a==b: return True
    if abs(len(a)-len(b))>1: return False
    if len(a)==len(b): return sum(x!=y for x,y in zip(a,b))==1
    if len(a)>len(b): a,b=b,a
    return any(b[:i]+b[i+1:]==a for i in range(len(b)))
def remover(items,how):
    """items: list of (x,y) regex. words of a line dropped from a pair if the other line holds the same (or near) word"""
    mem={}; near={}; X=[(re.compile(x),re.compile(y)) for x,y in items]
    def f(w):
        if w not in mem: mem[w]=(np.array([len(x.findall(w)) for x,_ in X],float),np.array([len(x.findall(w))+len(y.findall(w)) for x,y in X],float))
        return mem[w]
    key=(lambda w:w) if how=="same" else (lambda w:w.replace("t","k"))
    def rm(p,t):
        L=p["W"]; k=len(L); K=len(X); x=np.zeros((k,K));n=np.zeros((k,K))
        wd=[[(key(w),)+f(w) for w in l] for l in L]
        for i,l in enumerate(wd):
            for _,a,b in l: x[i]+=a;n[i]+=b
        q=np.zeros((k,K))
        for g in(p["top"],~p["top"]):
            if g.any(): q[g]=x[g].sum(0)/np.maximum(n[g].sum(0),1e-9)
        S=[set(w for w,_,_ in l) for l in wd]; r0=x-q*n; M=np.zeros((k,k,K));V=np.zeros((k,k,K)); u=q*(1-q)
        def left(i,j):
            r=r0[i].copy(); m=n[i].copy()
            for w,a,b in wd[i]:
                if how=="near":
                    h=False
                    for z in S[j]:
                        c=(w,z) if w<z else (z,w)
                        if c not in near: near[c]=lev1(*c)
                        if near[c]: h=True;break
                else: h=w in S[j]
                if h: r-=a-q[i]*b; m-=b
            return r,m
        for i in range(k):
            for j in range(i+1,k):
                if p["top"][i] or p["top"][j]: continue
                a,b=left(i,j),left(j,i); M[i,j]=M[j,i]=a[0]*b[0]; V[i,j]=V[j,i]=a[1]*b[1]*u[i]
        return M,V
    return rm
AZ="abcdefghijklmnopqrstuvwxyz"
def letterpairs(P):
    c=Counter(ch for p in P for l in p["W"] for w in l for ch in w); N=sum(c.values()); ok=[x for x in sorted(c) if c[x]>=.01*N and x.isalpha()]
    return [(a,b) for a,b in combinations(ok,2) if min(c[a],c[b])>=.25*(c[a]+c[b])]
V=zl()
if mode=="copy":
    base=[CH["t/k"]]+[CH[x] for x in("o/a","r/l","d/l","ch/sh")]; nm=["t/k","o/a","r/l","d/l","ch/sh"]
    for h2 in("page","par"):
        T=table(V,{n:CH[n] for n in nm})
        for tag,rm in (("all words",None),("same word out",remover(base,"same")),("same but for t/k out",remover(base,"frame")),("near words out",remover(base,"near"))):
            e,z,p,n=excess(V,T,R=2000,rm=rm,how=h2); print(h2,"|",tag,"|","; ".join(f"{a} {fmt(b,c,d)}" for a,b,c,d in zip(nm,e,z,p)),flush=True)
    # word frame: t expected from the same frame on other sheets, same style
    for lab,hide in (("frame",lambda w:w.replace("t","k")),("frame, no q",lambda w:w.replace("t","k").lstrip("q"))):
        C=defaultdict(lambda:[0.,0.]); Sh=defaultdict(lambda:[0.,0.]); G=defaultdict(lambda:[0.,0.])
        for p in V:
            for l in p["W"]:
                for w in l:
                    a,b=w.count("t"),w.count("t")+w.count("k")
                    if b: 
                        for D,k in((C,(p["L"],hide(w))),(Sh,(p["L"],p["sheet"],hide(w))),(G,(p["L"],))): D[k][0]+=a;D[k][1]+=b
        T=[]; tot=[0,0]
        for p in V:
            x=np.zeros((len(p["W"]),1)); v=x.copy()
            for i,l in enumerate(p["W"]):
                for w in l:
                    a,b=w.count("t"),w.count("t")+w.count("k")
                    if b: c=C[p["L"],hide(w)]; s=Sh[p["L"],p["sheet"],hide(w)]; g=G[p["L"],]; q=(c[0]-s[0]+4*g[0]/g[1])/(c[1]-s[1]+4); x[i]+=a-q*b; v[i]+=b; 
            r,_=center(x,v,p["top"]); _,u=center(cnt(p["W"],"t","k")[:,:1],v,p["top"]); T.append((r,u))
        for h2 in("page","par"): e,z,pp,n=excess(V,T,R=2000,how=h2); print("compared with what the",lab,"takes elsewhere |",h2,"| t/k",fmt(e[0],z[0],pp[0]))
if mode in("books","manus"):
    R=300; allp=[]; rows=[]
    def one(nm,P,shared=True):
        pr=letterpairs(P); it={a+"/"+b:(a,b) for a,b in pr}; T=table(P,it); e,z,p,n=excess(P,T,R=R); s=excess(P,T,rm=remover(list(it.values()),"same"))[0]; nw=sum(len(l) for q in P for l in q["W"]); o=np.argsort(-e)
        print(f"{nm[:46]:46s} words {nw:6d} line pairs {n:5d} letter pairs {len(pr):3d} | mean link {e.mean():+.4f} median {np.median(e):+.4f} | z>2: {(z>2).mean():.2f} | t/k-size or more (.0436) {(e>=.0436).mean():.3f} | same word out: mean {s.mean():+.4f} | top: "+", ".join(f"{list(it)[i]} {e[i]:+.3f} z{z[i]:.1f}" for i in o[:4]),flush=True)
        return nw,e,s,z
    vv=one("VOYNICH, all its letter pairs",V)
    if mode=="books":
        for f in sorted(glob.glob("data/raw/medieval_books/*.txt")):
            if "SOURCE" in f: continue
            w=tok(open(f,encoding="utf8",errors="replace").read()); 
            if len(w)<3000: print(os.path.basename(f),"too short",len(w)); continue
            rows.append((os.path.basename(f)[:-4],)+one(os.path.basename(f)[:-4],pour(w,V)))
    else:
        sys.path.insert(0,"edges/fit"); import real
        for nm in("salamanca","paris412","vienna2875","vienna4135","kloster48","herne3093","frederick"):
            try:
                P=[]
                for pg,bl in real.raw(nm):
                    for L in bl:
                        if len(L)>=8: L=sorted(L,key=lambda a:a[2]); P.append(mk(pg,[(tok(l[3]),False,False) for l in L]))
                P=[dict(p,W=p["W"]) for p in P]; rows.append((nm,)+one(nm+" (own lines)",P))
            except Exception as ex: print(nm,"failed",repr(ex)[:200])
    tk,ts=.0436,excess(V,table(V,{"t/k":CH["t/k"]}),rm=remover([CH["t/k"]],"same"))[0][0]; print("t/k all words",tk,"same word out",ts)
    for lab,sel in (("all books",rows),("20,000 words or more",[r for r in rows if r[1]>=20000])):
        E=np.concatenate([r[2] for r in sel]); S=np.concatenate([r[3] for r in sel]); Z=np.concatenate([r[4] for r in sel])
        print(f"{lab}: {len(sel)} books, {len(E)} letter pairs, mean {E.mean():+.4f}, 95% mark {np.percentile(E,95):+.4f}, share at or above t/k {(E>=tk).mean():.4f}; z>2 in {(Z>2).mean():.2f}; books with a pair at or above {np.mean([(r[2]>=tk).any() for r in sel]):.2f}; same word out: mean {S.mean():+.4f} 95% {np.percentile(S,95):+.4f} share at or above {(S>=ts).mean():.4f}")
if mode=="fakes":
    nm=["t/k","o/a","r/l","d/l","ch/sh","qo/o start"]; ch={n:CH[n] for n in nm}; by=defaultdict(dict); real={}
    for f in sorted(glob.glob("battle/round2/texts/*.txt")+glob.glob("battle/texts/*.txt")):
        b=os.path.basename(f)[:-4]; pg,m=b.rsplit(".",1); X=[]
        for t in fake(f):
            if t: X.append(np.append(excess(t,table(t,ch))[0],excess(t,table(t,ch),d=2)[0][0]))
        by[pg][m]=np.array(X); ids={p["id"] for p in t}
        if m not in real: Q=[p for p in V if p["id"] in ids]; T=table(Q,ch); e,z,p,n=excess(Q,T,R=1000); real[m]=np.append(e,excess(Q,T,d=2)[0][0]); print("real",m,"pages",len(Q),len(ids),"pairs",n,"; ".join(f"{a} {fmt(b,c,d)}" for a,b,c,d in zip(nm,e,z,p)),flush=True)
    print("order:",nm,"t/k two lines away"); print("REAL mean of four",np.mean([real[m] for m in real],0).round(4))
    for pg,D in by.items():
        ms=sorted(D); n=min(len(D[m]) for m in ms); A=np.mean([D[m][:n] for m in ms],0); r=np.mean([real[m] for m in ms],0); se=A.std(0,ddof=1)/n**.5 if n>1 else A[0]*np.nan
        print(f"{pg:44s} texts {n:2d} t/k {A[:,0].mean():+.4f} +- {se[0]:.4f} | whole sets at or above the book {(A[:,0]>=r[0]).mean():.2f} | others "+" ".join(f"{x:+.4f}" for x in A.mean(0)[1:]),flush=True)
