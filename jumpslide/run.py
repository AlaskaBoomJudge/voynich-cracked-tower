"""Jump or slide? Rules in PROTOCOL.md.  run.py cal | known | voynich | report"""
import sys,re,random,pickle,os; sys.path[:0]=["choice","order"]
import base as b, numpy as np; from lib import groups; from collections import Counter,defaultdict; from pathlib import Path
from scipy.stats import norm; from concurrent.futures import ProcessPoolExecutor as PPE
from lib import M as META
for n,m in b.META.items():
    if n in META: m["H"]="1"                      # past the loader's filter; pages are chosen by groups()
G={g:{s:[n for n,_ in p] for s,p in x.items()} for g,x in groups().items()}; LONG=["bathing, scribe 2","stars, scribe 3"]
PAGES=[n for x in G.values() for p in x.values() for n in p]; BL={n:(g,s) for g,x in G.items() for s,p in x.items() for n in p}
def load(src): P=dict(b.load(src)); return {n:[(l["w"],l["top"]) for l in P[n]] for n in PAGES if n in P}
ZL=load("ZL"); LAY={n:[(len(w),t) for w,t in L] for n,L in ZL.items()}; NEED=sum(k for L in LAY.values() for k,_ in L)
num=lambda n:int(re.match(r"f(\d+)",n)[1])
UNIT={}
for n in PAGES:
    s=BL[n][1]; leaves=sorted({num(x) for x in BL and META if META[x]["Q"]+META[x]["B"]==s and re.match(r"f\d",x)}); a=num(n)==leaves[0]; r=re.match(r"f\d+([rv])",n)[1]
    UNIT[n]=dict(page=n,leaf=(s,num(n)),side=(s,"out" if a==(r=="r") else "in"),sheet=s,pos=("a" if a else "b")+("f" if r=="r" else "b"),ok=bool(re.fullmatch(r"f\d+[rv]",n)) and len(leaves)==2)
# ---------- features
TALL="ktpfTKPF"
def vch(ws):
    x=np.zeros((6,2))
    for w in ws:
        x[0]+=w.count("k"),w.count("t"); x[1]+=w.count("C"),w.count("S")
        if w.endswith("aiin"): x[2,0]+=1
        elif w.endswith("ain"): x[2,1]+=1
        for p,q in zip(w,w[1:]):
            if p in TALL and q in "oa": x[3,"oa".index(q)]+=1
        for e in re.findall("e+",w): x[4,len(e)>1]+=1
        if w[:2]=="qo": x[5,0]+=1
        elif w[0]=="o": x[5,1]+=1
    return x
class Text:
    """T: page -> [(words, top)], words are strings (one sign = one character); ch: function words -> 6 x 2 counts"""
    def __init__(s,T,ch=vch,use="both"):
        s.L={}; s.R={}; s.N={}; s.C={}; s.use=use
        for n,L in T.items():
            q=[[w for w in W[1:-1] if "?" not in w] for W,t in L if not t]; q=[l for l in q if l]
            if len(q)>=6 or (len(q)>=4 and BL[n][0] not in LONG): s.L[n]=q; s.C[n]=np.array([ch(l) for l in q])
        s.grp=defaultdict(list); [s.grp[BL[n][0]].append(n) for n in s.L]
    def pieces(s,k):
        """residual flavor vectors: page -> (pieces x features, sizes)"""
        out={}
        for g,ns in s.grp.items():
            K=k if g in LONG else 2; X=[];Y=[];N=[];s.cut=getattr(s,"cut",{})
            for n in ns:
                c=np.cumsum([0]+[len(l) for l in s.L[n]]); mid=(c[1:]+c[:-1])/2; w=np.minimum((mid/c[-1]*K).astype(int),K-1); s.cut[n]=w
                for i in range(K):
                    X.append(Counter(x for j in np.where(w==i)[0] for v in s.L[n][j] for v in ["^"+v+"$"] for x in map("".join,zip(v,v[1:])))); Y.append(s.C[n][w==i].sum(0))
            f=Counter(); [f.update(x) for x in X]; V=[x for x,_ in f.most_common(120)]; A=np.array([[x[v] for v in V] for x in X],float); N=np.array([x.total() for x in X],float); N[N==0]=1e-9
            p=A.sum(0)/N.sum(); Y=np.array(Y); m=Y.sum(2); P=Y[:,:,0].sum(0)/np.maximum(m.sum(0),1); q=m.sum(0)/N.sum(); pos=np.tile(np.arange(K),len(ns)); Rp=np.zeros_like(A); Rc=np.zeros_like(m)
            for i in range(K):
                j=pos==i; Rp[j]=A[j]-N[j][:,None]*A[j].sum(0)/N[j].sum(); Rc[j]=Y[j][:,:,0]-m[j]*(Y[j][:,:,0].sum(0)/np.maximum(m[j].sum(0),1))
            Rp/=np.sqrt(p*len(V)); Rc/=np.sqrt(np.maximum(P*(1-P)*q,1e-6)*6)
            Z={"both":np.hstack([Rp,Rc]),"pairs":Rp,"choices":Rc}[s.use]
            for i,n in enumerate(ns): out[n]=(Z[i*K:i*K+K],N[i*K:i*K+K])
        return out
def flip(d,w,rng,B=4000):
    """mean of sheet values d, weights w; one-sided p by turning signs of whole sheets"""
    d=np.array(d);w=np.array(w); w=w/w.sum(); o=(d*w).sum(); z=(rng.choice([-1,1],(B,len(d)))*(d*w)).sum(1); return o,(1+(z>=o-1e-15).sum())/(B+1)
class Acc(dict):
    def add(s,k,a,b): x=s.setdefault(k,[0,0]); x[0]+=a; x[1]+=b
    def r(s,k): return s[k][0]/s[k][1] if k in s and s[k][1]>0 else np.nan
def contrast(D,k1,k2,rng):
    """D: sheet -> Acc"""
    d=[(a.r(k1)-a.r(k2),1/(1/a[k1][1]+1/a[k2][1])**.5) for a in D.values() if k1 in a and k2 in a]; return flip(*zip(*d),rng) if len(d)>2 else (np.nan,1.)
def fit(c,w):
    best=(1e99,)
    d=np.arange(len(c))
    for rho in(.1,.2,.3,.4,.5,.6,.7):
        x=rho**d
        for A in(np.c_[np.ones(len(d)),x],np.c_[np.ones(len(d)),0*x],np.c_[0*x,x]):
            q=np.linalg.lstsq(A*np.sqrt(w)[:,None],c*np.sqrt(w),rcond=None)[0]
            if (q>=-1e-12).all():
                e=(w*(A@q-c)**2).sum()
                if e<best[0]-1e-15: best=(e,q[0],q[1],rho)
    return best[1:] if len(best)>1 else (0,0,0)
def tests(t,seed=0,B=1000,boot=0,ks=(4,5,6)):
    rng=np.random.default_rng(seed); o={}; W=t.pieces(5); ns=list(W); D=defaultdict(Acc); far=Acc()
    dot=lambda n,i,m,j:(float(W[n][0][i]@W[m][0][j]),W[n][1][i]*W[m][1][j])
    for g,x in G.items():                                                   # test 1 and 3, all blocks
        P=[n for n in ns if BL[n][0]==g]; K=5 if g in LONG else 2
        if len(P)<4: continue
        for n in P:
            s=BL[n]
            for i in range(K-1): D[s].add("in1",*dot(n,i,n,i+1))
            for i in range(K):
                for j in range(i): D[s].add("page",*dot(n,i,n,j))
        F={i:sum(W[n][0][i] for n in P) for i in range(K)}; Nf={i:sum(W[n][1][i] for n in P) for i in range(K)}; S=defaultdict(list); [S[BL[n]].append(n) for n in P]
        for s,q in S.items():
            f={i:F[i]-sum(W[n][0][i] for n in q) for i in F}; nf={i:Nf[i]-sum(W[n][1][i] for n in q) for i in F}
            for n in q:
                D[s].add("far1",float(W[n][0][-1]@f[0]),W[n][1][-1]*nf[0])
                for i in range(K):
                    for j in range(K):
                        if i!=j: D[s].add("far",float(W[n][0][i]@f[j]),W[n][1][i]*nf[j])
            u={UNIT[n]["pos"]:n for n in q if UNIT[n]["ok"]}
            for a,c,k in(("af","ab","turn"),("bf","bb","turn"),("ab","bf","foldin"),("bb","af","foldout")):
                if a in u and c in u: D[s].add(k,*dot(u[a],K-1,u[c],0)); k!="turn" and D[s].add("fold",*dot(u[a],K-1,u[c],0))
            for a,c,k in(("af","ab","leaf"),("bf","bb","leaf"),("af","bb","side"),("ab","bf","side"),("af","bf","diag"),("ab","bb","diag")):
                if a in u and c in u:
                    for i in range(K):
                        for j in range(K):
                            if i!=j: D[s].add(k,*dot(u[a],i,u[c],j)); D[s].add("cross",*dot(u[a],i,u[c],j))
        O=sorted([n for n in P if UNIT[n]["ok"]],key=lambda n:(num(n),n[-1]))
        for a,c in zip(O,O[1:]):
            if a[-1]=="v" and num(c)==num(a)+1 and BL[a]!=BL[c]: D[BL[a]].add("next",*dot(a,K-1,c,0))
    tot=Acc(); [tot.add(k,*v) for a in D.values() for k,v in a.items()]; o["C"]={k:tot.r(k) for k in tot}
    for k in("turn","fold","foldin","foldout","next","far1"): o["jump "+k]=contrast(D,"in1",k,rng)
    # share held by a page beyond the best of its bigger units; side, leaf beyond the diagonal; sheet beyond other sheets
    o["u sheet"]=contrast(D,"diag","far",rng); o["u side"]=contrast(D,"side","diag",rng); o["u leaf"]=contrast(D,"leaf","diag",rng); o["u side-leaf"]=contrast(D,"side","leaf",rng); o["u page"]=max(contrast(D,"page","leaf",rng),contrast(D,"page","side",rng),key=lambda x:x[1]); o["u any"]=contrast(D,"cross","far",rng)
    # test 2, long pages
    for K in ks:
        Z=t.pieces(K); P=[n for n in Z if BL[n][0] in LONG]; M=np.array([Z[n][0]@Z[n][0].T for n in P]); N=np.array([np.outer(Z[n][1],Z[n][1]) for n in P]); sh=np.array([zlib.crc32(str(BL[n]).encode()) for n in P]); I,J=np.triu_indices(K,1); d=J-I; hi=(K+1)//2
        def st(M,N): 
            m=M[:,I,J].sum(0); n=N[:,I,J].sum(0); c=np.array([m[d==e].sum()/n[d==e].sum() for e in range(1,K)]); return c,np.array([n[d==e].sum() for e in range(1,K)]),m[d==1].sum()/n[d==1].sum()-m[d>=hi].sum()/n[d>=hi].sum()
        c,w,f=st(M,N); z=[]
        for _ in range(B):
            q=np.argsort(rng.random((len(P),K)),1); a=np.arange(len(P))[:,None,None]; z.append(st(M[a,q[:,:,None],q[:,None,:]],N[a,q[:,:,None],q[:,None,:]])[2])
        z=np.array(z); A,F,rho=fit(c,w/w.mean()); o[f"fade{K}"]=dict(c=c,stat=f,z=f/z.std(),p=(1+(z>=f).sum())/(B+1),plow=(1+(z<=f).sum())/(B+1),const=A/(A+F) if A+F>0 else np.nan,A=A,F=F,rho=rho)
        if boot:
            U=np.unique(sh); q=[]
            for _ in range(boot):
                x=np.concatenate([np.where(sh==u)[0] for u in rng.choice(U,len(U))]); a=fit(st(M[x],N[x])[0],w/w.mean()); q.append(a[0]/max(a[0]+a[1],1e-12))
            o[f"fade{K}"]["ci"]=np.quantile(q,[.05,.5,.95])
    # test 4, six choices, lines
    t.pieces(5); In=defaultdict(list); Bo=defaultdict(list); Mi=defaultdict(list); To=defaultdict(list); hits=[]
    res={}
    for g,ns_ in t.grp.items():
        K=5 if g in LONG else 2; pr=np.zeros((K,6)); al=sum(t.C[n].sum(0) for n in ns_); p0=al[:,0]/np.maximum(al.sum(1),1)
        for i in range(K): c=sum(t.C[n][t.cut[n]==i].sum(0) for n in ns_); pr[i]=np.where(c.sum(1)>0,c[:,0]/np.maximum(c.sum(1),1),p0)
        for n in ns_: m=t.C[n].sum(2); res[n]=(t.C[n][:,:,0]-m*pr[t.cut[n]],m,np.maximum(p0*(1-p0),1e-3))
    H=8
    def S(R,m,v,cuts,h):
        """R: draws x lines x 6"""
        cr=np.concatenate([0*R[:,:1],np.cumsum(R,1)],1); cm=np.concatenate([0*m[:,:1],np.cumsum(m,1)],1); lo=np.maximum(cuts-h,0); up=np.minimum(cuts+h,R.shape[1]); ma=cm[:,cuts]-cm[:,lo]; mb=cm[:,up]-cm[:,cuts]; ok=(ma>2)&(mb>2)
        ma=np.maximum(ma,1);mb=np.maximum(mb,1); z2=((cr[:,cuts]-cr[:,lo])/ma-(cr[:,up]-cr[:,cuts])/mb)**2/(v*(1/ma+1/mb)); return np.where(ok,z2,0)
    def score(R,m,v,cuts,h,B=300):
        q=np.argsort(rng.random((B,len(R))),1); q=np.vstack([np.arange(len(R)),q]); return S(R[q],m[q],v,cuts,h)
    ns_=lambda x:float(norm.isf(((x[1:]>x[0]).sum()+.5*(x[1:]==x[0]).sum()+.5)/len(x)))
    for n,(R,m,v) in res.items():
        L=len(R); g=BL[n]
        if g[0] in LONG and L>=14: z=score(R,m,v,np.arange(5,L-4),H); T=z.sum(2).max(1); In[g].append(ns_(T)); To[g].append(ns_(T/np.maximum(z.max(1).sum(1),1e-9))); hits.append((n,5+int(z[0].sum(1).argmax()),float(T[0]),(1+(T[1:]>=T[0]).sum())/len(T)))
        h=min(H,L//2); Mi[g].append(ns_(score(R[L//2-h:L//2+h],m[L//2-h:L//2+h],v,np.array([h]),h).sum(2)[:,0]))
    for s in {BL[n] for n in res}:
        u={UNIT[n]["pos"]:n for n in res if BL[n]==s and UNIT[n]["ok"]}
        for a,c in(("af","ab"),("bf","bb")):
            if a in u and c in u:
                A,E=res[u[a]],res[u[c]]; h=min(H,len(A[0])//2,len(E[0])//2); Bo[s].append(ns_(score(np.vstack([A[0][-h:],E[0][:h]]),np.vstack([A[1][-h:],E[1][:h]]),A[2],np.array([h]),h).sum(2)[:,0]))
    f=lambda X:flip([np.mean(v) for v in X.values()],[len(v) for v in X.values()],rng) if X else (np.nan,1.)
    o["t4 inside"]=f(In); o["t4 together"]=f(To); q=[s for s in Bo if s in Mi]; o["t4 border"]=f(Bo); o["t4 mid"]=f(Mi); o["t4 border-mid"]=flip([np.mean(Bo[s])-np.mean(Mi[s]) for s in q],[len(Bo[s]) for s in q],rng) if q else (np.nan,1.); o["hits"]=hits
    # headline p, times 4
    h={"T1":o["jump turn"][1],"T2":o["fade5"]["p"],"T3":min(1,4*min(o[k][1] for k in("u page","u side","u leaf","u sheet"))),"T4":min(1,2*min(o["t4 inside"][1],o["t4 border-mid"][1]))}; o["head"]={k:min(1,4*v) for k,v in h.items()}
    return o
# ---------- known texts
BOOKS=[]
for p in sorted(Path("data/raw/medieval_books").glob("*.txt")):
    if p.name!="SOURCE.txt" and p.stat().st_size>150000: BOOKS.append(p)
SEQ=[n for g in G.values() for p in g.values() for n in p]                  # sheet by sheet, front and back of leaf a, then leaf b
_W={}
def words(i):
    if i not in _W: _W[i]=re.findall(r"[^\W\d_]+",BOOKS[i].read_text(encoding="utf8",errors="ignore").lower())
    return _W[i]
OKB=[i for i in range(len(BOOKS)) if len(words(i))>NEED+50]
def cipher(i,k,unit,s,mode="key",subj=None):
    """book i; two or three signs per letter; the table (how often each sign is used) is drawn anew per unit with strength s. full: signs also change letters. drift: weights wander from line to line, s = strength, unit = lines of memory"""
    W=words(i); r=np.random.default_rng([i,k,zlib_(f"{unit}{s}{mode}{subj}")]); al=[c for c,_ in Counter("".join(W)).most_common(24)]; ns=[3 if j<6 else 2 for j in range(len(al))]; id_={}; q=0
    for c,n in zip(al,ns): id_[c]=list(range(q,q+n)); q+=n
    base={c:r.normal(0,.6,len(id_[c])) for c in al}; tab={}; T={}; at=int(r.integers(len(W)-NEED)); subjat={}; perm={}
    st={c:r.normal(0,1,len(id_[c])) for c in al}
    for n in SEQ:
        if subj:
            u=UNIT[n][subj]
            if u not in subjat: subjat[u]=int(r.integers(len(W)-3000))
            at=subjat[u]
        u=UNIT[n][unit] if mode!="drift" and unit else 0
        if u not in tab: tab[u]={c:base[c]+(r.normal(0,s,len(id_[c])) if unit and mode!="drift" else 0) for c in al}; perm[u]=r.permutation(q) if mode=="full" else np.arange(q)
        T[n]=[]
        for ln,top in LAY[n]:
            if "drift" in mode:
                a=np.exp(-1/(12 if mode=="keydrift" else unit))
                for c in al: st[c]=a*st[c]+np.sqrt(1-a*a)*r.normal(0,1,len(st[c]))
                lg={c:tab[u][c]+s*st[c] for c in al}
            else: lg=tab[u]
            cp={c:np.cumsum(np.exp(v)/np.exp(v).sum()) for c,v in lg.items()}; L=[]
            for w in W[at:at+ln]: L.append("".join(chr(192+int(perm[u][id_[c][min(int(np.searchsorted(cp[c],r.random())),len(cp[c])-1)]])) for c in w if c in id_) or chr(192))
            at+=ln; 
            if subj: subjat[UNIT[n][subj]]=at
            T[n].append((L,top))
    ch6=[(chr(192+id_[c][0]),[chr(192+x) for x in id_[c][1:]]) for c in al[:6]]
    def ch(ws): s="".join(ws); return np.array([(s.count(a),sum(s.count(x) for x in B)) for a,B in ch6],float)
    return T,ch
import zlib; zlib_=lambda s:zlib.crc32(s.encode())
POOL=defaultdict(list); [POOL[BL[n][0]].extend(w for W,_ in L for w in W if "?" not in w) for n,L in ZL.items()]
def edit(w,r):
    o=[]
    for i,c in enumerate(w):
        for x in("kt","CS","oa","TK"):
            if c in x: o.append(w[:i]+x[1-x.index(c)]+w[i+1:])
    if "ee" in w: o.append(w.replace("ee","e",1))
    elif "e" in w: o.append(w.replace("e","ee",1))
    if "aiin" in w: o.append(w.replace("aiin","ain"))
    elif "ain" in w: o.append(w.replace("ain","aiin"))
    if w[:2]=="qo": o.append(w[1:])
    elif w[0]=="o": o.append("q"+w)
    return r.choice(o) if o else w
def copier(k,kind,pc,pe=.25):
    """words: copied (chance pc) from what is in sight, sometimes with one sign changed, else from the block's word list.
    page: whole page above in sight. carry: last 8 lines, also over the page turn. fresh: last 8 lines, nothing at a new page. list: each page has its own short list of 40 words, copies come from it"""
    r=random.Random(f"{k}{kind}{pc}"); T={}; mem=[]; g=None; sl={}
    for n in SEQ:
        P=POOL[BL[n][0]]; T[n]=[]
        if kind!="carry" or BL[n][0]!=g: mem=[]
        g=BL[n][0]; own=[r.choice(P) for _ in range(40)]; own=sl.setdefault(BL[n],own) if kind=="sheetlist" else own
        for ln,top in LAY[n]:
            see=own if kind=="list" else [w for l in (mem if kind=="page" else mem[-8:]) for w in l]; L=[]
            for _ in range(ln):
                if kind=="sheetlist": see=own if r.random()<.6 or not mem else r.choice(mem[-8:])
                if see and r.random()<pc: w=r.choice(see); w=edit(w,r) if r.random()<pe else w
                else: w=r.choice(P)
                L.append(w)
            mem.append(L); T[n].append((L,top))
    return T,vch
def disk(name,k):
    T={}
    if name=="timm":
        L=[w for l in open(f"data/raw/rt2026/data__controls__selfcitation__selfcite_seed{k%3+1}.txt",encoding="utf8") if l[0]!="#" for w in re.split(r"[.\s]+",l) if w]; at=k//3*600
        for n in SEQ:
            T[n]=[]
            for ln,top in LAY[n]: T[n].append(([b.join(w) for w in L[at:at+ln]],top)); at+=ln
        return T,vch
    for m in("A1","A2","B1","B2"):
        X=re.split(r"(?m)^@text .*$",open(f"battle/round3/texts/{name}.{m}.txt",encoding="utf8").read())[1:][k]
        for x in re.split(r"(?m)^@page ",X)[1:]:
            p,_,y=x.partition("\n"); p=p.strip()
            if p in BL: T[p]=[([b.join(w) for w in l[2:].split()],l[0]=="P") for l in y.splitlines() if l[:2] in("P ","L ")]
    return T,vch
S1,S2,S3=.30,.42,.60; CP=dict(page=(.5,.64),carry=(.6,.75),fresh=(.58,.73))   # set by "cal": weak = about half the Voynich likeness inside a page, matched = the same
KINDS={}
for u in("page","side","sheet"):
    for lab,s in(("weak",S1),("matched",S2),("strong",S3)): KINDS[f"a key per {u}, {lab}"]=("cipher",u,s,"key",None)
    KINDS[f"a key per {u}, whole new table"]=("cipher",u,.6,"full",None)
KINDS["b one table"]=("cipher",None,0,"key",None)
for x in("page","carry","fresh"):
    for lab,c in zip(("weak","matched"),CP[x]): KINDS[f"c copy {x}, {lab}"]=("copier",x,c)
KINDS["c list per page"]=("copier","list",.85)
KINDS["g key per sheet + fast drift"]=("cipher","sheet",S1,"keydrift",None); KINDS["g list per sheet + copying"]=("copier","sheetlist",.8)   # added after "cal": mixtures
KINDS["d drift, slow"]=("cipher",160,S2,"drift",None); KINDS["d drift, one page"]=("cipher",40,S2,"drift",None); KINDS["d drift, fast"]=("cipher",12,S2,"drift",None)
KINDS["e subject per page"]=("cipher",None,0,"key","page"); KINDS["e subject per sheet"]=("cipher",None,0,"key","sheet")
for x in("line1","line2","line3","line4","grille","timm"): KINDS["f disk "+x]=("disk",x)
def make(spec,k):
    if spec[0]=="cipher": return cipher(OKB[k%len(OKB)],k//len(OKB),*spec[1:])
    if spec[0]=="copier": return copier(k,*spec[1:])
    return disk(spec[1],k)
def job(a):
    lab,spec,k=a
    try: T,ch=make(spec,k); return lab,k,tests(Text(T,ch),k,300)
    except Exception as e: import traceback; return lab,k,traceback.format_exc()
