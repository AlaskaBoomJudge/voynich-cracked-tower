import re,sys,json,numpy as np
from collections import Counter
rng=np.random.default_rng(11)
F={"ZL":"data/raw/zl/ZL3b-n.txt","IT":"replication/IT2a-n.txt"}
def read(f):
    pg={};lab={}
    for l in open(F[f],encoding="utf8",errors="replace"):
        m=re.match(r"<(f\w+)>\s*<!\s*(.*)",l)
        if m: pg[m[1]]=[];lab[m[1]]=dict(re.findall(r"\$(\w)=(\w)",m[2]));continue
        m=re.match(r"<(f\w+)\.[^,>]*,.?(\w+)[^>]*>\s+(.*)",l)
        if not m or m[2][0]!="P" : continue
        t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",re.sub(r"<[^>]*>","",m[3].replace("<->",".")))
        t=re.sub(r"@\d+;","?",t).replace("{","").replace("}","").replace("'","")
        for a,b in(("cth","T"),("ckh","K"),("cph","P"),("cfh","F"),("ch","C"),("sh","S")): t=t.replace(a,b)
        w=[x for x in re.split(r"[.,\s]+",t) if x and "?" not in x]
        if w: pg[m[1]].append(w)
    return pg,lab
Z,LAB=read("ZL")
def table(pages,names):
    """lines -> count matrices"""
    L=[l for n in names for l in pages[n]]; pid=np.array([i for i,n in enumerate(names) for _ in pages[n]])
    wc=Counter(w for l in L for w in l); top=[w for w,_ in wc.most_common(150)]; tx={w:i for i,w in enumerate(top)}
    al=sorted({c for w in wc for c in w}); ax={c:i+1 for i,c in enumerate(al)}; A=len(al)+1
    tri={};rows=[]
    for l in L:
        r=Counter()
        for w in l:
            s=[0,0]+[ax[c] for c in w]+[0]
            for a,b,c in zip(s,s[1:],s[2:]): r[(a,b,c)]+=1
        rows.append(r)
        for k in r: tri.setdefault(k,len(tri))
    T=np.zeros((len(L),len(tri)),np.float32); W=np.zeros((len(L),151),np.float32); LN=np.zeros((len(L),3))
    for i,(l,r) in enumerate(zip(L,rows)):
        for k,v in r.items(): T[i,tri[k]]=v
        for w in l: W[i,tx.get(w,150)]+=1; n=len(w); LN[i]+=(1,n,n*n)
    keys=np.array(list(tri)); cx=np.unique(keys[:,0]*100+keys[:,1],return_inverse=True)[1]; bc=np.unique(keys[:,1]*100+keys[:,2],return_inverse=True)[1]; b=keys[:,1]; c=keys[:,2]
    vid={w:i for i,w in enumerate(wc)}; ids=[np.array([vid[w] for w in l]) for l in L]
    return dict(pid=pid,T=T,W=W,LN=LN,cx=cx,bc=bc,b=b,c=c,ids=ids,nv=len(vid),names=names,n=np.array([len(l) for l in L]))
def model(t,cnt):
    g=lambda ix,v=cnt: np.bincount(ix,v)
    uni=(g(t["c"])[t["c"]]+.5)/(cnt.sum()+15); bi=(g(t["bc"])[t["bc"]]+5*uni)/(g(t["b"])[t["b"]]+5); return -np.log2((cnt+5*bi)/(g(t["cx"])[t["cx"]]+5))
def score(t,memb,w=None,R=60):
    """memb: function page index -> bool mask of pages; returns raw excess + sd for 4 measures"""
    N=len(t["names"]); o=np.full((N,4,2),np.nan)
    for i in range(N):
        me=np.where(t["pid"]==i)[0]; m=memb(i).copy(); m[i]=False; pl=np.where(m[t["pid"]])[0]; n=t["n"][me].sum()
        wt=np.ones(len(pl)) if w is None else w[t["pid"][pl]]
        Tp=(t["T"][pl]*wt[:,None]).sum(0); Wp=(t["W"][pl]*wt[:,None]).sum(0); vc=np.zeros(t["nv"])
        np.add.at(vc,np.concatenate([t["ids"][x] for x in pl]),1); pr=wt/wt.sum()
        def one(q,out):
            cnt=t["T"][q].sum(0); mo=model(t,np.maximum(Tp-(cnt if out else 0),0)); a=(cnt*mo).sum()/cnt.sum()
            x=t["W"][q].sum(0); x=x/x.sum(); y=np.maximum(Wp-(t["W"][q].sum(0) if out else 0),0); y=y/y.sum(); b=np.abs(np.sqrt(x)-np.sqrt(y)); b=(b*b).sum()
            s=t["LN"][q].sum(0); k=np.concatenate([t["ids"][z] for z in q]); u=vc.copy()
            if out: np.add.at(u,k,-1)
            return a,b,s[1]/s[0],(u[k]<=0).mean()
        D=[]
        for r in range(R):
            q=rng.choice(pl,min(len(pl),int(4*n/t["n"][pl].mean())+8),replace=False,p=pr); j=np.searchsorted(np.cumsum(t["n"][q]),n); q=q[:min(j,len(q)-1)+1]; D.append(one(q,True))
        D=np.array(D); v=one(me,False); o[i,:,0]=v-D.mean(0); o[i,:,1]=D.std(0)
    return o
def comb(o):
    S=[]
    for k in range(4):
        e,sd=o[:,k,0],o[:,k,1]; c=np.median(e); mad=1.48*np.median(abs(e-c)); t2=max(mad**2-np.median(sd)**2,(.4*mad)**2); z=(e-c)/np.sqrt(t2+sd**2)
        if k==2: z=(abs(z)-.8)/.6
        S.append(np.clip(z,-2,6))
    S=np.array(S).T; return S.mean(1),S
def grp(n):
    m=LAB[n];h=m.get("H");i=m["I"]
    if h in("4","5"): return h
    if n=="f115r": return "3S"
    if n in("f58r","f58v"): return "3x"
    if h=="2" and i in"TC": return "2TC"
    if h=="3" and i=="H": return "3H"
    return str(h)+("H" if n=="f1r" else i)
def setup(names):
    N=len(names); G=np.array([grp(n) for n in names]); st=np.array([LAB[n].get("L","-") for n in names]); H=np.array([LAB[n].get("H","3") for n in names]); pos=np.arange(N)
    def A(i): return np.array([H=="3",G==G[i]][int(G[i]!="3x")])
    def B(i):
        m=(H==H[i])&(st==st[i]); return m if m.sum()>=6 else (H==H[i])|(st==st[i]) if st[i]!="-" else H==H[i]
    def C(i):
        m=st==st[i] if st[i]!="-" else np.ones(N,bool); c=np.where(m&(pos!=i))[0]; c=c[np.argsort(abs(c-i),kind="stable")[:20]]; z=np.zeros(N,bool); z[c]=True; return z
    return G,st,dict(A=A,B=B,C=C,W=lambda i:np.ones(N,bool))
rk=lambda s:np.argsort(np.argsort(-s))+1
sp=lambda a,b:np.corrcoef(rk(a),rk(b))[0,1]
TEN="f76r f58r f96v f70r2 f33v f116r f105v f93r f90r1 f24r".split()
if __name__=="__main__":
    theirs={t["page"]:t for t in json.load(open("weirdpages/pages.json"))}
    names=[n for n in Z if n in theirs]; size=np.array([sum(map(len,Z[n])) for n in names]); print("pages",len(names),"3x peers",sum(LAB[n].get("H")=="3" for n in names))
    # practice
    G,st,M=setup(names)
    for b in range(3):
        hit={.6:[],1:[]}
        for f in hit:
            sh={}
            for g in set(G):
                ix=[n for n,x in zip(names,G) if x==g]; q=[l for n in ix for l in Z[n]]; q=[q[j] for j in rng.permutation(len(q))]; k=0
                for n in ix:
                    a=len(Z[n]); sh[n]=[list(l) for l in q[k:k+a]]; k+=a
            big=[i for i in range(len(names)) if size[i]>=80 and G[i] in("1H","1P","2H","2B","3S")]; T=rng.choice(big,5,replace=False)
            for i in T:
                j=rng.choice([x for x in big if G[x]!=G[i]]); src=[w for n,x in zip(names,G) if x==G[j] for l in Z[n] for w in l]; sh[names[i]]=[[src[rng.integers(len(src))] if rng.random()<f else w for w in l] for l in sh[names[i]]]
            t=table(sh,names); s,_=comb(score(t,M["A"],R=25)); hit[f]=(rk(s)[T]<=10).mean(); lc=sp(s,np.array([t["n"][t["pid"]==i].sum() for i in range(len(names))]))
        print("practice",b,"in top ten at 60%/100% swapped",hit,"length link",round(lc,2),flush=True)
    R={}
    for f in F:
        P=Z if f=="ZL" else read("IT")[0]; nm=[n for n in names if P.get(n)]; G,st,M=setup(nm); t=table(P,nm); sz=np.array([sum(map(len,P[n])) for n in nm]); a,b=(t["n"][(st=="A")[t["pid"]]].sum(),t["n"][(st=="B")[t["pid"]]].sum()); w=np.where(st=="A",b/a,1.)
        S={k:comb(score(t,M[k],w if k=="W" else None)) for k in M}; R[f]={k:dict(zip(nm,S[k][0])) for k in S}
        their=np.array([theirs[n]["score"] for n in nm]); tp=np.array([theirs[n]["peers"] for n in nm]); main=(S["A"][0]+S["W"][0])/2; r=rk(main)
        print("\n==",f,"length link",{k:round(sp(S[k][0],sz),2) for k in S},"agreement with study: mean",round(sp(main,their),2),"peers",round(sp(S["A"][0],tp),2),"whole",round(sp(S["W"][0],np.array([theirs[n]["whole"] for n in nm])),2))
        for k,s in (("A+W",main),)+tuple((k,S[k][0]) for k in S): print("my top 12",k,[nm[i] for i in np.argsort(-s)[:12]])
        print("in my top 10:",sum(r[nm.index(n)]<=10 for n in TEN),"top 30:",sum(r[nm.index(n)]<=30 for n in TEN))
        for n in TEN+["f58v","f77r","f27v","f87v","f90v1","f90v2","f54r"]: i=nm.index(n); print(n.ljust(6),"A+W",r[i],{k:int(rk(S[k][0])[i]) for k in S},"parts A (spell, words, length, new)",S["A"][1][i].round(1),"C",S["C"][1][i].round(1))
        a3=np.max([rk(S[k][0]) for k in "ABC"],0); print("top 30 under A, B and C:",[nm[i] for i in np.argsort(a3) if a3[i]<=30])
    json.dump(R,open("weirdpages/attack/own.json","w"))
