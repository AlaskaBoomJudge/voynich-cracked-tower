"""Independent version. Unit = one text line (inner words only, paragraph top lines out). Pairs of lines are matched on real distance in
running words, inside the same page or over a true page turn, never mixing scribe+type+section. JUMP = same-page minus over-the-turn likeness
(needs no centring). Reference zero = pages of the same group 4 or more apart. Option: pairs of identical words taken out."""
import re,numpy as np
from collections import Counter,defaultdict
rng=np.random.default_rng(7)
def join(w):
    for a,b in(("cth","T"),("ckh","K"),("cph","P"),("cfh","F"),("ch","C"),("sh","S")): w=w.replace(a,b)
    return w
def parts(w):
    n=len(w)
    if n<3: return (w,"",w) if n==1 else (w[0],"",w[1])
    k=2 if n>=6 else 1
    return w[:k],w[k:-k],w[-k:]
def load(f):
    pg=[];cur=None
    for l in open(f,encoding="utf8",errors="replace"):
        m=re.match(r"<(f[^.>,\s]+)>\s*(?:<!([^>]*)>)?",l)
        if m: cur=dict(n=m[1],i=len(pg),L=[],**{("LL" if a=="L" else a):b for a,b in re.findall(r"\$(\w)=(\w)",m[2] or "")}); pg.append(cur); continue
        m=re.match(r"<f[^>]*?,[@+*=&~/!]*P\w*[^>]*>\s*(.*)",l)
        if not m: continue
        t=m[1]; top="<%>" in t; end="<$>" in t
        t=re.sub(r"<[^>]*>","",t.replace("<->",".")); t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t); t=re.sub(r"@\d+;","?",t); t=re.sub(r"[{}']","",t)
        q=[join(x) for x in re.split(r"[.,\s]+",t) if x]
        if q: cur["L"].append((q,top,end))
    return pg
def fnum(n): m=re.match(r"f(\d+)",n); return int(m[1]) if m else -1
def side(n): m=re.match(r"f\d+([rv])",n); return m[1] if m else "?"
class T: pass
def build(PG,inner=True,feat="60",group="HLI"):
    """units and features"""
    o=T(); W=[]; U=[]; pos=0; par=0
    for p in PG:
        if "L" not in p or not isinstance(p.get("L"),list): continue
        N=sum(len(l[0]) for l in p["L"]); at=0
        for q,top,end in p["L"]:
            if top: par+=1
            u=q[1:-1] if inner else q
            if N>=30 and not(top and inner) and u: U.append((p["i"],pos+len(q)/2,par,at/N,len(U))); W.append(u)
            pos+=len(q); at+=len(q)
            if end: par+=1
    o.W=W; o.page=np.array([u[0] for u in U]); o.pos=np.array([u[1] for u in U]); o.par=np.array([u[2] for u in U]); o.rel=np.array([u[3] for u in U])
    o.PG=PG; return o
def prep(PG,meta,inner=True,W=None,base=None,rel=False):
    o=base or build(PG,inner); W=W or o.W; o.g=np.array(["".join(meta[i][k] for k in("H","LL","I")) for i in o.page]); o.sheet=np.array([meta[i]["Q"]+meta[i]["B"] for i in o.page]); o.quire=np.array([meta[i]["Q"] for i in o.page])
    V=sorted({w for u in W for w in u}); vi={w:i for i,w in enumerate(V)}; tot=Counter(w for u in W for w in u); M=sum(tot.values()); f=np.zeros((len(V),60)); fr=np.zeros(60)
    for j in range(3):
        c=Counter()
        for w,n in tot.items(): c[parts(w)[j]]+=n
        for k,(s,n) in enumerate(c.most_common(20)):
            fr[20*j+k]=n/M
            for w in V:
                if parts(w)[j]==s: f[vi[w],20*j+k]=1
    f/=np.sqrt(fr); o.fr=fr; o.f=f; n=len(W); C=np.zeros((n,len(V)),np.float32)
    for a,u in enumerate(W):
        for w in u: C[a,vi[w]]+=1
    o.C=C; o.n=C.sum(1); X=C@f; o.X=np.zeros_like(X); 
    ident=np.zeros((n,n),np.float32); o.cn=np.zeros((n,n),np.float32); o.S=np.zeros((n,n),np.float32)
    for g in set(o.g):
        m=np.flatnonzero(o.g==g); 
        mu=X[m].sum(0)/o.n[m].sum(); Y=X[m]-o.n[m,None]*mu
        if rel: # take out what top, middle and bottom of pages share
            t=np.minimum(2,(o.rel[m]*3).astype(int))
            for q in range(3): Y[t==q]-=o.n[m][t==q][:,None]*(Y[t==q].sum(0)/max(1,o.n[m][t==q].sum()))
        o.X[m]=Y; fc=f-mu; h=(fc**2).mean(1); cc=C[m]
        o.S[np.ix_(m,m)]=Y@Y.T/60; ident[np.ix_(m,m)]=(cc*h.astype(np.float32))@cc.T; o.cn[np.ix_(m,m)]=cc@cc.T
    o.Sx=o.S-ident; o.N=np.outer(o.n,o.n).astype(np.float32); o.Nx=o.N-o.cn
    return o
BINS=[8,25,45,70,100,140]
def metas(PG):
    return [dict(H=p.get("H","?"),LL=p.get("LL","?"),I=p.get("I","?"),Q=p.get("Q","?"),B=p.get("B","?")) for p in PG]
def table(o,ok,PG,ident_out=False,turn=None,samepar=None,lo=8):
    """all wanted pairs; ok = mask over units"""
    S,N=(o.Sx,o.Nx) if ident_out else (o.S,o.N); a,b=np.triu_indices(len(o.n),1); d=o.pos[b]-o.pos[a]; dp=o.page[b]-o.page[a]
    k=(ok[a]&ok[b])&(d<BINS[-1])&(d>=lo)&(dp<=1)&(o.g[a]==o.g[b]); a,b,d,dp=a[k],b[k],d[k],dp[k]
    if turn is not None:
        t={p["i"]:turn(PG[p["i"]]["n"],PG[p["i"]+1]["n"]) if p["i"]+1<len(PG) else False for p in PG}; k=(dp==0)|np.array([t[x] for x in o.page[a]]); a,b,d,dp=a[k],b[k],d[k],dp[k]
    if samepar is not None: k=(dp==1)|((o.par[a]==o.par[b])==samepar); a,b,d,dp=a[k],b[k],d[k],dp[k]
    st=np.unique(o.g[a],return_inverse=True)[1]*10+np.digitize(d,BINS); st=np.unique(st,return_inverse=True)[1]
    return a,b,dp,st,S[a,b],N[a,b],np.digitize(d,BINS)
def far(o,ok,ident_out=False):
    S,N=(o.Sx,o.Nx) if ident_out else (o.S,o.N); r={}
    for g in set(o.g[ok]):
        m=np.flatnonzero(ok&(o.g==g)); k=np.abs(o.page[m][:,None]-o.page[m][None])>=4; s=S[np.ix_(m,m)]; n=N[np.ix_(m,m)]
        if k.sum(): r[g]=(s*k).sum()/(n*k).sum()
    return r
def est(o,t,F,W=None):
    a,b,dp,st,s,n,_=t; W=np.ones(len(a)) if W is None else W; K=st.max()+1; x=[]
    for q in(0,1): m=dp==q; x+=[np.bincount(st[m],s[m]*W[m],K),np.bincount(st[m],n[m]*W[m],K)]
    sg=np.empty(K,o.g.dtype); sg[st]=o.g[a]; k=(x[1]>0)&(x[3]>0)&np.array([g in F for g in sg]); w=np.where(k,x[1]*x[3]/np.maximum(1,x[1]+x[3]),0); w=w/max(w.sum(),1e-9)
    s0=np.where(k,x[0]/np.maximum(1,x[1]),0); s1=np.where(k,x[2]/np.maximum(1,x[3]),0); f=np.array([F.get(g,0) for g in sg]); S=(w*(s0-f)).sum(); D=(w*(s1-f)).sum()
    return np.array([S,D,S-D,1-D/S if S else np.nan])
def run(o,ok,PG,boot=400,clus="sheet",**k):
    io=k.get("ident_out",False); t=table(o,ok,PG,**k); 
    if (t[2]==1).sum()<30: return None
    F=far(o,ok,io); r=est(o,t,F); c=getattr(o,clus); u=np.unique(c[ok]); ix=np.minimum(np.searchsorted(u,c),len(u)-1); B=[]
    for _ in range(boot): w=np.bincount(rng.integers(0,len(u),len(u)),minlength=len(u))[ix].astype(float); B.append(est(o,t,F,w[t[0]]))
    B=np.array(B); lo,hi=np.nanpercentile(B,[2.5,97.5],axis=0); nt=len({x for x in o.page[t[0][t[2]==1]]})
    return r,lo,hi,nt,len(u)
def show(n,x):
    if x is None: print(f"{n:44s} too few"); return
    r,lo,hi,nt,ns=x; print(f"{n:44s} same {r[0]*1000:6.1f} over {r[1]*1000:6.1f} | JUMP {r[2]*1000:6.1f} [{lo[2]*1000:.1f}, {hi[2]*1000:.1f}] | cliff {r[3]:.2f} [{lo[3]:.2f}, {hi[3]:.2f}] | turns {nt} sheets {ns}",flush=True)
