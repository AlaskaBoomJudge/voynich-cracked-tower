import re,sys,numpy as np
from collections import Counter,defaultdict
sys.path.insert(0,"pixels")
import make
join=make.join
FILES={"ZL":"data/raw/zl/ZL3b-n.txt","IT":"replication/IT2a-n.txt"}
def load(f,other=False,mn=30):
    raw=open(FILES[f],encoding="utf8",errors="replace").read(); P=[];dull={}
    for l in raw.split("\n"):
        m=re.match(r"<(f[^.>,\s]+)>",l)
        if m: P.append((m[1],[])); dull[m[1]]=Counter(); continue
        m=re.match(r"<f[^>]*?,[@+*=&~/!]*(\w+)[^>]*>\s*(.*)",l)
        if not m or (m[1][0]=="P")==other: continue
        t=m[2]; top="<%>" in t; end="<$>" in t; c=dull[P[-1][0]]
        c["breaks"]+=t.count("<->"); t=re.sub(r"<->",".",t); t=re.sub(r"<[^>]*>","",t); c["alt"]+=t.count("["); t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t); c["rare"]+=len(re.findall(r"@\d+;",t)); t=re.sub(r"@\d+;","?",t); t=re.sub(r"[{}']","",t); c["comma"]+=t.count(",")
        q=[join(x) for x in re.split(r"[.,\s]+",t) if x]; c["words"]+=len(q); c["bad"]+=sum("?" in x for x in q)
        if q: P[-1][1].append((q,top,end))
    return [p for p in P if sum(len(l[0]) for l in p[1])>=mn],dull
raw=open(FILES["ZL"],encoding="utf8",errors="replace").read()
meta={m[1]:dict(re.findall(r"\$(\w)=(\w)",m[2])) for m in re.finditer(r"(?m)^<(f[^.>,\s]+)>\s*<!([^>]*)>",raw)}
ORDER={n:i for i,n in enumerate(meta)}
def group(n):
    m=meta[n]; h=m.get("H"); i=m["I"]
    if h=="4": return "4"
    if h=="5": return "5"
    if n=="f115r": return "3S"
    if n=="f1r": return "1x"
    if n in("f58r","f58v"): return "3x"
    if h=="2" and i in "TC": return "2TC"
    if h=="3" and i=="H": return "3H"
    return h+i
GMEM=lambda g,G:np.array([x==g or (g=="1x" and x[0]=="1") or (g=="3x" and x[0]=="3") for x in G])
def near(a,b):
    if a==b: return False
    if abs(len(a)-len(b))>1: return False
    if len(a)==len(b): return sum(x!=y for x,y in zip(a,b))==1
    if len(a)>len(b): a,b=b,a
    return any(b[:i]+b[i+1:]==a for i in range(len(b)))
HIST=["spell","words","length","edges","layout"]; SCAL=["adj","rep","uniq"]
FAM={"spelling":["spell"],"words":["words"],"lengths":["length"],"line edges":["edges"],"repeats":["adj","rep"],"unique":["uniq"],"layout":["layout"]}
TEXT=["spelling","words","lengths","repeats","unique"]
class Book:
    def __init__(s,P,names=None):
        s.P=P; s.names=names or [p[0] for p in P]; s.G=[group(n) for n in s.names]; s.style=np.array([{"A":0,"B":1}.get(meta[n].get("L"),2) for n in s.names])
        rows=[];s.pg=[]
        for i,(n,L) in enumerate(P):
            k=[];c=0                      # paragraph sizes
            for l in L:
                if l[1] and c: k+=[c]*c; c=0
                c+=1
                if l[2]: k+=[c]*c; c=0
            k+=[c]*c
            for l,z in zip(L,k): rows.append((l,z)); s.pg.append(i)
        s.pg=np.array(s.pg); s.rows=rows; F={k:[] for k in HIST}; good=[]
        for (q,top,end),z in rows:
            g=[w for w in q if "?" not in w]; good.append(g)
            F["spell"].append([a+b for w in g for a,b in zip("^"+w,w+"$")]); F["length"].append([min(len(w),9) for w in g])
            e=[]
            if not top and "?" not in q[0]: e.append("<"+q[0][0])
            if "?" not in q[-1]: e.append(">"+q[-1][-1])
            F["edges"].append(e); F["layout"].append(["w%d"%min(len(q)//2,7),"p%d"%(z if z<4 else 4 if z<6 else 6 if z<9 else 9 if z<14 else 14)])
        s.good=good; s.nw=np.array([len(g) for g in good]); C=Counter(w for g in good for w in g); top=set(w for w,_ in C.most_common(200)); s.C=C
        F["words"]=[[w if w in top else "*" for w in g] for g in good]
        s.X={};s.lab={}
        for k in HIST:
            c=Counter(x for r in F[k] for x in r); mn=20 if k=="spell" else 8 if k=="edges" else 1
            lab=sorted([str(x) for x,v in c.items() if v>=mn])+["other"]; ix={x:i for i,x in enumerate(lab)}; X=np.zeros((len(rows),len(lab)),np.float32)
            for r,xs in enumerate(F[k]):
                for x in xs: X[r,ix.get(str(x),len(lab)-1)]+=1
            s.X[k]=X; s.lab[k]=lab
        vid={w:i for i,w in enumerate(C)}; s.ids=[np.array([vid[w] for w in g],int) for g in good]
        s.adj=np.array([[sum(a==b or near(a,b) for a,b in zip(g,g[1:])),max(0,len(g)-1)] for g in good],float)
        pw=defaultdict(set)
        for g,i in zip(good,s.pg):
            for w in g: pw[w].add(i)
        s.pw=pw; s.uq=np.array([sum(len(pw[w])==1 for w in g) for g in good],float)
    def dist(s,A,pool):  # A: draws x features (dict), pool same
        o={}
        for k in HIST:
            a=A[k]+0.; p=np.maximum(pool[k],0)+.5*pool[k].sum(-1,keepdims=True)/pool[k].sum(-1,keepdims=True).clip(1)
            N=a.sum(1,keepdims=True).clip(1); a=a/N; p=p/p.sum(-1,keepdims=True); 
            with np.errstate(all="ignore"): o[k]=np.where(a>0,a*np.log(a/p),0).sum(1)
        return o
    def score(s,mode,R=200,seed=0,sub=None):
        """sub: dict page -> row indices to use for the page (halves). returns raw excess, null sd, sign info"""
        rng=np.random.default_rng(seed); N=len(s.P); nT=s.nw; out={k:np.zeros((N,3)) for k in HIST+SCAL}
        for i in range(N):
            mine=np.where(s.pg==i)[0]
            memb=np.ones(N,bool) if mode=="whole" else GMEM(s.G[i],s.G); memb[i]=False
            lines=np.where(memb[s.pg]&(s.nw>0))[0]; w=np.ones(len(lines))
            if mode=="whole":
                st=s.style[s.pg[lines]]; t=[nT[lines][st==j].sum() for j in(0,1)]
                w[st==0]=max(1,t[1]/max(t[0],1)); w[st==2]=w[st==0].mean() if (st==0).any() else 1
            me=mine if sub is None else sub[i]; n=nT[me].sum()
            pr=w/w.sum(); pool={k:(s.X[k][lines]*w[:,None]).sum(0) for k in HIST}; pool={k:v/np.average(w,weights=nT[lines]) for k,v in pool.items()}
            m=min(len(lines),int(3*n/max(1,(pr*nT[lines]).sum()))+12); D=[]
            for r in range(R):
                q=rng.choice(len(lines),m,replace=False,p=pr) if m<len(lines) else rng.permutation(len(lines)); q=lines[q]; c=np.cumsum(nT[q]); j=np.searchsorted(c,n); j=min(j,len(q)-1)
                if j>0 and n-c[j-1]<c[j]-n: j-=1
                D.append(q[:j+1])
            A={k:np.array([s.X[k][q].sum(0) for q in D]) for k in HIST}; A1={k:s.X[k][me].sum(0)[None] for k in HIST}
            d0=s.dist(A,{k:pool[k][None]-A[k] for k in HIST}); d1=s.dist(A1,{k:pool[k][None] for k in HIST})
            for k in HIST: out[k][i]=(d1[k][0],d0[k].mean(),d0[k].std())
            def sc(q): 
                x=np.concatenate([s.ids[z] for z in q]); a=s.adj[q].sum(0); return a[0]/max(a[1],1),1-len(np.unique(x))/max(len(x),1),s.uq[q].sum()/max(nT[q].sum(),1)
            z=np.array([sc(q) for q in D]); v=sc(me)
            for j,k in enumerate(SCAL): out[k][i]=(v[j],z[:,j].mean(),z[:,j].std())
        return out
def fit(e,sd):
    med=np.median(e); best=None; m0=np.median(abs(e-med))*1.48+1e-9
    for t in m0*np.array([.15,.25,.35,.5,.65,.8,1,1.2,1.5]):
        for k in(1,1.3,1.7,2.2):
            for mu in med+m0*np.array([-.3,-.15,0,.15,.3]):
                v=np.sqrt(t*t+k*k*sd*sd); x=(e-mu)/v; L=np.log(v).sum()+2.5*np.log1p(x*x/4).sum()
                if best is None or L<best[0]: best=(L,mu,t,k)
    return best[1:]
def final(o,par=None):
    S={};par=dict(par or {}); sg={}
    for k in HIST+SCAL:
        e=o[k][:,0]-o[k][:,1]; sd=o[k][:,2]+1e-6
        if k not in par: par[k]=fit(e,sd)
        mu,t,kk=par[k]; x=(e-mu)/np.sqrt(t*t+kk*kk*sd*sd); sg[k]=x
        S[k]=x if k in HIST else (abs(x)-.8)/.6
    M=np.array([np.mean([np.clip(S[k],-2,6) for k in FAM[f]],0) for f in FAM]).T
    return M,sg,par
FN=list(FAM); TI=[FN.index(x) for x in TEXT]
WT=np.array([2,2,1,1,1,1,1.])
def tot(M,text=False):
    w=WT*(np.isin(np.arange(7),TI) if text else 1); return M@w/w.sum()
def spear(a,b): r=lambda x:np.argsort(np.argsort(x)); return np.corrcoef(r(a),r(b))[0,1]
# ---- fakes
def drift(P,rng,scale=8,donors=None):
    names=[p[0] for p in P]; G=[group(n) for n in names]; pos=np.arange(len(P)); L=[l for _,x in P for l in x]; pg=np.array([i for i,(_,x) in enumerate(P) for _ in x]); nw=np.array([len(l[0]) for l in L]); o=[]
    for i,(n,X) in enumerate(P):
        mem=np.where(GMEM(G[i],G))[0]; wt=np.exp(-abs(mem-i)/scale); 
        if donors: mem=rng.choice(mem,min(donors,len(mem)),replace=False,p=wt/wt.sum()); wt=np.ones(len(mem))
        pw=np.zeros(len(P)); pw[mem]=wt/np.array([sum(pg==m) for m in mem]); p=pw[pg]; p/=p.sum(); need=sum(len(l[0]) for l in X); k=0; Y=[]
        while k<need: l=L[rng.choice(len(L),p=p)]; q=list(l[0][:need-k]); Y.append((q,l[1],l[2])); k+=len(q)
        o.append((n,Y))
    return o
def pour(P,src):
    o=[];i=0
    for n,X in P:
        q=[]
        for l in X: q.append((src[i:i+len(l[0])],l[1],l[2])); i+=len(l[0])
        o.append((n,q))
    return o
def plant(P,rng,frac,k=5,mn=80):
    size=[sum(len(l[0]) for l in x) for _,x in P]; G=[group(n) for n,_ in P]; big=[i for i in range(len(P)) if size[i]>=mn and G[i] in("1H","1P","2H","2B","3S")]; T=rng.choice(big,k,replace=False); P=list(P)
    for i in T:
        j=rng.choice([a for a in big if G[a]!=G[i]]); src=[w for _,x in P if group(_)==G[j] for l in x for w in l[0]]
        P[i]=(P[i][0],[([src[rng.integers(len(src))] if rng.random()<frac else w for w in l[0]],l[1],l[2]) for l in P[i][1]])
    return P,T
