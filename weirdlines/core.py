import re,sys,numpy as np,scipy.sparse as sp
from collections import Counter,defaultdict
from scipy.stats import binom
sys.path[:0]=["pixels"]
from make import join
raw0=open("data/raw/zl/ZL3b-n.txt",encoding="utf8",errors="replace").read()
meta={m[1]:dict(re.findall(r"\$(\w)=(\w)",m[2])) for m in re.finditer(r"(?m)^<(f[^.>,\s]+)>\s*<!([^>]*)>",raw0)}
ORDER={n:i for i,n in enumerate(meta)}
FILES={"ZL":"data/raw/zl/ZL3b-n.txt","IT":"replication/IT2a-n.txt"}
KINDS=["a","b","c","d","e","f","g"]; OUT={"f57v","f66r","f116v"}
def group(n):
    m=meta[n]; h=m.get("H"); i=m["I"]
    if h in("4","5"): return h
    if n=="f115r": return "3S"
    if n=="f1r": return "1H"
    if n in("f58r","f58v"): return "3x"
    if h=="2" and i in "TC": return "2TC"
    return (h or "?")+i
def sheet(n): m=meta[n]; return m.get("Q","")+m.get("B",n)
def clean(t):
    t=re.sub(r"<[^>]*>","",t); t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t); t=re.sub(r"@\d+;","?",t); return re.sub(r"[{}']","",t)
def load(f,mn=5,keep=lambda typ,page:typ[0]=="P" and page not in OUT):
    L=[];page=None;pn=0
    for l in open(FILES[f],encoding="utf8",errors="replace"):
        m=re.match(r"<(f[^.>,\s]+)>",l)
        if m: page=m[1]; pn=0; continue
        m=re.match(r"<(f[^>,]*),[@+*=&~/!]*(\w+)[^>]*>\s*(.*)",l)
        if not m or not keep(m[2],page): continue
        t=m[3]; top="<%>" in t; end="<$>" in t; pn=1 if top else pn+1
        q=[];b=[]
        for i,s in enumerate(re.split(r"<->",t)):
            w=[join(x) for x in re.split(r"[.,\s]+",clean(s)) if x]
            if i and q: b[-1]=1
            q+=w; b+=[0]*len(w)
        if q: L.append(dict(id=m[1],page=page,words=q,brk=b,top=top,end=end,raw=t.strip(),pos=pn,g=group(page),sh=sheet(page)))
    return [x for x in L if len(x["words"])>=mn]
def delnb(vocab):
    """pairs of ids one sign apart"""
    B=defaultdict(list)
    for i,w in enumerate(vocab):
        for k in {("s",j,w[:j]+w[j+1:]) for j in range(len(w))}: B[k].append(i)
        B[("w",w)].append(i)
        for k in {w[:j]+w[j+1:] for j in range(len(w))}: B[("w",k)].append(-i-1)
    P=set()
    for k,v in B.items():
        if k[0]=="s":
            for a in range(len(v)):
                for b in v[a+1:]: P.add((v[a],b))
        else:
            f=[x for x in v if x>=0]
            for x in f:
                for y in v:
                    if y<0: P.add((min(x,-y-1),max(x,-y-1)))
    return [(a,b) for a,b in P if a!=b]
class Txt:
    def __init__(s,L,simple=False,wide=False):
        s.L=L; n=len(L); s.n=n
        tok=[(i,j,w) for i,x in enumerate(L) for j,w in enumerate(x["words"])]; N=len(tok); s.N=N
        s.li=np.array([t[0] for t in tok]); s.M=max(len(x["words"]) for x in L); s.pad=np.full((n,s.M),N)
        for k,(i,j,_) in enumerate(tok): s.pad[i,j]=k
        W=[t[2] for t in tok]; s.ok=np.array(["?" not in w for w in W]+[False]); s.W=W
        gs=sorted({x["g"] for x in L}); s.gs=gs; cg=Counter(x["g"] for x in L); s.strat=np.array([x["g"] if cg[x["g"]]>=60 else "misc" for x in L])
        pages=list(dict.fromkeys(x["page"] for x in L)); blk={};blk12={}
        for g in gs:
            pp=[p for p in pages if any(x["page"]==p and x["g"]==g for x in L)] if len(gs)>1 else pages
            K=max(1,round(len(pp)/3)); K2=max(1,round(len(pp)/12))
            for z,p in enumerate(pp): blk[g,p]=0 if wide else min(z*K//len(pp),K-1); blk12[g,p]=0 if wide else min(z*K2//len(pp),K2-1)
        cls=[]
        for i,j,w in tok:
            x=L[i]; r=0 if j==0 else 2 if j==len(x["words"])-1 else 1
            b=blk12[x["g"],x["page"]] if x["top"] and r!=1 else blk[x["g"],x["page"]]
            cls.append((x["g"],b,x["top"],r))
        u={c:i for i,c in enumerate(dict.fromkeys(cls))}; s.cls=np.array([u[c] for c in cls]); s.role=np.array([c[3] for c in cls]); s.ttop=np.array([c[2] for c in cls])
        tg=np.array([gs.index(L[i]["g"]) for i in s.li]); s.tg=tg; tb=np.array([blk[L[i]["g"],L[i]["page"]] for i in s.li])
        # ids
        V=list(dict.fromkeys(W)); vid={w:i for i,w in enumerate(V)}; s.V=V; ids=np.array([vid[w] for w in W]); s.ids=np.append(ids,len(V))
        cnt=np.bincount(ids,minlength=len(V)); s.cnt=cnt
        # sign model, held out by sheet
        al="^$"+"".join(sorted({c for w in V for c in w})); A=len(al); ai={c:i for i,c in enumerate(al)}; s.al=al
        tri=[[ (0 if i<2 else ai[w[i-2]],0 if i<1 else ai[w[i-1]], ai[w[i]] if i<len(w) else 1) for i in range(len(w)+1)] for w in V]
        code=[np.array([a*A*A+b*A+c for a,b,c in t]) for t in tri]; sh=[x["sh"] for x in L]; tsh=np.array([sh[i] for i in s.li]); S=sorted(set(sh))
        good=s.ok[:-1]; C=defaultdict(lambda:np.zeros(A**3,np.float32))
        for k in np.where(good)[0]: np.add.at(C[tsh[k],tg[k]],code[ids[k]],1)
        G=[sum((v for (a,b),v in C.items() if b==g),np.zeros(A**3,np.float32)) for g in range(len(gs))]; tot=sum(G)
        s.bits=np.zeros((N,len(gs)))
        for S0 in S:
            own=[C[S0,g] if (S0,g) in C else 0 for g in range(len(gs))]; t3=(tot-sum(own)).reshape(A,A,A); t2=t3.sum(0); t1=t2.sum(0)
            p1=(t1+.5)/(t1+.5).sum(); p2=(t2+5*p1)/(t2.sum(1,keepdims=True)+5); p3=(t3+5*p2)/(t3.sum(2,keepdims=True)+5)
            ks=np.where(tsh==S0)[0]; un=np.unique(ids[ks])
            for g in range(len(gs)):
                c3=(G[g]-own[g]).reshape(A,A,A)
                if simple: c2=c3.sum(0); p=np.broadcast_to((c2+8*p2)/(c2.sum(1,keepdims=True)+8),(A,A,A))
                else: p=(c3+8*p3)/(c3.sum(2,keepdims=True)+8)
                lp=-np.log2(p).reshape(-1); val=np.zeros(len(V)); val[un]=[lp[code[i]].sum() for i in un]; s.bits[ks,g]=val[ids[ks]]
        ln=np.array([len(w) for w in W]); own=s.bits[np.arange(N),tg]; s.own=own; z=np.zeros(N)
        for g in range(len(gs)):
            m=(tg==g)&good
            if m.sum()<5: continue
            mu=own[m].mean(); lb=np.minimum(ln,9)
            e=np.zeros(N); 
            for q in range(1,10):
                k=m&(lb==q); allk=good&(lb==q)
                if allk.any(): gm=own[allk].mean(); e[k]=(own[k].sum()+10*gm)/(k.sum()+10)
            r=own-e; z[m]=r[m]/r[m].std()
        s.z=np.append(z*good,0)
        # one-offs: in no other line
        ll=defaultdict(set)
        for k in range(N): ll[ids[k]].add(s.li[k])
        s.hap=np.append(np.array([len(ll[i])==1 for i in ids])&good,False)
        s.llr=np.vstack([(own[:,None]-s.bits)*good[:,None],np.zeros(len(gs))]); 
        # big groups only as "other home"
        s.big=[g for g in range(len(gs)) if cg[gs[g]]>=60]
        # edges
        fs=np.array([ai[w[0]] for w in W]); ls=np.array([ai[w[-1]] for w in W]); s.edge=np.zeros(N+1)
        for role,sg in((0,fs),(2,ls)):
            m=(s.role==role)&good; 
            for k in np.where(m)[0]: pass
            Ct=defaultdict(lambda:np.zeros(A))
            for k in np.where(m)[0]:
                tp=s.ttop[k] if role==0 else False
                Ct["all",tp][sg[k]]+=1; Ct["g",tg[k],tp][sg[k]]+=1; Ct["s",tsh[k],tp][sg[k]]+=1; Ct["sg",tsh[k],tg[k],tp][sg[k]]+=1
            for k in np.where(m)[0]:
                tp=s.ttop[k] if role==0 else False
                a=Ct["all",tp]-Ct["s",tsh[k],tp]; a=(a+.3)/(a+.3).sum(); g=Ct["g",tg[k],tp]-Ct["sg",tsh[k],tg[k],tp]; p=(g+10*a)/(g.sum()+10); s.edge[k]=-np.log2(p[sg[k]])
        brk=np.array([b for x in L for b in x["brk"]]); s.pf=np.append(np.array([any(c in "pfPF" for c in w) for w in W])&good,False)
        s.m=np.append(np.array([w[-1]=="m" for w in W])&(s.role!=2)&(brk==0)&good,False)
        s.top=np.array([x["top"] for x in L]); s.g=np.array([gs.index(x["g"]) for x in L])
        def rate(f):  # per group x top, shrunk
            R=np.zeros((len(gs),2))
            for t in(0,1):
                al_=f[:-1][(s.ttop==t)&good].mean() if ((s.ttop==t)&good).any() else 0
                for g in range(len(gs)): k=(tg==g)&(s.ttop==t)&good; R[g,t]=(f[:-1][k].sum()+30*al_)/(k.sum()+30)
            return np.clip(R[s.g,s.top.astype(int)],1e-4,.98)
        s.rh,s.rp,s.rm=rate(s.hap),rate(s.pf),rate(s.m)
        # units
        U=Counter()
        un=[]
        for w in V: un.append({("has",c) for c in w}|{("starts",w[0]),("ends",w[-1])}|({("starts",w[:2]),("ends",w[-2:])} if len(w)>2 else set()))
        for i,q in enumerate(un):
            if "?" not in V[i]:
                for x in q: U[x]+=cnt[i]
        s.units=[x for x,c in U.items() if c>=30]; ux={x:i for i,x in enumerate(s.units)}
        X=np.zeros((len(V)+1,len(s.units)),np.int8)
        for i,q in enumerate(un):
            if "?" not in V[i]:
                for x in q:
                    if x in ux: X[i,ux[x]]=1
        s.X=X; XT=X[ids]; s.ur=np.zeros((n,len(s.units)))
        for g in range(len(gs)):
            for t in(0,1):
                k=(tg==g)&(s.ttop==t)&good
                if not k.any(): continue
                gr=XT[k].mean(0)
                for b in set(tb[k]):
                    q=k&(tb==b); r=(XT[q].sum(0)+20*gr)/(q.sum()+20)
                    lines=np.unique(s.li[q]); s.ur[lines]=r
        s.ur=np.clip(s.ur,1e-4,.995)
        # similarity
        nb=delnb(V); bad={i for i,w in enumerate(V) if "?" in w}; nb=[(a,b) for a,b in nb if len(V[a])>=3 and len(V[b])>=3 and a not in bad and b not in bad]
        D=np.zeros((len(V)+1,len(V)+1),np.int8); 
        for i in range(len(V)):
            if i not in bad: D[i,i]=2
        if nb: a,b=np.array(nb).T; D[a,b]=1; D[b,a]=1
        s.D=D; inf=-np.log2(cnt/N); r=np.array(nb,int).reshape(-1,2); gi=[i for i in range(len(V)) if i not in bad]
        s.Sg=sp.csr_matrix((np.r_[inf[gi],.25*(inf[r[:,0]]+inf[r[:,1]]),.25*(inf[r[:,0]]+inf[r[:,1]])],(np.r_[gi,r[:,0],r[:,1]],np.r_[gi,r[:,1],r[:,0]])),shape=(len(V),len(V)))
        # expected repeats per pair, by group, from 10 shuffles
        rng=np.random.default_rng(5); lam=np.zeros(n); 
        for _ in range(10): lam+=s.reps(s.perm(rng))[0]/10
        np_=s.pairs(); s.lam=np.zeros(n)
        for g in range(len(gs)): k=s.g==g; s.lam[k]=(lam[k].sum()+.02*200)/(np_[k].sum()+200)*np_[k]
        s.nn=None
    def pairs(s): n=s.ok[s.pad].sum(1); return n*(n-1)/2+np.maximum(n-1,0)
    def perm(s,rng):
        o=np.lexsort((rng.random(s.N),s.cls)); i=np.argsort(s.cls,kind="stable"); p=np.empty(s.N+1,int); p[i]=o; p[s.N]=s.N; return p
    def reps(s,p):
        w=s.ids[p[s.pad]]; q=s.D[w[:,:,None],w[:,None,:]].astype(float)/2; iu=np.triu(np.ones((s.M,s.M)),1); iu+=np.eye(s.M,k=1)
        return (q*iu).sum((1,2)),w
    def score(s,p=None,g=True):
        if p is None: p=np.arange(s.N+1)
        P=p[s.pad]; n=s.ok[P].sum(1); nn=np.maximum(n,1); T=np.zeros((s.n,7))
        T[:,0]=s.z[P].sum(1)/np.sqrt(nn)
        T[:,1]=-np.log10(np.maximum(binom.sf(s.hap[P].sum(1)-1,n,s.rh),1e-300))
        r,w=s.reps(p); T[:,2]=np.where(r>s.lam,r*np.log(np.maximum(r,1e-9)/s.lam)-r+s.lam,0)
        T[:,3]=s.edge[P].sum(1)-np.log2(np.maximum(binom.sf(s.pf[P].sum(1)-1,n,s.rp),1e-300))-np.log2(np.maximum(binom.sf(s.m[P].sum(1)-1,n,s.rm),1e-300))
        K=np.zeros((s.n,len(s.units)),np.int16)
        for j in range(s.M): K+=s.X[w[:,j]]
        a,b=np.where((K>=3)); v=-np.log10(np.maximum(binom.sf(K[a,b]-1,n[a],s.ur[a,b]),1e-300)); E=np.zeros((s.n,len(s.units))); E[a,b]=v; T[:,4]=E.max(1); s.uarg=E.argmax(1)
        F=s.llr[P].sum(1); F[np.arange(s.n),s.g]=-1e9; F=F[:,s.big]; T[:,5]=F.max(1) if len(s.big)>1 else 0; s.farg=[s.big[i] for i in F.argmax(1)] if len(s.big)>1 else None
        if g: T[:,6]=s.copy(p)
        return T
    def copy(s,p):
        w=s.ids[p[:-1]]; O=sp.csr_matrix((np.ones(s.N),(np.arange(s.N),w)),shape=(s.N,len(s.V)))
        R=sp.triu((O@s.Sg@O.T).tocsr(),1).tocoo(); i,j,v=R.row,R.col,R.data; k=s.li[i]!=s.li[j]; i,j,v=i[k].astype(np.int64),j[k].astype(np.int64),v[k]
        o=np.argsort((j-i)*(s.N+1)+i); i,j,v=i[o],j[o],v[o]
        same=np.r_[False,(np.diff(j-i)==0)&(s.li[i[1:]]==s.li[i[:-1]])&(s.li[j[1:]]==s.li[j[:-1]])]; gap=np.r_[0,np.diff(i)]; pen=np.where(same,6.*(gap-1),1e9)
        d=v.copy()
        for _ in range(16):
            nd=v+np.maximum(0,np.r_[0,d[:-1]]-pen)
            if np.array_equal(nd,d): break
            d=nd
        best=np.zeros(s.n); np.maximum.at(best,s.li[i],d); np.maximum.at(best,s.li[j],d)
        s.pairinfo=(i,j,d); return best
    def lucky(s,B=100,Bg=20,seed=1):
        rng=np.random.default_rng(seed); R=np.array([s.score(s.perm(rng),g=b<Bg) for b in range(B)]); s.R=R; s.Bg=Bg; s.B=B
    def E(s,T):
        """lines this strange expected in one lucky book"""
        o=np.zeros_like(T)
        for q in set(s.strat):
            m=s.strat==q
            for k in range(7):
                x=np.sort(s.R[:s.Bg if k==6 else s.B][:,m,k].ravel()); N=len(x); u=x[int(N*.995)]; ex=x[x>u]; mx=(ex-u).mean() if len(ex)>3 else 1e-9; pu=len(ex)/N
                c=N-np.searchsorted(x,T[m,k]-1e-9); pe=np.where(T[m,k]>u,pu*np.exp(-(T[m,k]-u)/max(mx,1e-9)),1); o[m,k]=np.where(c>=10,c/N,np.minimum(np.maximum(pe,1e-12),10/N))*s.n
        return o
