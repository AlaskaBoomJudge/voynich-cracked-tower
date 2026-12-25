import re,os,sys,random,unicodedata,itertools
import numpy as np
from collections import Counter
HERE=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(HERE,"..","..")+"/"
TX={"ch":"C","sh":"S","cth":"T","ckh":"K","cph":"P","cfh":"F"}
def norm(w):
    w=re.sub(r"[{}']","",w)
    for a in("cth","ckh","cph","cfh","ch","sh"): w=w.replace(a,TX[a])
    return w
ZL,IT="data/raw/zl/ZL3b-n.txt","replication/IT2a-n.txt"
def voynich(f,want=lambda h:"$I=S" in h, folio=r"f1(0[3-8]|1[1-6])[rv]"):
    """entries: (page, sheet, [lines of words]); unreadable words kept as None to hold their place"""
    pg=None;h="";E=[];new=True
    for l in open(R+f,encoding="utf8",errors="replace"):
        l=l.rstrip("\n"); m=re.match(r"<(f\w+)>\s*<!(.*)>",l)
        if m: pg,h=m[1],m[2]; new=True; continue
        m=re.match(r"<f\w+\.\w+,.P.>\s*(.*)",l)
        if not m or not want(h) or (folio and not re.fullmatch(folio,pg)): continue
        s=m[1]; beg="<%>" in s; s=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",s).replace("<->","."); s=re.sub(r"<[^>]*>","",s)
        w=[None if("?" in x or "@" in x) else norm(x) for x in re.split(r"[.,\s]+",s) if x]
        if not w: continue
        if beg or new: E.append((pg,int(re.search(r"\$B=(\d)",h)[1]) if "$B=" in h else 0,[]))
        new=False; E[-1][2].append(w)
    return E
def strip(E,lo=6,hi=90):
    """-> list of (page,sheet,tokens,top flag,rel place, line no) after removing edge words"""
    O=[]
    for pg,sh,L in E:
        n=sum(map(len,L));k=0;t=[];top=[];pos=[];ln=[]
        for i,l in enumerate(L):
            for j,w in enumerate(l):
                if 0<j<len(l)-1 and w: t.append(w);top.append(i==0);pos.append(k/max(1,n-1));ln.append(i)
                k+=1
        if lo<=len(t)<=hi: O.append((pg,sh,t,top,pos,ln))
    return O
def fams(w,voy):
    s={"W:"+w,"FL:"+w[0]+w[-1]}
    for k in(1,2,3):
        if len(w)>k: s|={f"P{k}:"+w[:k],f"S{k}:"+w[-k:]}
    s|={"C1:"+c for c in w}|{"C2:"+w[i:i+2] for i in range(len(w)-1)}
    if voy:
        for c in "ie":
            r=max((len(x) for x in re.findall(c+"+",w)),default=0)
            if r: s.add(f"R:{c}{r}")
        g=[c for c in w if c in "ktpfTKPF"]
        if g: s.add("G:"+g[0]+w[-1])
    return s
FIX={"daiin":lambda w:w=="daiin","aiin":lambda w:w=="aiin","-aiin":lambda w:w.endswith("aiin"),"-ain/-aiin":lambda w:w.endswith("ain") or w.endswith("aiin")}
SPL=[tuple(c) for c in itertools.combinations(range(6),3)]
def run(E,voy=True,K=1000,seed=0,mode="word",stat="one",detail=False,sheets=None):
    rng=np.random.default_rng(seed); O=strip(E); n=len(O); sh=sorted({o[1] for o in O}); six=np.array([sh.index(o[1]) for o in O]); ns=len(sh)
    tok=[w for o in O for w in o[2]]; ent=np.repeat(np.arange(n),[len(o[2]) for o in O]); top=np.array([x for o in O for x in o[3]])
    V=sorted(set(tok)); C=Counter()
    F=[fams(w,voy) for w in V]; cnt=Counter(tok)
    for w,s in zip(V,F):
        for f in s: C[f]+=cnt[w]
    names=[f for f,c in C.items() if .3*n<=c<=2*n and not(voy and set(f.split(":")[1])&set("pfPF"))]
    ix={f:i for i,f in enumerate(names)}; nf=len(names); A=np.zeros((len(V),nf+4),np.float32)
    for i,s in enumerate(F):
        for f in s:
            if f in ix: A[i,ix[f]]=1
        for j,g in enumerate(FIX.values()): A[i,nf+j]=g(V[i])
    # merge identical families
    vi={w:i for i,w in enumerate(V)}; M=A[[vi[w] for w in tok]]
    if nf:
        _,u=np.unique((M[:,:nf].T@np.random.default_rng(1).random((len(tok),2))).round(6),axis=0,return_index=True); u=np.sort(u); M=np.hstack([M[:,u],M[:,nf:]]); names=[names[i] for i in u]; nf=len(u)
    # shuffle blocks: three neighbours on a page
    blk=np.zeros(n,int);b=-1;last=None;pages={}
    for i,o in enumerate(O): pages.setdefault(o[0],[]).append(i)
    for p,I in pages.items():
        g=max(1,round(len(I)/3)); 
        for q in np.array_split(I,g): b+=1; blk[q]=b
    key=blk[ent]*2+top
    base=np.argsort(key,kind="stable"); start=np.r_[0,np.cumsum([len(o[2]) for o in O])[:-1]]
    ln=np.array([x for o in O for x in o[5]])
    def shuf():
        if mode=="word":
            r=np.lexsort((rng.random(len(tok)),key)); p=np.empty(len(tok),int); p[base]=r; return np.add.reduceat(M[p],start,axis=0)
        # whole lines change entry; only non-top lines move, among entries of a block, each entry keeping its number of lines
        e=ent.copy(); lid=ent*1000+ln; ul,inv=np.unique(lid,return_inverse=True); le=ul//1000; lb=blk[le]*2+(ul%1000==0); o1=np.argsort(lb,kind="stable"); o2=np.lexsort((rng.random(len(ul)),lb)); ne=le.copy(); ne[o2]=le[o1]
        c=np.zeros((n,M.shape[1]),np.float32); lt=np.add.reduceat(M,np.unique(inv,return_index=True)[1],axis=0); np.add.at(c,ne,lt); return c
    sm=np.zeros((ns,n),np.float32); sm[six,np.arange(n)]=1
    N=np.zeros((K+1,ns,M.shape[1]),np.float32); T=None
    mu=None
    for k in range(K+1):
        c=np.add.reduceat(M,start,axis=0) if k==0 else shuf()
        if k==0: T=sm@c; c0=c
        N[k]=sm@((c==1).astype(np.float32)) if stat=="one" else -(sm@((c-c0.mean(0))**2))
    ne=sm.sum(1)
    spl=SPL if ns==6 else [tuple(c) for c in itertools.combinations(range(ns),ns//2)]
    def z(S):
        x=N[:,S,:].sum(1); return (x-x[1:].mean(0))/np.maximum(x[1:].std(0),.5)
    H=np.zeros((K+1,len(spl)));ch=[]
    for i,S in enumerate(spl):
        B=[s for s in range(ns) if s not in S]; m=T[list(S)].sum(0)/ne[list(S)].sum(); ok=(m>=.4)&(m<=1.6); ok[nf:]=False
        za,zb=z(list(S)),z(B); za[:,~ok]=-99; j=za.argmax(1); H[:,i]=zb[np.arange(K+1),j]; ch.append(names[j[0]])
    s=H.mean(1); p=(1+(s[1:]>=s[0]).sum())/(K+1); za=z(list(range(ns)))
    fx={f:(za[0,nf+j],(1+(za[1:,nf+j]>=za[0,nf+j]).sum())/(K+1),T[:,nf+j].sum()/n) for j,f in enumerate(FIX)} if voy else {}
    best=np.argsort(-za[0,:nf])[:8]
    r=dict(n=n,words=len(tok),nf=nf,score=float(s[0]),p=float(p),nullsd=float(s[1:].std()),z=float((s[0]-s[1:].mean())/s[1:].std()),chosen=Counter(ch).most_common(4),fixed=fx,top=[(names[i],round(float(za[0,i]),2),round(float(T[:,i].sum()/n),2),round(float((c0[:,i]==1).mean()),2),round(float(N[1:,:,i].sum(1).mean()/n),2)) for i in best])
    if detail: r.update(O=O,persheet={names[i]:((N[0,:,i]-N[1:,:,i].mean(0))/np.maximum(N[1:,:,i].std(0),.5)).round(2).tolist() for i in best[:4]})
    return r
