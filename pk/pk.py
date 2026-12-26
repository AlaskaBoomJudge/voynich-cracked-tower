import json,sys,numpy as np
from collections import Counter,defaultdict
sys.path.insert(0,"choice")
D=json.load(open("tinyai/zl.json")); META=D["meta"]
def load(src,h):
    if src=="ZL": P=[(n,[(w,t) for w,t,e in L]) for n,L in D["PG"]]
    else:
        import base; P=[(n,[(x["w"],x["top"]) for x in L]) for n,L in base.load("IT")]
    out=[]
    for n,L in P:
        if META.get(n,{}).get("H")!=h: continue
        G=dict(n=n,s=META[n]["Q"]+META[n]["B"],top=[],low=[])
        for w,t in L:
            m=len(w)
            G["top" if t else "low"].append([(x,min(2,3*i//m)) for i,x in enumerate(w) if 0<i<m-1 and "?" not in x])
        out.append(G)
    return out
P_="pf"
def left(w,i): return "^" if i==0 else "^o" if w[:i]=="o" else "qo" if w[:i]=="qo" else "x"
def right(w,i): return "$" if i+1==len(w) else w[i+1] if w[i+1] in "CSeaoy" else "x"
def slots(w,ch): return [(left(w,i),right(w,i)) for i,c in enumerate(w) if c in ch]
SL=[(a,b) for a in("^","^o","qo","x") for b in "CSeaoyx$"]; SI={s:i for i,s in enumerate(SL)}
CS=np.array([b in "CS" for a,b in SL])
def vec(W,ch):
    v=np.zeros(len(SL))
    for w in W:
        for s in slots(w,ch): v[SI[s]]+=1
    return v
class Set:
    """per page: expected and seen slot vectors for k,t; p vector. Per sheet: word lists."""
    def __init__(s,G,pp=P_):
        s.G=[g for g in G if sum(map(len,g["top"])) and sum(map(len,g["low"]))>=10]; s.pp=pp; s.sh=list(dict.fromkeys(g["s"] for g in s.G)); six={x:i for i,x in enumerate(s.sh)}
        s.six=np.array([six[g["s"]] for g in s.G]); s.E={};s.O={};s.R={}
        T=[[x for l in g["top"] for x in l] for g in s.G]; L=[[x for l in g["low"] for x in l] for g in s.G]
        s.T=[[w for w,b in t] for t in T]; s.L=[[w for w,b in l] for l in L]; s.nT=np.array(list(map(len,s.T)))
        for c in "kt":
            E=[];O=[];R=[]
            for t,l in zip(T,L):
                e=np.zeros(len(SL)); al=vec([w for w,_ in l],c)/len(l)
                for b in range(3):
                    n=sum(x[1]==b for x in t); lb=[w for w,q in l if q==b]
                    e+=n*(vec(lb,c)/len(lb) if len(lb)>=8 else al)
                E.append(e);O.append(vec([w for w,_ in t],c));R.append(al.sum())
            s.E[c]=np.array(E);s.O[c]=np.array(O);s.R[c]=np.array(R)
        s.p=np.array([vec(t,pp) for t in s.T])
        s.lowp=np.array([vec(l,pp).sum()/len(l) for l in s.L])
        s.cnt=defaultdict(Counter)
        for i,l in enumerate(s.L):
            for w in l: s.cnt[w][s.six[i]]+=1
        s.words()
    def known(s,w,sh): c=s.cnt.get(w); return bool(c) and any(k!=sh for k in c)
    def words(s):
        s.pw=[(i,w,j) for i,t in enumerate(s.T) for w in t if sum(c in s.pp for c in w)==1 for j in [next(j for j,c in enumerate(w) if c in s.pp)]]
        s.kw={c:[(i,w,w.index(c)) for i,t in enumerate(s.T) for w in t if w.count(c)==1 and not set(w)&set("pf")] for c in "kt"}
        s.SG=list("ktdlrsCSToaeynK")+[""]
        s.PK=np.array([[s.known(w[:j]+z+w[j+1:],s.six[i]) for z in s.SG] for i,w,j in s.pw],float).reshape(-1,len(s.SG)); s.ps=np.array([s.six[i] for i,_,_ in s.pw]); s.psl=np.array([SI[(left(w,j),right(w,j))] for i,w,j in s.pw])
        s.HK={c:(np.array([s.known(w,s.six[i]) for i,w,j in s.kw[c]],float),np.array([s.six[i] for i,_,_ in s.kw[c]]),np.array([SI[(left(w,j),right(w,j))] for i,w,j in s.kw[c]],int)) for c in "kt"}
    def m(s,wt=None):
        """all measures under sheet weights"""
        if wt is None: wt=np.ones(len(s.sh))
        g=wt[s.six]; r={}; p=g@s.p; P=max(p.sum(),1); n=g@s.nT
        for c in "kt":
            E=g@s.E[c]; O=g@s.O[c]
            r["room_"+c]=np.minimum(p,E).sum()/P; r["miss_"+c]=(E-O).sum()/P; r["missC_"+c]=(E-O)[CS].sum()/max(p[CS].sum(),1); r["missX_"+c]=(E-O)[~CS].sum()/max(p[~CS].sum(),1)
            r["thin_"+c]=E.sum()/n
            v,sx,sl=s.HK[c]; w=wt[sx] if len(sx) else np.zeros(0); q=np.bincount(sl,w*v,len(SL)); d=np.bincount(sl,w,len(SL)); 
            pp=np.bincount(s.psl,wt[s.ps],len(SL)); u=d>=1; r["hid_"+c]=(pp[u]*q[u]/d[u]).sum()/max(pp[u].sum(),1); r["cover_"+c]=pp[u].sum()/max(pp.sum(),1)
        w=wt[s.ps]; kn=(w@s.PK)/max(w.sum(),1)
        for z,x in zip(s.SG,kn): r["as_"+(z or "nothing")]=x
        r["k_lead"]=kn[0]-max(kn[1:]); r["P"]=P; return r
    def boot(s,B=1000,seed=0):
        rg=np.random.default_rng(seed); n=len(s.sh); X=[s.m(np.bincount(rg.integers(0,n,n),minlength=n).astype(float)) for _ in range(B)]
        return {k:np.array([x[k] for x in X]) for k in X[0]}
    def page(s,B=1000,seed=0):
        """tests 4 and 5; shuffles whole pages"""
        rg=np.random.default_rng(seed); n=len(s.G); LS=[set(l) for l in s.L]; N=np.array([len(l) for l in s.L]); o={}
        for nm,W in (("p>k",[(i,w[:j]+"k"+w[j+1:]) for i,w,j in s.pw]),("p>t",[(i,w[:j]+"t"+w[j+1:]) for i,w,j in s.pw]),("true k",[(i,w) for i,w,j in s.kw["k"]]),("true t",[(i,w) for i,w,j in s.kw["t"]])):
            M=np.zeros((n,n)); 
            for i,w in W: M[i]+=[w in x for x in LS]
            a=np.trace(M); q=[M[np.arange(n),rg.permutation(n)].sum() for _ in range(B)]; o[nm]=(len(W),a,np.mean(q),(a-np.mean(q))/(np.std(q)+1e-9))
        x=s.p.sum(1); 
        def ll(rate):
            lam=s.nT*(rate*N+5*np.average(rate,weights=N))/(N+5); lam=lam*x.sum()/lam.sum(); return (x*np.log(lam)-lam).sum()
        for c in "kt":
            a=ll(s.R[c]); b=[ll(s.R[c][rg.permutation(n)]) for _ in range(B)]; o["rate "+c]=(a,np.mean(b),(a-np.mean(b))/np.std(b),np.mean(np.array(b)>=a))
        return o
def plant(G,kind,seed,real):
    """low lines play top line. real = Set of the real text (amount and slot taste of p)"""
    rg=np.random.default_rng(seed); out=[]; npw=[w for t in real.T for w in t if set(w)&set("pf")]; per=[]
    for g in G:
        nt=len(g["top"]); low=[[x for x in l if not set(x[0])&set("pf")] for l in g["low"]]
        nt=min(nt,len(low)//2)
        if nt==0: continue
        ix=set(rg.choice(len(low),nt,replace=False)); out.append(dict(n=g["n"],s=g["s"],top=[list(low[i]) for i in ix],low=[low[i] for i in range(len(low)) if i not in ix]))
    frac=real.p.sum()/real.nT.sum(); n=sum(len(l) for g in out for l in g["top"]); want=int(round(frac*n)); sites=[]
    taste=real.p.sum(0)
    for gi,g in enumerate(out):
        for li,l in enumerate(g["top"]):
            for wi,(w,b) in enumerate(l):
                if kind=="N": sites.append((gi,li,wi,0,1.)); continue
                for i,c in enumerate(w):
                    if c in "kt": sites.append((gi,li,wi,i,c))
    if kind=="N":
        for q in rg.choice(len(sites),want,replace=False):
            a,b,c,_,_=sites[q]; out[a]["top"][b][c]=(npw[rg.integers(len(npw))],out[a]["top"][b][c][1])
        return out,want
    def pick(ch,k,tas):
        S=[s for s in sites if s[4]==ch]; k=min(k,len(S))
        if tas:
            sl=[SI[(left(w,s[3]),right(w,s[3]))] for s in S for w in [out[s[0]]["top"][s[1]][s[2]][0]]]; av=np.bincount(sl,minlength=len(SL)); pr=np.array([(taste[z]+.3)/av[z] for z in sl]); 
        else: pr=np.ones(len(S))
        for q in rg.choice(len(S),k,replace=False,p=pr/pr.sum()):
            a,b,c,i,_=S[q]; w,z=out[a]["top"][b][c]; out[a]["top"][b][c]=(w[:i]+"p"+w[i+1:],z)
        return k
    d={"K":[("k",want,0)],"Ks":[("k",want,1)],"M":[("k",want//2,0),("t",want-want//2,0)],"Ms":[("k",want//2,1),("t",want-want//2,1)],"T":[("t",want,0)]}[kind]
    return out,sum(pick(*x) for x in d)
KEY=["room_k","room_t","as_k","hid_k","as_t","hid_t","as_nothing","k_lead","miss_k","thin_k","miss_t","missC_k","missX_k"]
