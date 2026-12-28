"""Shorthand Latin mixed with filler? Rules in PROTOCOL.md. First gen.py 88 (GPU: Jackdaw pages) and t2.cs compiled to t2.exe.
 run.py known N PART   PART=build or kept: score texts with known answers, N processes -> cache/known.jsonl
 run.py table PART     how often each planted case is found
 run.py voynich        only after table_kept.txt is saved"""
import sys,json,re,os,zlib,subprocess; import numpy as np; from collections import Counter,defaultdict; from scipy import stats,sparse
sys.path[:0]=["oneword","cleancore","shorthand"]; from run import base as _b
C_="mixlatin/cache/"; BL=["A plants","A jars","B plants","B bathing","B stars"]
# ---------- texts with known answers
def base(f): 
    L=_b(f)
    for x in L: x["bad"]=["U" in y or w=="?" for w,y in zip(x["w"],x["why"])]
    return L
_m={}
def memo(k,f):
    if k not in _m: _m[k]=f()
    return _m[k]
def jackdaw(i):
    J=memo("J",lambda:json.load(open(C_+"jackdaw.json")))[i]; c=Counter(); o=[]
    for x in memo("ZL",lambda:base("ZL")): o.append(dict(x,w=list(J[x["p"]][c[x["p"]]]))); c[x["p"]]+=1
    return o
def kestrel(i):
    """Kestrel's pages (style A plants, stars) in its own layout; the rest of the book from Jackdaw text i"""
    from run import cv
    def load():
        T=[{} for _ in range(64)]
        for d in("A1","A2","B1","B2"):
            for b,k in enumerate(("entries/kestrel","rematches/deal1/kestrel","rematches/deal2/kestrel")):
                for j,t in enumerate(open(f"astra_llm/{k}.{d}.txt",encoding="utf8").read().split("@text ")[1:]):
                    n=b*40+j if b==0 else 40+(b-1)*12+j
                    if n<64:
                        for q in t.split("@page ")[1:]:
                            l=q.split("\n"); T[n][l[0]]=[(r[0]=="P",[cv(re.sub(r"\{|\}|@\d+;?|[^a-z]","",w)) or "o" for w in r[2:].split()]) for r in l[1:] if r[:2] in("P ","L ")]
        return T
    K=memo("K",load)[i]; o=[]; done=set()
    for x in jackdaw(i):
        if x["p"] not in K: o.append(x); continue
        if x["p"] in done: continue
        done.add(x["p"]); o+=[dict(p=x["p"],s=x["s"],b=x["b"],l=j,top=t,w=list(w),bad=[False]*len(w),why=[""]*len(w)) for j,(t,w) in enumerate(K[x["p"]])]
    return o
def groups(L,win=None):
    """shuffle groups. win=None: page and place in line. win=5: also within 5 neighboring lines; paragraph top lines apart"""
    g=[]; nt=defaultdict(int)
    for x in L:
        n=len(x["w"]); b=0
        if win: b=-1 if x["top"] else nt[x["p"]]//win; nt[x["p"]]+=not x["top"]
        g+=[(x["p"],b,99 if j==n-1 and j else j) for j in range(n)]
    u={k:i for i,k in enumerate(dict.fromkeys(g))}; return np.array([u[k] for k in g])
def perm(gr,o0,r): p=np.empty(len(gr),int); p[o0]=np.lexsort((r.random(len(gr)),gr)); return p
def shuffled(L,seed):
    r=np.random.default_rng(seed); g=groups(L); p=perm(g,np.argsort(g,kind="stable"),r); W=[w for x in L for w in x["w"]]; B=[b for x in L for b in x["bad"]]; o=[]; k=0
    for x in L: n=len(x["w"]); o.append(dict(x,w=[W[a] for a in p[k:k+n]],bad=[B[a] for a in p[k:k+n]])); k+=n
    return o
REC=["Marks 100%","Cut to 3 letters","First 2 + last","Note-taker (all, half)","Notary (100 words, cut 4)","Marks + half vowels"]
BOOK={"build":["latin_herbarium_egerton747","latin_michael_scot_liber_introductorius"],"kept":["latin_platearius_practica","latin_bacon_secretum_secretorum"]}
def latin(part,i,n):
    import texts as TX,recipes as RC; W=memo(BOOK[part][i%2],lambda:TX.norm(open("data/raw/medieval_books/"+BOOK[part][i%2]+".txt",encoding="utf8",errors="ignore").read()))
    a=1000+int(np.random.default_rng(i+5000).integers(max(1,len(W)-n-1000))); W=W[a:a+n]; assert len(W)==n,(len(W),n); return RC.shorten(W,dict(RC.G1)[REC[(i//2)%6]],i)
def look(S,how,seed):
    """how=own: letter for letter, commonest letter = commonest Voynich sign. how=voy: every different shortened word gets one fixed word drawn from a chain of Voynich signs (memory of two signs), no two alike"""
    Z=memo("ZL",lambda:base("ZL")); V=[w for x in Z for w,b in zip(x["w"],x["bad"]) if not b]
    if how=="own":
        s=[c for c,k in Counter("".join(V)).most_common() if c!="?"]; m={c:s[min(i,i if i<len(s) else 12+i%(len(s)-12))] for i,(c,_) in enumerate(Counter("".join(S)).most_common())}; return ["".join(m[c] for c in w) for w in S]
    def ch():
        n=defaultdict(Counter)
        for w in V:
            q="^^"+w+"$"
            for i in range(2,len(q)): n[q[i-2:i]][q[i]]+=1
        return {k:(list(c),np.cumsum(list(c.values()))/sum(c.values())) for k,c in n.items()}
    n=memo("chain",ch); r=np.random.default_rng(seed+77); used=set(); m={}
    for w in S:
        while w not in m:
            q="^^"
            while q[-1]!="$" and len(q)<16: a,c=n[q[-2:]]; q+=a[int(np.searchsorted(c,r.random()))]
            v=q[2:].rstrip("$")
            if v not in used: used.add(v); m[w]=v
    return [m[w] for w in S]
def plant(L,share,mix,how,part,i):
    r=np.random.default_rng(zlib.crc32(f"{share}{mix}{how}{part}{i}".encode())); N=sum(len(x["w"]) for x in L); m=np.zeros(N,bool)
    if share==1: m[:]=1
    elif mix=="one": m=r.random(N)<share
    elif mix=="runs":
        k=0; g=5.5*(1-share)/share
        while k<N: k+=r.geometric(1/(g+1))-1; n=int(r.integers(3,9)); m[k:k+n]=1; k+=n
    else: m=np.repeat(r.random(len(L))<share,[len(x["w"]) for x in L])
    S=look(latin(part,i,int(m.sum())),how,i); o=[];k=a=0
    for x in L:
        w=list(x["w"]); b=list(x["bad"]); q=[False]*len(w)
        for j in range(len(w)):
            if m[k] and not b[j]: w[j]=S[a]; q[j]=True
            a+=m[k]; k+=1
        o.append(dict(x,w=w,bad=b,real=q))
    return o
CASES=[(f,h,s,x) for f in("writers","shuffled") for h in("own","voy") for s in(.1,.25,.5) for x in("one","runs","lines")]+[("none",h,1,"all") for h in("own","voy")]
def names(part):
    k0,n,m=(0,4,40) if part=="build" else (40,12,24); o=[("ref" if part=="build" else "null",w,i) for w in("jackdaw","kestrel") for i in range(k0,k0+m)]+[("null","shuffled",i) for i in range(k0,k0+20)]
    return o+[("case",*c,i) for i in range(k0,k0+n) for c in CASES]
def make(n,part):
    Z=memo("ZL",lambda:base("ZL")); wr=lambda i:(jackdaw if i%2 else kestrel)(i)
    if n[0]!="case": return jackdaw(n[2]) if n[1]=="jackdaw" else kestrel(n[2]) if n[1]=="kestrel" else shuffled(Z,9000+n[2])
    _,f,h,s,x,i=n; return plant(wr(i//2*2+(i//12+i)%2) if f=="writers" else shuffled(Z,i) if f=="shuffled" else Z,s,x,h,part,i)
# ---------- the three tests
def prep(L):
    W=[w for x in L for w in x["w"]]; bad=np.array([b or "?" in w for x in L for w,b in zip(x["w"],x["bad"])]); C=Counter(w for w,b in zip(W,bad) if not b); T=[w for w,_ in C.most_common()]; ix={w:i for i,w in enumerate(T)}
    ty=np.array([-1 if b else ix[w] for w,b in zip(W,bad)]); n=np.array([len(x["w"]) for x in L]); li=np.repeat(np.arange(len(L)),n); f=lambda k:np.unique([x[k] for x in L],return_inverse=True)[1][li]
    sh=f("s"); b=f("b"); H=[]
    for q in range(3):
        r=np.random.default_rng(100+q); h=np.zeros(sh.max()+1,int); k=0
        for c in range(b.max()+1):
            for i in r.permutation(np.unique(sh[b==c])): h[i]=k%2; k+=1
        H.append(h)
    pg=f("p"); return dict(T=T,cnt=np.array([C[w] for w in T]),ty=ty,li=li,sh=sh,b=b,pg=pg,H=H,start=np.r_[0,np.cumsum(n)[:-1]])
def feats(d,k):
    """word types as numbers. 0: the 200 commonest words themselves; 1: spelling (signs, first, last, last two, length)"""
    T,c=d["T"],d["cnt"]
    if k==0: F=np.zeros((len(T),200)); i=np.arange(min(200,len(T))); F[i,i]=1/np.sqrt(c[i]/c.sum()); return F
    A=[c_ for c_,_ in Counter("".join(T)).most_common(22)]; e=[x for x,_ in Counter(w[-2:] for w in T).most_common(12)]
    F=np.array([[w.count(a) for a in A]+[w[0]==a for a in A[:14]]+[w[-1]==a for a in A[:8]]+[w[-2:]==x for x in e]+[len(w)] for w in T],float); p=c/c.sum(); F-=p@F; S=(F*p[:,None]).T@F; v,U=np.linalg.eigh(S+np.eye(len(S))*.02*np.trace(S)/len(S)); return F@U/np.sqrt(v)
def test1(d,n,r,nt=10):
    ty=np.where(d["ty"]<0,len(d["T"]),d["ty"]); gr=groups(d["L"],5); o0=np.argsort(gr,kind="stable"); nl=len(d["start"]); lsh=d["sh"][d["start"]]; pg=d["pg"]; N=len(ty); FF=[np.vstack([feats(d,k),0*feats(d,k)[:1]]) for k in(0,1)]; hs=[(h,s) for h in d["H"] for s in(0,1)]
    same=[np.r_[pg[g:]==pg[:-g],np.zeros(g,bool)] for g in(1,2,3)]
    c0=(d["H"][0]*4+d["H"][1]*2+d["H"][2]); tc,lc=c0[d["sh"]],c0[lsh]; pick=[[c for c in range(8) if (c>>(2-q)&1)==s] for q in range(3) for s in(0,1)]; F1=FF[1]; f0=np.diag(FF[0][:200,:200])
    def mom(t):
        """moments in 8 cells of sheets, then summed into the 6 halves"""
        o=[]; g200=t<200; A=[]
        M=np.bincount(d["li"][g200]*200+t[g200],minlength=nl*200).reshape(nl,200).astype(np.float32); A.append([M[lc==c].T@M[lc==c] for c in range(8)]); q=np.zeros(8*40000)
        for g in(1,2,3): i=np.flatnonzero(same[g-1]&g200&np.r_[g200[g:],np.zeros(g,bool)]); q+=np.bincount(tc[i]*40000+t[i]*200+t[i+g],minlength=320000)
        q=q.reshape(8,200,200); A.append(q+q.transpose(0,2,1)); A=[[x*f0*f0[:,None] for x in y] for y in A]
        X=F1[t]; Y=np.add.reduceat(X,d["start"]); A.append([Y[lc==c].T@Y[lc==c] for c in range(8)]); S=sum(np.vstack([X[g:],0*X[:g]])*same[g-1][:,None] for g in(1,2,3)); q=[X[tc==c].T@S[tc==c] for c in range(8)]; A.append([x+x.T for x in q])
        return [sum(y[c] for c in p) for y in A for p in pick]
    R=mom(ty); Q=[0]*len(R)
    for _ in range(nt): Q=[a+b/nt for a,b in zip(Q,mom(ty[perm(gr,o0,r)]))]
    U=[np.linalg.eigh(a-b)[1][:,-1] for a,b in zip(R,Q)]; P=[(FF[f]@np.array(U[f*12+sc*6:f*12+sc*6+6]).T,sc) for f in(0,1) for sc in(0,1)]; te=np.array([h[d["sh"]]!=s for h,s in hs]).T; lte=np.array([h[lsh]!=s for h,s in hs]).T; ss=np.flatnonzero(np.r_[True,lsh[1:]!=lsh[:-1]]); sst=d["start"][ss]; sid=lsh[ss]; nS=lsh.max()+1; O=np.zeros((n+1,4,6,nS))
    for b in range(n+1):
        t=ty[perm(gr,o0,r)] if b else ty
        for v,(E,sc) in enumerate(P):
            x=E[t]
            if sc==0: q=np.add.reduceat(np.add.reduceat(x,d["start"])**2*lte,ss)
            else: q=np.add.reduceat(sum(np.vstack([x[g:],0*x[:g]])*same[g-1][:,None] for g in(1,2,3))*x*te,sst)
            np.add.at(O[b,v].T,sid,q)
    S=O.sum(3); m,s=S[1:].mean(0),S[1:].std(0)+1e-9; z=((S-m)/s).sum(2); per=((O[0]-O[1:].mean(0))/s[...,None]).sum(1); 
    return ((z[0]-z[1:].mean(0))/z[1:].std(0)).tolist(),(per.mean(1)/per.std(1,ddof=1)*np.sqrt(nS)).tolist()
def test2(d,n,nl,seed,starts=-8,K=300):
    f=f"{C_}t2_{os.getpid()}.txt"; ty=np.where(d["ty"]<K,d["ty"],-1); X=[[K,n,nl,starts,seed],ty,d["pg"],d["sh"],groups(d["L"])]+d["H"]; open(f,"w").write("\n".join(" ".join(map(str,x)) for x in X)); out=subprocess.run([os.path.abspath("mixlatin/t2.exe"),f],capture_output=True,text=True,check=True).stdout; os.remove(f); A=[];B=[];per=[];Rs=[]
    for l in out.splitlines():
        p=l.split(" | "); h=p[0].split(); s=[float(h[4]),float(h[5])]; z=np.array([[float(x) for x in p[1].split()],[float(x) for x in p[2].split()]]); m,sd=z.mean(1),z.std(1)+1e-9; Z=np.c_[(s-m)/sd,(z-m[:,None])/sd[:,None]]
        if h[0]=="R": A.append(Z); per.append(np.array([float(x) for x in p[3].split()])/sd[0]); Rs.append([c=="1" for c in p[4]])
        else: B.append(Z[:,0])
    A=np.array(A); z=A.sum(0); z=(z[:,0]-z[:,1:].mean(1))/z[:,1:].std(1); B=np.array(B); t=(A[:,:,0].mean(0)-B.mean(0))/(B.std(0,ddof=1)*np.sqrt(1/6+1/len(B))); per=np.sum(per,0); return z.tolist(),(per.mean()/per.std(ddof=1)*np.sqrt(len(per))).item(),t.tolist(),np.mean(Rs,0)
def near(T):
    D=defaultdict(list)
    for i,w in enumerate(T):
        for k in {w[:j]+"_"+w[j+1:] for j in range(len(w))}: D[k].append(i)
        for k in {w[:j]+"_"+w[j:] for j in range(len(w)+1)}: D[k].append(i)
    E=set()
    for v in D.values():
        if len(v)<400: E.update((a,b) for a in v for b in v if a!=b)
    a,b=np.array(sorted(E)).T; return sparse.csr_matrix((np.ones(len(a)),(a,b)),(len(T),len(T)))
def test3(d,Rm,r,mn=8):
    nT=len(d["T"]); E=memo2=near(d["T"]); g=d["ty"]>=0; ty,pg,sh,b=d["ty"][g],d["pg"][g],d["sh"][g],d["b"][g]; ln=np.array([len(w) for w in d["T"]]); nP=pg.max()+1; q=ty[:,None]; hit=np.zeros(len(ty))
    code=E.tocoo(); keys=np.sort(code.row.astype(np.int64)*nT+code.col)
    for k in range(1,11): x=np.r_[np.zeros(k,np.int64),ty[k:].astype(np.int64)*nT+ty[:-k]]; ok=np.r_[np.zeros(k,bool),pg[k:]==pg[:-k]]; j=np.minimum(np.searchsorted(keys,x),len(keys)-1); hit+=(keys[j]==x)&ok
    ns=sh.max()+1; J=[np.ones(len(ty),bool)]+[sh%8!=k for k in range(8)]; out=[]
    for m in J:
        M=sparse.csr_matrix((np.ones(m.sum()),(ty[m],pg[m])),(nT,nP)).toarray(); c=M.sum(1); use=c>=mn; n=M.sum(0); pb=np.zeros(nP,int); pb[pg]=b; obs=(M*(M-1)).sum(1); ex=np.zeros(nT)
        for k in range(b.max()+1): i=pb==k; cb=M[:,i].sum(1); ex+=cb*(cb-1)*((n[i]/max(1,n[i].sum()))**2).sum()
        burst=np.log((obs+1)/(ex+1)); nb=E@c; nr=np.log(nb+1); NB=E@M; fo=np.log((np.bincount(ty[m],hit[m],nT)+1)/((M*NB*10/np.maximum(n,1)).sum(1)+1)); u=np.flatnonzero(use); lc=np.log(c[u]); sa=(M[:,pb==0].sum(1)+M[:,pb==1].sum(1))[u]/c[u]; l=np.clip(ln[u],1,9); X=np.c_[np.ones(len(u)),lc,lc**2,sa,sa**2,(l[:,None]==np.unique(l)[None,1:])]
        Y=[]
        for y in(burst,nr,fo): y=y[u]-X@np.linalg.lstsq(X,y[u],rcond=None)[0]; Y.append((y-y.mean())/y.std())
        Y=np.array(Y); R=lambda Y:(Y[1]*Y[2]-Y[0]*Y[1]-Y[0]*Y[2]).mean(); ax=Y[1]+Y[2]-Y[0]; ax=(ax-ax.mean())/ax.std(); mu,s2,w=np.array([-1.,1.]),.5,np.array([.5,.5])
        for _ in range(60 if m.all() else 0): e=w*np.exp(-(ax[:,None]-mu)**2/2/s2)/np.sqrt(s2)+1e-300; h=e/e.sum(1,keepdims=True); w=h.mean(0); mu=(h*ax[:,None]).sum(0)/h.sum(0); s2=max(.05,(h*(ax[:,None]-mu)**2).sum()/len(ax))
        lr=float(np.log(e.sum(1)).sum()+len(ax)/2) if m.all() else 0; i=u<len(Rm); a3=-float(np.corrcoef(ax[i],Rm[u[i]])[0,1]) if Rm[u[i]].std()>0 else 0; out.append([R(Y),a3])
        if m.all(): s0=[R(np.array([y[r.permutation(len(y))] for y in Y])) for _ in range(300)]; st=(lr,len(u),int(i.sum()),np.std(s0))
    out=np.array(out); jk=out[1:]; se=np.sqrt(7/8*((jk-jk.mean(0))**2).sum(0))+1e-9; return dict(z=[out[0,0]/st[3],st[0],out[0,1]*np.sqrt(st[2]-1)],t=[out[0,0]/se[0],None,out[0,1]/se[1]],types=st[1])
def score(L,seed=1,n1=100,n2=40,nl=2):
    r=np.random.default_rng(seed); d=prep(L); d["L"]=L; o={}; z,t=test1(d,n1,r); o["t1"]=dict(z=z,t=t); z,t,c,Rm=test2(d,n2,nl,seed); o["t2"]=dict(z=z,t=[t,t],c=c); o["t3"]=test3(d,Rm,r); o["N"]=len(d["ty"])
    if "real" in L[0]:   # how well the split of test 2 matches the truth
        q=np.array([b for x in L for b in x["real"]]); g=(d["ty"]>=0)&(d["ty"]<300); s=np.bincount(d["ty"][g],q[g],300)/np.maximum(1,np.bincount(d["ty"][g],minlength=300)); o["truth"]=float(np.corrcoef(Rm,s)[0,1]) if s.std()>0 else 0.
    return o
def job(a): n,part=a; return dict(n=n,part=part,**score(make(n,part),zlib.crc32(str(n).encode())%10**9))
# ---------- verdicts
VN=[("t1",["common words, line","common words, run","spelling, line","spelling, run"]),("t2",["all pairs","only pairs with something skipped"]),("t3",["three signs agree","two humps","same split as test 2"])]
def judge(o,ref):
    """p per test: best variant, each variant's p = worst of shuffles, sheets, shuffled-text splits and both writer families; times variants"""
    out={}
    for t,V in VN:
        p=[]
        for v in range(len(V)):
            x=o[t]["z"][v]; q=[] if t=="t3" and v==1 else [stats.norm.sf(x),stats.t.sf(o[t]["t"][v],44 if t!="t3" else 7)]
            if t=="t2": q.append(stats.t.sf(o[t]["c"][v],11))
            w=[]
            for f in ref: y=np.array([r[t]["z"][v] for r in f]); w.append(stats.t.sf((x-y.mean())/y.std(ddof=1)/np.sqrt(1+1/len(y)),len(y)-1))
            p.append((max(q+w),max(q+[0]),max(w)))
        k=min(range(len(p)),key=lambda i:p[i][0]); out[t]=dict(p=min(1,p[k][0]*len(V)),v=k,all=p,own=min(1,min(a[1] for a in p)*len(V)))
    return out
def load(): return [json.loads(l) for l in open(C_+"known.jsonl")]
def refs(R): return [[r for r in R if r["n"][:2]==["ref",f]] for f in("jackdaw","kestrel")]
def table(part):
    R=load(); ref=refs(R); D=defaultdict(list)
    for r in R:
        if r["part"]==part: D[tuple(r["n"][:-1])].append((judge(r,ref),r))
    a=.05/3; f=lambda X,t:f"{sum(j[t]['p']<=a for j,_ in X):2d}/{len(X):<2d}"; print(f"KNOWN TEXTS, {part}. Found = p x 3 tests <= .05 after variants (4, 2, 3), against shuffles, sheets and both writers. truth: how well test 2's split matches the real one (0 to 1)\n{'case':38s} test1  test2  test3  any    | median z of each variant | truth")
    for k,X in sorted(D.items(),key=lambda x:(x[0][0]!="null",str(x[0]))):
        print(f"{' '.join(map(str,k)):38s} "+"  ".join(f(X,t) for t,_ in VN)+f"  {sum(min(j[t]['p'] for t,_ in VN)<=a for j,_ in X):2d}/{len(X):<2d} | "+" | ".join(" ".join(f"{np.median([r[t]['z'][v] for _,r in X]):6.1f}" for v in range(len(V))) for t,V in VN)+(f" | {np.mean([r['truth'] for _,r in X]):.2f}" if "truth" in X[0][1] else ""))
def vjob(a):
    f,st,i=a; L=base(f) if f in("ZL","IT") else (jackdaw if f=="jackdaw" else kestrel)(i)
    if st!="all": L=[x for x in L if x["b"][0]==st]
    return dict(n=[f,st,i],**(score(L,1,1000,200,6) if st=="all" else score(L,1)))
def vshow():
    X=json.load(open(C_+"voynich.json")); ref=refs(load()); G={(r["n"][0],r["n"][1]):r for r in X if r["n"][2] is None}; J={f:judge(G[f,"all"],ref) for f in("ZL","IT")}
    for f in J:
        print(f"\n== {f}, all scribes, {G[f,'all']['N']} words")
        for t,V in VN:
            j=J[f][t]; r=G[f,"all"][t]; print(f"test {t[1]}: p {j['p']:.2g}, times three {min(1,3*j['p']):.2g} (shuffles and sheets only {min(1,3*j['own']):.2g}); best variant: {V[j['v']]}")
            for v,n in enumerate(V): y=[np.array([q[t]['z'][v] for q in g]) for g in ref]; print(f"    {n:36s} z {r['z'][v]:6.1f}, sheets t {r['t'][v] if r['t'][v] is not None else 0:5.1f}"+(f", against splits from shuffled text t {r['c'][v]:4.1f}" if t=="t2" else "")+f" | Jackdaw z {y[0].mean():5.1f} (sd {y[0].std(ddof=1):4.1f}, highest {y[0].max():5.1f}) | Kestrel z {y[1].mean():5.1f} (sd {y[1].std(ddof=1):4.1f}, highest {y[1].max():5.1f}) | p shuffles, sheets {j['all'][v][1]:.2g}, p writers {j['all'][v][2]:.2g}")
    for st in "AB":
        print(f"\n== style {st} alone, a look only: z of ZL, IT2a | 10 Jackdaw, 10 Kestrel: mean (highest)")
        for t,V in VN:
            for v,n in enumerate(V): print(f"    test {t[1]} {n:36s} {G['ZL',st][t]['z'][v]:6.1f} {G['IT',st][t]['z'][v]:6.1f} | "+", ".join(f"{np.mean(y):5.1f} ({max(y):5.1f})" for y in [[r[t]['z'][v] for r in X if r['n'][0]==g and r['n'][1]==st] for g in("jackdaw","kestrel")]))
if __name__=="__main__":
    M=sys.argv[1]
    if M=="known":
        from multiprocessing import Pool; part=sys.argv[3]; done={str(r["n"]) for r in load()} if os.path.exists(C_+"known.jsonl") else set(); T=[(n,part) for n in names(part) if str(list(n)) not in done]
        if len(sys.argv)>4: T=[x for x in T if re.search(sys.argv[4]," ".join(map(str,x[0])))]
        with Pool(int(sys.argv[2])) as P, open(C_+"known.jsonl","a") as g:
            for o in P.imap_unordered(job,T): g.write(json.dumps(o)+"\n"); g.flush()
    if M=="table": table(sys.argv[2])
    if M=="voynich":
        from multiprocessing import Pool
        T=[(f,"all",None) for f in("ZL","IT")]+[(f,st,w) for st in "AB" for f,w in [("ZL",None),("IT",None)]+[("jackdaw",i) for i in range(10)]+[("kestrel",i) for i in range(10)]]
        with Pool(5) as P: X=P.map(vjob,T,chunksize=1)
        json.dump(X,open(C_+"voynich.json","w")); vshow()
    if M=="vshow": vshow()
