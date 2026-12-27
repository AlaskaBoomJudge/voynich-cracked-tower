"""Does a sheet have its own words? Rules in PROTOCOL.md.  run.py known | voynich | bake | report"""
import sys,re,json,random,glob,os,pickle,zlib; import numpy as np; from collections import Counter,defaultdict; from pathlib import Path
from scipy.special import gammaln; from scipy.stats import binom
R=199; H=Path("sheetwords"); OUT=Path(os.environ.get("SWOUT","sheetwords")); LOW,HIGH=2,10
SJ=json.load(open("oneline/sheets.json",encoding="utf8")); SJ=[s for s in SJ if len(s["fol"])==2 and s["g"]!="B-other T"]
PS={p:(s["k"],s["H"]+" "+s["g"]) for s in SJ for p in s["pages"]}; ng=Counter(s["H"]+" "+s["g"] for s in SJ)
PS={p:v for p,v in PS.items() if ng[v[1]]>1}; fol=lambda p:int(re.match(r"f(\d+)",p)[1])
def sq(w):
    for a,b in(("cth","T"),("ckh","K"),("cph","P"),("cfh","F"),("ch","C"),("sh","S")): w=w.replace(a,b)
    return w
def words(s):
    s=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",s); s=re.sub(r"<!.*?>","",s).replace("<->","."); s=re.sub(r"<[^>]*>","",s); s=re.sub(r"\{?\w*@\d+;?","?",s); s=re.sub(r"[{}']","",s)
    return [sq(x) for x in re.split(r"[.,\s]+",s) if x and re.fullmatch("[a-z]+",x)]
def voy(which):
    P={}; pg=None
    for l in open({"ZL":"data/raw/zl/ZL3b-n.txt","IT":"replication/IT2a-n.txt"}[which],encoding="utf8",errors="replace"):
        if m:=re.match(r"<(f\w+)>\s*<!",l): pg=m[1]; continue
        m=re.match(r"<f\w+\.\w+,.P.>\s*(.*)",l)
        if m and pg in PS:
            w=words(m[1]); 
            if w: P.setdefault(pg,[]).append(w)
    return P
ZL=voy("ZL"); FULL=list(ZL); RED=[p for p in FULL if PS[p][1] in("1 A-plants","3 B-stars")]
# small layout: two groups, each split in the two halves the fakes were written in (each half has its own learned model, so leaves may only be compared inside a half)
HALF={x[7:].strip():m for m in("A1","A2","B1","B2") for x in open(f"battle/round3/texts/line1.{m}.txt",encoding="utf8") if x.startswith("@sheet")}
RED=[p for p in RED if PS[p][0] in HALF]
def fill(W,layout,order,seed):
    """pour a text into the Voynich page and line lengths: bound = page after page; pamphlet = sheet after sheet, leaf a then leaf b"""
    o=list(layout)
    if order=="pamphlet":
        first={}; [first.setdefault(PS[p][0],i) for i,p in enumerate(o)]; o.sort(key=lambda p:(first[PS[p][0]],layout.index(p)))
    need=sum(len(l) for p in o for l in ZL[p])
    if len(W)<need: return None
    i=random.Random(seed).randrange(len(W)-need+1); P={}
    for p in o:
        P[p]=[]
        for l in ZL[p]: P[p].append(W[i:i+len(l)]); i+=len(l)
    return P
def fake(files,k):
    P={}
    for f in files:
        T=re.split(r"(?m)^@text .*$",open(f,encoding="utf8").read())[1:]
        if k>=len(T): return None
        for x in re.split(r"(?m)^@page ",T[k])[1:]:
            p,_,b=x.partition("\n"); p=p.strip()
            if p in PS: P[p]=[w for w in (words(l[2:]) for l in b.splitlines() if l[:2] in("P ","L ")) if w]
    return P
def loose(W,seed,rate=.5):
    """one free spelling change in half of the words that allow one"""
    r=random.Random(seed); o=[]; sub=[("i","y"),("y","i"),("u","v"),("v","u"),("ae","e"),("ph","f"),("ti","ci"),("ci","ti"),("ss","s"),("ll","l"),("tt","t"),("cc","c"),("ff","f"),("nn","n"),("mp","np"),("mb","nb"),("z","s"),("s","z"),("qu","cu"),("ch","c"),("h",""),("k","c"),("ß","ss")]
    for w in W:
        if len(w)>2 and r.random()<rate:
            c=[w.replace(a,b,1) for a,b in sub if a in w]+[w[:-1] if w[-1]=="e" else w+"e" if w[-1] in "nlrt" else w]; w=r.choice(c) or w
        o.append(w)
    return o
def disguise(W,seed):
    A=sorted({c for w in W for c in w}); B=A[:]; random.Random(seed).shuffle(B); t=str.maketrans(dict(zip(A,B))); return [w.translate(t) for w in W]
# ---------- measures
MUL=np.uint64(1099511628211)
def lC(n,k): return np.where(n>=k,gammaln(np.maximum(n,0)+1)-gammaln(k+1)-gammaln(np.maximum(n-k,0)+1),-np.inf)
class Lay:
    def __init__(s,P,small=False):
        s.leaf=[];s.half=[];L={};HF=[];s.W=[]
        for p in sorted(P,key=lambda p:FULL.index(p)):
            k=(PS[p][1]+(" half "+HALF[PS[p][0]][1] if small else ""),PS[p][0],fol(p)); i=L.setdefault(k,len(L)); w=[x for l in P[p] for x in l]; h=len(w)//2
            for q in(w[:h],w[h:]):
                HF.append((i,p)); s.leaf+=[i]*len(q); s.half+=[len(HF)-1]*len(q); s.W+=q
        s.L=list(L); s.leaf=np.array(s.leaf); s.half=np.array(s.half); s.n=np.bincount(s.leaf,minlength=len(L)); g=[k[0] for k in s.L]; sh=[k[1] for k in s.L]
        s.sheet=np.array([sorted(set(sh)).index(x) for x in sh]); s.G=[]; s.gn=[]
        for x in sorted(set(g)):
            i=[j for j in range(len(g)) if g[j]==x and s.n[j]>=40]; c=Counter(s.sheet[i]); i=[j for j in i if c[s.sheet[j]]==2]
            i=sorted(i,key=lambda j:(s.sheet[j],j))
            if len(i)>=4: s.G.append(np.array(i)); s.gn.append(x)        # inside a group, leaves 2k and 2k+1 are one sheet
        s.nh=np.bincount(s.half,minlength=len(HF)); s.kind=np.full((len(HF),)*2,-1)
        for a in range(len(HF)):
            for b in range(a):
                (i,p),(j,q)=HF[a],HF[b]
                if g[i]!=g[j] or min(s.nh[a],s.nh[b])<20: continue
                s.kind[a,b]=0 if p==q else 1 if i==j else 2 if sh[i]==sh[j] else 3 if abs(s.L[i][2]-s.L[j][2])==1 else 4
    def table(s,ids):
        u,v=np.unique(ids,return_inverse=True); c=np.bincount(v); ok=(c>=LOW)&(c<=HIGH); m=np.cumsum(ok)-1; k=ok[v]; return m[v[k]],k,ok.sum(),u
    def stat(s,ids,full=False,prof=False):
        t,k,n,_=s.table(ids); C=np.zeros((len(s.L),n),np.float32); np.add.at(C,(s.leaf[k],t),1)
        sa=[];de=[];q3s=[0,0];q3=[0,0];SH=[];priv=clear=0
        for G in s.G:
            c=C[G]; N=s.n[G]; m=N.min(); tab=1-np.exp(lC(N[:,None]-np.arange(HIGH+1)[None],m)-lC(N,m)[:,None]); p=np.take_along_axis(tab,c.astype(int),1); S=p@p.T; np.fill_diagonal(S,0); SH.append(S)
            r=len(G); z=np.arange(0,r,2); a=S[z,z+1].sum(); d=(S.sum()/2-a)/(r*(r-2)/2)*(r//2); sa.append(a); de.append(d)
            B=(c>0).astype(np.float32); K=B@B.T; np.fill_diagonal(K,0); pr=K*(K-1)/2; a=pr[z,z+1].sum(); q3s[0]+=a; q3s[1]+=(pr.sum()/2-a)/(r*(r-2)/2)*(r//2)
            f=B.sum(1); M=np.outer(f,f); np.fill_diagonal(M,0); M*=K.sum()/M.sum(); q3[0]+=pr.sum(); q3[1]+=(M**2/2).sum()
            on=c[z]+c[z+1]; both=(c[z]>0)&(c[z+1]>0)&(2*on>=C.sum(0)); priv+=both.sum(); i,j=np.where(both); clear+=(binom.sf(on[i,j]-1,c.sum(0)[j],(N[z]+N[z+1])[i]/N.sum())<.001).sum() if len(i) else 0
        o=[sum(sa)/sum(de),q3s[0]/max(q3s[1],.01),q3[0]/max(q3[1],.01),priv,clear]+[a/max(d,1e-9) for a,d in zip(sa,de)]
        if prof:
            D=np.zeros((len(s.nh),n),np.float32); np.add.at(D,(s.half[k],t),1); tab=1-np.exp(lC(np.maximum(s.nh,20)[:,None]-np.arange(HIGH+1)[None],20)-lC(np.maximum(s.nh,20),20)[:,None]); p=np.take_along_axis(tab,D.astype(int),1); S=p@p.T; o+=[S[s.kind==i].mean()*100 if (s.kind==i).any() else np.nan for i in range(5)]
        return (np.array(o),SH,C) if full else np.array(o)
def deal(SH,obs,r,n=4999):
    """deal leaves to sheets inside groups"""
    tot=[S.sum()/2 for S in SH]; a=np.zeros(n);d=np.zeros(n)
    for S,T in zip(SH,tot):
        m=len(S); p=np.argsort(r.random((n,m)),1); x=S[p[:,::2],p[:,1::2]].sum(1); a+=x; d+=(T-x)/(m*(m-2)/2)*(m//2)
    return (1+(a/d>=obs-1e-9).sum())/(n+1)
def hashes(X,n):
    """code of each row's first n[i] signs, codes can be glued: h(xy)=h(x)*M^len(y)+h(y)"""
    h=np.zeros(len(X),np.uint64)
    for j in range(X.shape[1]): h=np.where(j<n,h*MUL+X[:,j].astype(np.uint64),h)
    return h
class Rivals:
    def __init__(s,lay,r):
        s.y=lay; s.r=r; W=lay.W; A={c:i+1 for i,c in enumerate(sorted({c for w in W for c in w}))}; K=s.K=len(A)+1; s.len=np.array([len(w) for w in W]); X=s.X=np.zeros((len(W),s.len.max()+1),int)
        for i,w in enumerate(W): X[i,:len(w)]=[A[c] for c in w]
        s.id=hashes(X,s.len); prev1=np.c_[np.zeros(len(W),int),X[:,:-1]]; prev2=np.c_[np.zeros((len(W),2),int),X[:,:-2]]; ok=np.arange(X.shape[1])[None]<=s.len[:,None]
        ctx=prev2*K+prev1; row=np.repeat(np.arange(len(W)),ok.sum(1)); s.st=(ctx*K+X)[ok]; s.row=row; s.g=np.array([k[0] for k in lay.L]); s.sh=lay.sheet
        tl=lay.leaf[row]; odd=np.arange(len(W))[row]//7%2; n=K**3; cnt=lambda q:np.bincount(s.st[q],minlength=n).astype(float); s.C=[cnt(tl==i) for i in range(len(lay.L))]; s.lean={}; s.lean2={}
        for g in sorted(set(s.g)):                       # lean of the chain: best guess of the unseen half of each leaf
            I=[i for i in range(len(s.g)) if s.g[i]==g]; T=sum(s.C[i] for i in I); sc=Counter(); uni=(T.reshape(-1,K).sum(0)+.5)/(T.sum()+.5*K)
            for i in I:
                j=[x for x in I if s.sh[x]==s.sh[i] and x!=i]; B=s.C[j[0]] if j else 0*T
                for o in(0,1):
                    te=cnt((tl==i)&(odd==o)); tr=s.C[i]-te; q=np.nonzero(te)[0]; c=q//K
                    for lam in(0,1,3,10,30,100):
                        for mu in(0,1,3,10,30):
                            Q=(T-te+lam*tr+mu*B).reshape(-1,K); p=(Q[c,q%K]+2*uni[q%K])/(Q[c].sum(1)+2); sc[lam,mu]+=te[q]@np.log(p)
            s.lean[g]=max((k for k in sc if k[1]==0),key=sc.get)[0]; s.lean2[g]=max(sc,key=sc.get)
    def chain(s,both=False,n=R,keep=False):
        K=s.K; O=np.empty((n,len(s.y.W)),np.uint64); T={g:sum(s.C[i] for i in range(len(s.g)) if s.g[i]==g) for g in set(s.g)}; keepx=[]
        for i,g in enumerate(s.g):
            lam,mu=s.lean2[g] if both else (s.lean[g],0); Q=T[g]+lam*s.C[i]
            for j in range(len(s.g)):
                if mu and j!=i and s.sh[j]==s.sh[i]: Q=Q+mu*s.C[j]
            Q=Q.reshape(-1,K); t=Q.sum(1); cum=np.cumsum(Q,1)/np.maximum(t,1)[:,None]; cum[:,-1]=1; cum[t==0]=1; flat=(cum+np.arange(len(Q))[:,None]).ravel(); pos=np.where(s.y.leaf==i)[0]; m=len(pos)*n
            c=np.zeros(m,int); h=np.zeros(m,np.uint64); live=np.arange(m); xs=np.zeros((m,26),np.int8) if keep else None
            for j in range(25):
                a=np.minimum(np.searchsorted(flat,c[live]+s.r.random(len(live)),side="right"),(c[live]+1)*K-1)-c[live]*K; go=a>0; live=live[go]; a=a[go]
                if not len(live): break
                h[live]=h[live]*MUL+a.astype(np.uint64); c[live]=c[live]%K*K+a
                if keep: xs[live,j]=a
            O[:,pos]=h.reshape(n,-1); 
            if keep: keepx.append((pos,xs.reshape(n,len(pos),26)))
        return (O,keepx) if keep else O
    def halves(s,n=R):
        cut=(s.len+s.r.integers(0,2,len(s.len)))//2; a=hashes(s.X,cut); Y=np.zeros_like(s.X)
        for i in range(len(cut)): k=s.len[i]-cut[i]; Y[i,:k]=s.X[i,cut[i]:s.len[i]]
        k=s.len-cut; b=hashes(Y,k); pw=np.array([pow(int(MUL),int(x),2**64) for x in range(40)],np.uint64)[k]; O=np.empty((n,len(k)),np.uint64)
        L=[np.where(s.y.leaf==i)[0] for i in range(len(s.y.L))]
        for t in range(n):
            q=np.empty(len(k),int)
            for p in L: q[p]=s.r.permutation(p)
            O[t]=a*pw[q]+b[q]
        return O
def lev(A,B,cap=99):
    """edit distances between two word lists"""
    al={c:i+1 for i,c in enumerate(sorted({c for w in A+B for c in w}))}; D=np.zeros((len(A),len(B)),np.int8); by=lambda X:[(n,[i for i,w in enumerate(X) if len(w)==n]) for n in sorted({len(w) for w in X})]
    for m,I in by(A):
        x=np.array([[al[c] for c in A[i]] for i in I])
        for n,J in by(B):
            y=np.array([[al[c] for c in B[j]] for j in J]); row=[np.full((len(I),len(J)),j,np.int8) for j in range(n+1)]
            for i in range(m):
                new=[row[0]+1]
                for j in range(n): new.append(np.minimum(np.minimum(row[j+1],new[j])+1,row[j]+(x[:,i][:,None]!=y[:,j][None])))
                row=[z.astype(np.int8) for z in new]
            D[np.ix_(I,J)]=row[n]
    return D
def q2(y,C,ids,r,table=False):
    t,k,n,u=y.table(ids); W=np.array(y.W,object); tot=Counter(y.W); name=[None]*n
    for a,b in zip(t,W[k]): name[a]=b
    com=[w for w,c in tot.items() if c>HIGH]; D=lev(name,com); near=D.min(1).astype(float); who=D.argmin(1); per=[]
    for G,g in zip(y.G,y.gn):
        c=C[G]; z=np.arange(0,len(G),2); on=c[z]+c[z+1]; N=y.n[G]
        for i,j in zip(*np.where((c[z]>0)&(c[z+1]>0)&(2*on>=C.sum(0)))): per.append((g,G,int(z[i]),int(j),binom.sf(on[i,j]-1,c.sum(0)[j],(N[z]+N[z+1])[i]/N.sum())))
    if not per: return dict(npriv=0)
    P=sorted({x[3] for x in per}); cnt=np.array([tot[w] for w in name]); ln=np.array([len(w) for w in name]); isp=np.zeros(n,bool); isp[P]=1; pool=[]
    for j in P:
        for dl in(0,1,2,99):
            q=np.where(~isp&(cnt==cnt[j])&(abs(ln-ln[j])<=dl))[0]
            if len(q)>4: break
        pool.append(q)
    ok=[i for i,q in enumerate(pool) if len(q)]; a=near[[P[i] for i in ok]].mean(); sim=sum(near[pool[i]][r.integers(0,len(pool[i]),2000)] for i in ok)/len(ok); a1=(near[[P[i] for i in ok]]<=1).mean(); s1=np.mean([(near[pool[i]]<=1).mean() for i in ok])
    # near-copies: rare words (any count up to 10) one sign from a private word, on the same sheet?
    rare=[w for w,c in tot.items() if c<=HIGH]; ri={w:i for i,w in enumerate(rare)}; CR=np.zeros((len(y.L),len(rare)))
    for l,w in zip(y.leaf,y.W):
        if w in ri: CR[l,ri[w]]+=1
    E=lev([name[j] for j in P],rare)==1; O=0;e=0;sim2=0
    for g in {x[0] for x in per}:
        q=[x for x in per if x[0]==g]; G=q[0][1]; z=np.arange(0,len(G),2); S=CR[G][z]+CR[G][z+1]; share=(y.n[G][z]+y.n[G][z+1])/y.n[G].sum(); M=np.array([S@E[P.index(x[3])] for x in q]); s0=np.array([x[2]//2 for x in q]); T=M.sum(1); O+=M[np.arange(len(q)),s0].sum(); e+=(T*share[s0]).sum(); M2=M/share[None]*share.mean()
        o0=M2[np.arange(len(q)),s0].sum(); pm=np.argsort(r.random((2000,len(z))),1); sim2=sim2+M2[np.arange(len(q))[None],pm[:,s0]].sum(1); q0=globals().setdefault("_",0); globals()["_"]=q0+o0
    o0=globals().pop("_"); d=dict(npriv=len(P),far=a-sim.mean(),p_far=(1+(sim>=a).sum())/2001,p_close=(1+(sim<=a).sum())/2001,one=a1,one_other=s1,crowd=O/max(e,1e-9),p_crowd=(1+(sim2>=o0-1e-9).sum())/2001)
    if table: d["rows"]=sorted([(p,g,name[j],y.L[G[z]][1],[int(C[G[z],j]),int(C[G[z+1],j])],int(tot[name[j]]),com[who[j]],int(near[j]),G[z],G[z+1],int(C[G][:,j].sum())) for g,G,z,j,p in per],key=lambda x:x[0])
    return d
def analyze(P,seed,table=False,plus=True,small=False):
    y=Lay(P,small); r=np.random.default_rng(zlib.crc32(str(seed).encode())); V=Rivals(y,r); o,SH,C=y.stat(V.id,True,True); d=dict(obs=o,gn=y.gn,words=len(y.W),lean=V.lean,lean2=V.lean2,p_deal=deal(SH,o[0],r))
    for nm,f in(("a",V.chain),("b",V.halves))+((("a+",lambda:V.chain(True)),) if plus else ()):
        X=np.array([y.stat(i,prof=True) for i in f()]); d[nm]=X.mean(0); d["p_"+nm]=(1+(X>=o-1e-9).sum(0))/(len(X)+1)
    d["q2"]=q2(y,C,V.id,r,table); return d
def books():
    sys.path[:0]=["src"]; import controls as K; B={}
    rd=lambda f:re.findall(r"[^\W\d_]+",Path(f).read_text(encoding="utf8",errors="ignore").lower())
    for f in sorted(glob.glob("data/raw/medieval_books/*.txt")): B[Path(f).stem]=rd(f)
    for f in glob.glob("data/raw/latin_verse/[a-z]*.txt")+glob.glob("data/raw/old_turkish/*.txt"): B[Path(f).stem]=rd(f)
    B.pop("SOURCE",0); B["pliny_latin"]=K.pliny(); B["simplicissimus_german"]=K.german(); B["italian_26166"]=K.italian(); return B
def job(j):
    kind,name,layout,order,k=j; L=FULL if layout=="full" else RED
    if kind in("book","loose","disguised"):
        W=books()[name]; W=loose(W,k) if kind=="loose" else disguise(W,k) if kind=="disguised" else W; P=fill(W,L,order,name+layout+str(k))
    elif kind=="stream":
        sys.path[:0]=["src"]; import controls as K
        W=[sq(w) for w in K.naibbe_greshko()] if name.startswith("naibbe") else [sq(w) for w in re.findall(r"[a-z]+",Path("data/raw/rivals/timm/generated_text.txt").read_text())] if name=="timm_own_text" else [sq(w) for l in K.self_citation(int(name[-1])) for w in l]; P=fill(W,L,order,name+layout+str(k))
    else: P=fake([f"{name}.{m}.txt" for m in("A1","A2","B1","B2")],k)
    return (j,analyze(P,str(j[1:]),small=layout=="small")) if P else (j,None)
def bake(j):
    """false alarms: chain text of the Voynich, itself put through the test"""
    y=Lay(ZL); r=np.random.default_rng(1000+j); V=Rivals(y,r); O,kx=V.chain(True,1,True); W=np.empty(len(y.W),object); A="?"+"".join(sorted({c for w in y.W for c in w}))
    for pos,x in kx:
        for p,w in zip(pos,x[0]): W[p]="".join(A[c] for c in w if c)
    q=defaultdict(list); ix=0; P={}
    pg=[p for p in sorted(ZL,key=FULL.index)]
    for p in pg: n=sum(map(len,ZL[p])); P[p]=[list(W[ix:ix+n])]; ix+=n
    d=analyze(P,j); return j,d
if __name__=="__main__":
    from concurrent.futures import ProcessPoolExecutor; mode=sys.argv[1]
    if mode=="known":
        B=books(); nf=sum(len(l) for p in FULL for l in ZL[p]); nr=sum(len(l) for p in RED for l in ZL[p]); J=[]
        for n,W in B.items():
            for o in("bound","pamphlet"):
                if len(W)>=nr: J+=[("book",n,"small",o,0)]+[("loose",n,"small",o,0)]*(o=="pamphlet")
                if len(W)>=nf: J+=[("book",n,"full",o,0)]+[("loose",n,"full",o,0)]*(o=="pamphlet")
            if len(W)>=nr: J.append(("disguised",n,"small","pamphlet",0))
        for n in("timm_1","timm_2","timm_3","timm_own_text","naibbe_pliny"): J+=[("stream",n,l,o,0) for l in("small","full") for o in("bound","pamphlet")]
        for d in("battle/texts","battle/round2/texts","battle/round3/texts","astra_llm/entries"):
            for f in sorted(glob.glob(d+"/*.A1.txt")): J+=[("fake",f[:-7].replace("\\","/"),"small","own",k) for k in range(2)]
        print(len(J),"jobs; words full, small:",nf,nr,flush=True); res=[]
        with ProcessPoolExecutor(4) as p:
            for i,x in enumerate(p.map(job,J)):
                if x[1]: res.append(x)
                if i%10==0: pickle.dump(res,open(OUT/"known.pkl","wb")); print(i,flush=True)
        pickle.dump(res,open(OUT/"known.pkl","wb"))
    if mode=="voynich": pickle.dump({(w,l):analyze({p:v for p,v in voy(w).items() if l=="full" or p in RED},w+l,True,small=l=="small") for w in("ZL","IT") for l in("full","small")},open(OUT/"voynich.pkl","wb"))
    if mode=="bake":
        with ProcessPoolExecutor(4) as p: pickle.dump(list(p.map(bake,range(int(sys.argv[2])))),open(OUT/"bake.pkl","wb"))
