"""Independent attack on oneword/. a.py real VERSION | a.py power KIND  (own code; only the AI bits per word are taken from oneword/cache)"""
import sys,json,zlib; import numpy as np, scipy.sparse as sp; from collections import Counter,defaultdict; from scipy.stats import norm,rankdata
sys.path[:0]=["cleancore"]; import core
def cv(w):
    for a,b in (("cth","T"),("ckh","K"),("cph","P"),("cfh","F"),("ch","C"),("sh","S")): w=w.replace(a,b)
    return w
def text(ver):
    f="IT" if ver.startswith("IT") else "ZL"; old=core.line
    if "join" in ver: core.line=lambda s,strict=False: old(s.replace(",",""),strict)
    T=core.load(f,strict="strict" in ver); core.line=old; L=[]; bits=None
    if "join" not in ver:
        X=json.load(open(f"oneword/cache/text_zz_{f}.json",encoding="utf8")); B=json.load(open(f"oneword/cache/bits_zz_{f}.json")); bits={(x["p"],x["l"]):b for x,b in zip(X,B)}; assert all(len(x["w"])==len(b) for x,b in zip(X,B))
    for t in T:
        if not L or (L[-1]["p"],L[-1]["l"])!=(t["p"],t["l"]): L.append(dict(p=t["p"],s=t["s"],b=t["b"],l=t["l"],top="T" in t["why"],w=[],y=[]))
        L[-1]["w"].append(cv(t["w"])); L[-1]["y"].append(t["why"])
    for x in L: x["ai"]=bits[x["p"],x["l"]] if bits else None
    if "nodraw" in ver:
        for x in L: x["y"]=[y+"U" if any("D" in q for q in x["y"]) else y for y in x["y"]]
    return L
def sim(a,b):   # shared letter pairs, Dice
    A,B=Counter(zip("^"+a,a+"$")),Counter(zip("^"+b,b+"$")); return 2*sum((A&B).values())/(len(a)+len(b)+2)
def cells(L):
    S=defaultdict(Counter);tot=defaultdict(Counter);bi=defaultdict(Counter);bt=defaultdict(Counter);pw=defaultdict(Counter)
    for x in L:
        for w,y in zip(x["w"],x["y"]):
            if w=="?" : continue
            z=x["b"][0]; S[x["s"]][w]+=1;tot[z][w]+=1;pw[x["p"]][w]+=1
            for g in zip("^"+w,w+"$"): bi[x["s"]][g]+=1;bt[z][g]+=1
    un={z:Counter() for z in bt}; us={s:Counter() for s in bi}
    for D,U in((bt,un),(bi,us)):
        for k,c in D.items():
            for (a,b),n in c.items(): U[k][a]+=n
    R=[];W=[];memo={}
    for a,x in enumerate(L):
        n=len(x["w"])
        if not 5<=n<=14: continue
        good=[j for j in range(1,n-1) if "U" not in x["y"][j]]; z=x["b"][0]; s=x["s"]; N=sum(tot[z].values())-sum(S[s].values()) if (s,"N") not in memo else memo[s,"N"]; memo[s,"N"]=N
        if len(good)<2: continue
        for j in good:
            w=x["w"][j]
            if (s,w) not in memo:
                lp=sum(np.log2((bt[z][g]-bi[s][g]+.3)/(un[z][g[0]]-us[s][g[0]]+7)) for g in zip("^"+w,w+"$")); memo[s,w]=-np.log2(.5*(tot[z][w]-S[s][w])/N+.5*2**lp)
            u=-np.mean([sim(w,x["w"][k]) for k in range(1,n) if k!=j and "U" not in x["y"][k]] or [0]); prev=x["ai"][j-1] if x["ai"] and j else 0
            R.append((a,j,n-1-j,min(len(w),9),x["top"],"D" in x["y"][j],n,x["ai"][j] if x["ai"] else 0,memo[s,w],u,-np.log(pw[x["p"]][w]),prev)); W.append(w)
    A=np.array(R,float); a,j,e,ln=A[:,:4].astype(int).T; pg=np.unique([L[i]["p"] for i in a],return_inverse=True)[1]; sh=np.unique([L[i]["s"] for i in a],return_inverse=True)[1]; bl=np.unique([L[i]["b"] for i in a],return_inverse=True)[1]
    d=lambda v:(v[:,None]==np.unique(v)[None,1:]).astype(float); t=A[:,4].astype(int); X=np.hstack([(pg[:,None]==np.arange(pg.max()+1)).astype(float),d(ln*10+bl),d(np.minimum(j,8)*2+t),d(np.minimum(e,8)*2+t),A[:,5:6]]); Q,_=np.linalg.qr(np.hstack([X,1e-9*np.random.default_rng(0).normal(size=(len(X),1))])); Z={}
    def res(y,extra=None):
        M=X if extra is None else np.hstack([X,extra]); r=y-M@np.linalg.lstsq(M,y,rcond=None)[0]; z=np.zeros(len(r))
        for k in np.unique(ln): m=ln==k; z[m]=norm.ppf((rankdata(r[m])-.5)/m.sum())
        return z
    if L[0]["ai"]:
        Z["AI"]=res(A[:,7]); pv=A[:,11]; pl=np.array([min(len(L[i]["w"][k-1]),9) for i,k in zip(a,j)]); Z["AI less leak"]=res(A[:,7],np.hstack([pv[:,None],pv[:,None]**2,d(pl)]))
    Z["count"]=res(A[:,8]); Z["unlike line"]=res(A[:,9]); Z["rare on page"]=res(A[:,10])
    u,li=np.unique(a,return_inverse=True); return dict(a=a,j=j,e=e,ln=ln,pg=pg,sh=sh,bl=bl,n=A[:,6].astype(int),li=li,u=u,W=W,Z=Z)
def perm(g,rng): p=np.empty(len(g),int); p[np.argsort(g,kind="stable")]=np.lexsort((rng.random(len(g)),g)); return p
def summ(S):
    m,s=S[1:].mean(0),S[1:].std(0)+1e-12; z=(S-m)/s; M=np.nanmax(z,1); return z[0],float((M>=M[0]-1e-12).mean()),m
# ---- A: one odd word per line? values stay in page x place; line effect: plain null, or null with the same line-to-line spread added
def lstats(z,c,nl,nc,f):
    o=np.lexsort((-z,c["li"])); y=z[o]; s=np.bincount(c["li"],z,nl); q=np.bincount(c["li"],z*z,nl); mx,m2=y[f],y[f+1]; rest=(s-mx)/(nc-1); k1=np.bincount(c["li"],z>1.15,nl); r=z-s[c["li"]]/nc[c["li"]]; k2=np.bincount(c["li"],r>1.15,nl)
    return np.array([(mx-m2).mean(),(mx-rest).mean(),(k1==1).mean(),-(k1-nc*(z>1.15).mean()).var(),(k2==1).mean(),-k2.var()])
SN=["gap 1st-2nd","oddest minus rest","lines with exactly 1","steady","exactly 1, line mean out","steady, line mean out"]
def testA(c,Z,n,rng,eff=True):
    nl=len(c["u"]); nc=np.bincount(c["li"]); f=np.cumsum(nc)-nc; g=c["pg"]*20+c["j"]; out={}; S={0:[],1:[]}
    v={}
    for k,z in Z.items(): s=np.bincount(c["li"],z,nl); q=np.bincount(c["li"],z*z,nl); v[k]=(s*s-q).sum()/(nc*(nc-1)).sum()   # mean product inside lines
    for b in range(n+1):
        p=perm(g,rng) if b else np.arange(len(g))
        for w in(0,1):
            r=[]
            for k,z in Z.items():
                y=z[p]
                if b and w:
                    s=np.bincount(c["li"],y,nl); q=np.bincount(c["li"],y*y,nl); d=max(0,v[k]-(s*s-q).sum()/(nc*(nc-1)).sum()); y=y*np.sqrt(1-d)+np.sqrt(d)*rng.normal(size=nl)[c["li"]]
                r+=lstats(y,c,nl,nc,f).tolist()
            S[w].append(r)
    return {("plain","line effect kept")[w]:(np.array(S[w][0]),)+summ(np.array(S[w])) for w in(0,1)}
# ---- B: a mark that sits on exactly one word per line (steadier count than chance), any oddness
def marks(c):
    W=c["W"]; F={}; 
    for s in sorted(set("".join(W))): F["has "+s]=[s in w for w in W];F["starts "+s]=[w[0]==s for w in W];F["ends "+s]=[w[-1]==s for w in W];F["two "+s]=[w.count(s)>1 for w in W]
    for b,_ in Counter(x for w in W for x in zip(w,w[1:])).most_common(80): F["has "+"".join(b)]=["".join(b) in w for w in W]
    for b,_ in Counter(w[:2] for w in W).most_common(30): F["starts "+b]=[w[:2]==b for w in W]
    for b,_ in Counter(w[-2:] for w in W).most_common(30): F["ends "+b]=[w[-2:]==b for w in W]
    for b,_ in Counter(W).most_common(40): F["word "+b]=[w==b for w in W]
    for k in range(1,10): F[f"length {k}"]=[len(w)==k if k<9 else len(w)>8 for w in W]
    F["no gallows"]=[not set(w)&set("ktpfTKPF") for w in W];F["p or f"]=[bool(set(w)&set("pfPF")) for w in W];F["bench gallows"]=[bool(set(w)&set("TKPF")) for w in W]
    N=[k for k,v in F.items() if .03<np.mean(v)<.5]; M=np.array([F[k] for k in N],float); u,i=np.unique(M,axis=0,return_index=True); i=np.sort(i); return [N[k] for k in i],M[i]
def testB(c,M,n,rng):
    nl=len(c["u"]); G=sp.csr_matrix((np.ones(len(c["li"])),(c["li"],np.arange(len(c["li"])))),(nl,len(c["li"]))); nc=np.bincount(c["li"]); g=c["pg"]*20+c["j"]; r=np.array([np.bincount(c["pg"],m)/np.bincount(c["pg"]) for m in M]); lp=c["pg"][np.unique(c["li"],return_index=True)[1]]; E=(r[:,lp]*nc).T; S=[];one=[]
    for b in range(n+1):
        p=perm(g,rng) if b else np.arange(len(g)); k=G@M[:,p].T; S.append(-((k-E)**2).sum(0)); one.append((k==1).mean(0))
    z,p,m=summ(np.array(S)); one=np.array(one); return z,p,one[0],one[1:].mean(0),(one[0]-one[1:].mean(0))/one[1:].std(0)
# ---- C: keys. Do two lines with the same key have their oddness in the same place? pairs on other sheets (one fixed rule) or on the same page (rule may change by page)
KF=dict(first=lambda w:w[0],last=lambda w:w[-1],two=lambda w:w[:2],length=lambda w:str(min(len(w),9)),whole=lambda w:w,gallows=lambda w:"".join(sorted(set(w)&set("ktpfTKPF"))),end2=lambda w:w[-2:])
def keys(L,c):
    K={}; at={a:i for i,a in enumerate(c["u"])}; src={k:[None]*len(at) for k in("own first word","page line j","page line j+1","par line j","par line j+1","prev line's first word","prev line's last word","par's first word")}
    pl=pp=None
    for a,x in enumerate(L):
        if a==0 or L[a-1]["p"]!=x["p"]: pl=(a,x); pp=(a,x)
        if x["top"]: pp=(a,x)
        if a not in at: continue
        i=at[a]; ok=lambda y,j:y["w"][j] if j<len(y["w"]) and "U" not in y["y"][j] else None
        src["own first word"][i]=ok(x,0)
        if pp[0]!=a: src["par's first word"][i]=ok(pp[1],0)
        for nm,(b,y) in(("page",pl),("par",pp)):
            if a>b: src[nm+" line j"][i]=ok(y,a-b); src[nm+" line j+1"][i]=ok(y,a-b-1)
        if a and L[a-1]["p"]==x["p"]: src["prev line's first word"][i]=ok(L[a-1],0); src["prev line's last word"][i]=ok(L[a-1],len(L[a-1]["w"])-1)
    for s,v in src.items():
        for k,f in KF.items(): K[s,k]=[None if w is None else f(w) for w in v]
    K["line number on page","n"]=[str(L[a]["l"]) for a in c["u"]]; return K
def emat(c,z,q,far=False):
    if far: m=c['j']>1; z=np.where(m,z-(np.bincount(c['li'],z*m)/np.maximum(np.bincount(c['li'],m),1))[c['li']],0)
    nl=len(c["u"]); r=z if far else z-(np.bincount(c["li"],z,nl)/np.bincount(c["li"]))[c["li"]]; h=c["n"]*20+c[q]; r=r-(np.bincount(h,r)/np.maximum(np.bincount(h),1))[h]; E=np.zeros((nl,14)); E[c["li"],c[q]]=r; return E
def prepC(L,c):
    K=keys(L,c); f=np.unique(c["li"],return_index=True)[1]; pg,sh=c["pg"][f],c["sh"][f]; top=np.array([L[a]["top"] for a in c["u"]],int); o=[]
    for k,v in K.items():
        u={x:i for i,x in enumerate(sorted({x for x in v if x is not None}))}; o.append((k,np.array([-1 if x is None else u[x] for x in v]),len(u)))
    return o,pg,sh,top
def testC(L,c,Zs,n,rng,pre=None,only=None,near=False):
    K,pg,sh,top=pre or prepC(L,c); Es=[(zn,q,emat(c,z,q)) for zn,z in Zs.items() for q in "je"]; D0=np.hstack([e for _,_,e in Es]); D1=np.hstack([emat(c,z,q,True) for zn,z in Zs.items() for q in 'je']); w=len(Es); names=[(k,zn,q,sc) for k,_,_ in K if not only or k[0] in only for sc in("one rule","rule by page") for zn,q,_ in Es]; S=np.zeros((n+1,len(names)))
    blk=lambda M:M.reshape(-1,w,14).sum((0,2))
    for (kk,(k,v,nk)) in enumerate([x for x in K if not only or x[0][0] in only]):
        D=D0 if near or k[0]!='own first word' else D1; sq=D*D; m=v>=0; idx=np.where(m)[0]; g=(pg*2+top)[idx]; dd=D[idx]; own=blk(sq[idx])
        for b in range(n+1):
            x=v[idx][perm(g,rng)] if b else v[idx]; one=np.ones(len(x)); r=np.arange(len(x))
            gs=[]
            for lab,sz in((x,nk),(sh[idx]*nk+x,nk*(sh.max()+1)),(pg[idx]*nk+x,nk*(pg.max()+1))): q=sp.csr_matrix((one,(lab,r)),(sz,len(x)))@dd; gs.append(blk(q*q))
            S[b,kk*2*w:kk*2*w+w]=gs[0]-gs[1]; S[b,kk*2*w+w:kk*2*w+2*w]=gs[2]-own
    return names,*summ(S)[:2]
# ---- D: does the first word pick a word like itself?
def testD(L,c,Zs,n,rng):
    f=np.unique(c["li"],return_index=True)[1]; pg=c["pg"][f]; fw=[L[a]["w"][0] if "U" not in L[a]["y"][0] else None for a in c["u"]]; nm=["same first sign","same last sign","same length","shares gallows"]; F=[KF["first"],KF["last"],KF["length"],lambda w:KF["gallows"](w) or None]; m=c["j"]>1; S=np.zeros((n+1,4*(len(Zs)+1)))
    A=[np.array([hash_(g(w)) for w in c["W"]]) for g in F]; B=[np.array([-1 if w is None else hash_(g(w),-1) for w in fw]) for g in F]
    for b in range(n+1):
        p=perm(pg,rng) if b else np.arange(len(pg)); r=[]
        for x,y in zip(A,B):
            h=(x==y[p][c["li"]])&m; r+=[z[h].mean() for z in Zs.values()]; r.append((np.bincount(c["li"],h)==1).mean())
        S[b]=r
    m_,s=S[1:].mean(0),S[1:].std(0); z=(S-m_)/s; M=abs(z).max(1); return [(a,k) for a in nm for k in[*Zs,"exactly one such word"]],z[0],float((M>=M[0]-1e-12).mean())
hash_=lambda s,none=-2: none if s is None else zlib.crc32(s.encode())
# ---- E: the odd one out inside its line (least like its line mates), likeness worked out again after every shuffle
def testE(c,n,rng):
    I=defaultdict(list); 
    for t,p in enumerate(c["pg"]): I[p].append(t)
    nl=len(c["u"]); S=np.zeros((n+1,4)); P=[]; memo={}
    for p,t in I.items():
        t=np.array(t); w=[c["W"][i] for i in t]; u=sorted(set(w)); k={x:i for i,x in enumerate(u)}; M=np.array([[sim(a,b) for b in u] for a in u]); q=np.array([k[x] for x in w]); l=c["li"][t]; same=(l[:,None]==l[None])&~np.eye(len(t),dtype=bool); P.append((t,M[np.ix_(q,q)],c["j"][t]*20+c["ln"][t],same/np.maximum(same.sum(1),1)[:,None]))
    nc=np.bincount(c["li"]); f=np.cumsum(nc)-nc
    for b in range(n+1):
        z=np.zeros(len(c["li"]))
        for t,M,g,A in P: q=perm(g,rng) if b else np.arange(len(t)); z[t]=-(M[np.ix_(q,q)]*A).sum(1)
        S[b]=lstats((z+.4)*6,c,nl,nc,f)[[0,1,4,5]]
    z,p,m=summ(S); return S[0],m,z,p
def real(ver,n):
    L=text(ver); c=cells(L); rng=np.random.default_rng(7); Z=c["Z"]; print(f"\n===== {ver}: {len(c['u'])} lines, {len(c['j'])} candidates",flush=True); nl=len(c["u"])
    for k,z in Z.items():   # clumping by distance; base = pairs in the same page x place cells but other lines (shuffled)
        r=[]
        for d in range(1,6):
            i={(a,j):t for t,(a,j) in enumerate(zip(c["a"],c["j"]))}; P=np.array([(t,i[a,j+d]) for (a,j),t in i.items() if (a,j+d) in i]); x=(z[P[:,0]]*z[P[:,1]]).mean(); q=perm(c["pg"]*20+c["j"],rng); y=np.mean([(z[q][P[:,0]]*z[q][P[:,1]]).mean() for q in[perm(c["pg"]*20+c["j"],rng) for _ in range(30)]]); r.append(f"{x-y:+.3f}")
        print(f"likeness of oddness at distance 1..5, {k}: "+" ".join(r))
    for w,(raw,z,p,m) in testA(c,{k:v for k,v in Z.items() if k!='unlike line'},n,rng).items():
        if w!='plain': Zp=['AI','AI less leak','count']
        print(f"A one odd word per line, null {w}: corrected p {p:.4f}"); s=len(SN)
        for i,k in enumerate([k for k in Z if k!='unlike line']): print(f"   {k:13s} "+"; ".join(f"{SN[t]} {raw[i*s+t]:.3f} vs {m[i*s+t]:.3f} z {z[i*s+t]:+.1f}" for t in range(s)))
    a,m,z,p=testE(c,n,rng); print(f'E odd one out inside its line (shuffled within page, place, length): corrected p {p:.4f}; '+'; '.join(f'{x} {q:.3f} vs {y:.3f} z {t:+.1f}' for x,q,y,t in zip(('gap 1st-2nd','oddest minus rest','exactly 1, line mean out','steady, line mean out'),a,m,z)),flush=True)
    N,M=marks(c); z,p,o,om,oz=testB(c,M,n,rng); i=np.argsort(-z); print(f"B marks, {len(N)} tried: corrected p {p:.4f}; steadiest: "+"; ".join(f"{N[k]} (share {M[k].mean():.2f}) z {z[k]:+.1f}, lines with exactly one {o[k]:.3f} vs {om[k]:.3f}" for k in i[:10])+f" | above 0: {(z>0).sum()} of {len(z)}, median z {np.median(z):+.1f} | most 'exactly one' lines: "+"; ".join(f"{N[k]} {o[k]:.2f} (chance {om[k]:.2f})" for k in np.argsort(-o)[:3]))
    Zs={k:Z[k] for k in("AI","count","unlike line") if k in Z}; nm,z,p=testC(L,c,Zs,n,rng); i=np.argsort(-z); print(f"C keys, {len(nm)} tried: corrected p {p:.4f}; best: "+"; ".join(f"{nm[k]} z {z[k]:+.1f}" for k in i[:6]))
    json.dump([[*map(str,a),float(b)] for a,b in zip(nm,z)],open(f"oneword/attack/keys_{ver}.json","w"))
    nm,z,p=testC(L,c,Zs,n,rng,only=('own first word',),near=True); i=np.argsort(-z); print(f'C2 own first word, with the word right after it left in: p {p:.4f}; '+'; '.join(f'{nm[k]} z {z[k]:+.1f}' for k in i[:4]))
    nm,z,p=testD(L,c,{k:v for k,v in Zs.items() if k!='unlike line'},n,rng); i=np.argsort(-abs(z)); print(f"D first word picks a word like itself, {len(nm)} tried, two-sided: corrected p {p:.4f}; "+"; ".join(f"{nm[k]} z {z[k]:+.1f}" for k in i[:5]),flush=True)
def plantpos(L,c,rng,rule,pre):
    """one position per line: rule random | word (own first word's last sign, one table) | wordpage (table per page) | first (page's first line, last sign) | firstpage"""
    K,pg,sh,top=pre; nl=len(c["u"]); nc=np.bincount(c["li"]); st=np.cumsum(nc)-nc; r=rng.integers(0,10**6,nl)
    if rule!="random":
        v=[x for x in K if x[0]==(("own first word" if "word" in rule else "page line j+1"),"last")][0][1]; tab=rng.integers(0,6,(pg.max()+1 if "page" in rule else 1,40)); m=v>=0; r[m]=tab[pg[m] if "page" in rule else 0,v[m]]
    return st+r%nc
def power(kind,seed0,reps,n):
    L=text("ZL"); c=cells(L); pre=prepC(L,c); g=c["pg"]*20+c["j"]; out=defaultdict(list)
    for rep in range(reps):
        rng=np.random.default_rng(seed0+rep)
        if kind=="A":
            for d,q in((0,1),(.3,1),(.5,1),(.75,1),(1,1),(1.4,1),(1.4,.5),(1.4,.25)):
                p0=perm(g,rng); pos=plantpos(L,c,rng,"random",pre); pos=pos[rng.random(len(pos))<q]
                for bg in("shuffled","real"):
                    Z={}
                    for k in("AI","count"):
                        z=c["Z"][k]; z=(z[p0] if bg=="shuffled" else z).copy(); z[pos]+=d; Z[k]=z if k=="AI" else (c["Z"][k][p0] if bg=="shuffled" else c["Z"][k])
                    for w,x in testA(c,Z,n,rng).items(): out[f"{bg} text, oddness +{d}, in {q:.0%} of lines, {w} null"].append(x[2])
        if kind=="B":
            N,M=marks(c)
            for f in("ends n","has k","length 5"):
                m0=M[N.index(f)] if f in N else M[0]
                for q in(.05,.1,.2,.4):
                    m=m0[perm(g,rng)].copy(); nl=len(c["u"]); hit=rng.random(nl)<q; m[hit[c["li"]]]=0; pos=plantpos(L,c,rng,"random",pre)[hit]; m[pos]=1; X=M.copy(); X=X[:,perm(g,rng)]; X[N.index(f) if f in N else 0]=m; out[f"mark '{f}' (share {m0.mean():.2f}) made exactly one in {q:.0%} of lines"].append(testB(c,X,n,rng)[1])
        if kind=="C":
            for rule in("word","wordpage","first","firstpage"):
                for d,q in((.2,1),(.35,1),(.5,1),(.8,1),(1.4,1),(1.4,.5)):
                    if "page" not in rule and d>.5 and q==1: continue
                    if "page" in rule and d<.5: continue
                    pos=plantpos(L,c,rng,rule,pre); pos=pos[rng.random(len(pos))<q]; z=c["Z"]["AI"].copy(); z[pos]+=d; out[f"rule {rule}, oddness +{d}, in {q:.0%} of lines"].append(testC(L,c,{"AI":z,"count":c["Z"]["count"]},n,rng,pre,only=("own first word","page line j+1"))[2])
            z=c["Z"]["AI"]; Kp=[(k,v[perm(pre[1]*2+pre[3],rng)],m) for k,v,m in pre[0]]; out["no rule (keys shuffled)"].append(testC(L,c,{"AI":z,"count":c["Z"]["count"]},n,rng,(Kp,*pre[1:]),only=("own first word","page line j+1"))[2])
        print(rep,flush=True,file=sys.stderr)
    json.dump(out,open(f"oneword/attack/power_{kind}_{seed0}.json","w"))
if __name__=="__main__":
    if sys.argv[1]=="real": real(sys.argv[2],int(sys.argv[3]))
    if sys.argv[1]=="power": power(sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]))
