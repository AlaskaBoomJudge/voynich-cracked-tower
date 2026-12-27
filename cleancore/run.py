"""Ten results on full text, thinned full text and core. python cleancore/run.py [quick] ; rules in PROTOCOL.md"""
import sys,os,re,glob,time,pickle,random,difflib,itertools,unicodedata; sys.path[:0]=["cleancore","edges/fit"]
import numpy as np; from collections import Counter,defaultdict; from core import *
from concurrent.futures import ProcessPoolExecutor
QS=["1 like words crowd (40 words)","2 word end goes with next start","3 ch/sh and a following q","4 neighbor lengths go together","5 two-apart alike","6 page flavor","7 two leaves of a sheet","8 foot of front, head of own back","9 matching endings","10 rare words travel together"]
def edit1(V):
    """matrix over word kinds: 2 same, 1 one sign apart, 0 other"""
    n=len(V); M=np.zeros((n,n),np.uint8); D=defaultdict(list); ix={w:i for i,w in enumerate(V)}
    for i,w in enumerate(V):
        for k in range(len(w)):
            D[k,w[:k],w[k+1:]].append(i); j=ix.get(w[:k]+w[k+1:])
            if j is not None: M[i,j]=M[j,i]=1
    for v in D.values():
        if len(v)>1: v=np.array(v); M[v[:,None],v[None]]=1
    M[np.arange(n),np.arange(n)]=2; return M
class Text:
    """tokens -> arrays; mask chooses the words that count"""
    def __init__(s,T,alpha="L"):
        f=units if alpha=="U" else str; s.alpha=alpha; s.w=[f(t["w"]) if t["w"]!="?" else "?" for t in T]; s.ok=np.array([w!="?" for w in s.w]); s.core=np.array([not t["why"] for t in T])&s.ok
        idx=lambda k:np.unique([k(t) for t in T],return_inverse=True); s.bn=[b for b in dict.fromkeys(t["b"] for t in T)]; s.b=np.array([s.bn.index(t["b"]) for t in T])
        cod=lambda k:(lambda d:np.array([d.setdefault(k(t),len(d)) for t in T]))({}); s.s=cod(lambda t:t["s"]); s.p=cod(lambda t:t["p"]); s.l=cod(lambda t:(t["p"],t["l"])); s.lf=np.array([t["leaf"] for t in T]); s.sd=np.array([t["side"]=="v" for t in T],int)
        s.V=sorted(set(s.w)-{"?"}); ix={w:i for i,w in enumerate(s.V)}; ix["?"]=0; s.id=np.array([ix[w] for w in s.w]); s.nS=s.s.max()+1; s.sb=np.array([s.b[np.argmax(s.s==i)] for i in range(s.nS)])
        A={c:i for i,c in enumerate(sorted({c for w in s.V for c in w}))}; s.K=len(A); s.end=np.array([A[w[-1]] for w in s.V]); s.beg=np.array([A[w[0]] for w in s.V]); s.len=np.array([len(w) for w in s.V],float); s.E=edit1(s.V)
        C,S,q=("C","S","Q") if alpha=="U" else ("ch","sh","q"); last=lambda w:-1 if max(w.rfind(C),w.rfind(S))<0 else int(w.rfind(S)>w.rfind(C)); s.bench=np.array([last(re.sub("cth|ckh|cph|cfh","T",w)) for w in s.V]); s.q=np.array([w.startswith(q) for w in s.V],int)
        G={}; R=[]; 
        for i,w in enumerate(s.V):
            z="^"+w+"$"; R+=[(i,G.setdefault(z[k:k+2],len(G))) for k in range(len(z)-1)]
        R=np.array(R); s.X=np.zeros((len(s.V),len(G)),np.float32); np.add.at(s.X,(R[:,0],R[:,1]),1); c=s.X[s.id[s.ok]].sum(0); s.X=s.X[:,np.argsort(-c)[:300]]
    def mask(s,kind,r=None):
        if kind=="full": return s.ok
        if kind=="core": return s.core
        m=np.zeros(len(s.ok),bool)
        for p in range(s.p.max()+1):      # the core's pattern of kept and cut words, moved to a random place on the same page
            i=np.where((s.p==p)&s.ok)[0]; c=s.core[i]; m[i]=np.roll(c,r.integers(len(i))) if len(i) else c
        return m
def order(t,m,R,r):
    """questions 1 to 5. Words trade places only inside their page, among the places that count"""
    pos=np.where(m)[0]; n=len(m); L=lambda d:(lambda a:a[m[a]&m[a+d]&(t.l[a]==t.l[a+d])])(np.arange(n-d)); a1=L(1); a2=L(2); a2=a2[m[a2+1]]; a3=L(3); a3=a3[m[a3+1]&m[a3+2]]
    I=[];J=[]
    for d in range(1,41): x=np.arange(n-d); x=x[m[x]&m[x+d]&(t.p[x]==t.p[x+d])]; I.append(x); J.append(x+d)
    I=np.concatenate(I);J=np.concatenate(J); S=t.nS; K=t.K; s1=t.s[a1]; NB=len(t.bn); nb=np.bincount(t.b[a1],minlength=NB).astype(float); wb=nb/nb.sum(); sbI=t.s[I]; s2=t.s[a2]
    def tab(v):
        a,b=v[a1],v[a1+1]; x,y=t.len[a],t.len[b]; be=t.bench[a]; k=be>=0
        return (np.bincount(sbI[t.E[v[I],v[J]]==1],minlength=S).astype(float),np.bincount(s1*K*K+t.end[a]*K+t.beg[b],minlength=S*K*K).reshape(S,-1).astype(float),np.bincount(s1[k]*4+be[k]*2+t.q[b[k]],minlength=4*S).reshape(S,4).astype(float),
            np.array([np.bincount(s1,q,minlength=S) for q in(np.ones(len(x)),x,y,x*y,x*x,y*y)]).T,*(np.bincount(t.s[z][t.E[v[z],v[z+d]]>0],minlength=S).astype(float) for z,d in((a2,2),(a1,1),(a3,3))))
    def mi(c):
        c=c.reshape(K,K); N=c.sum()
        if not N: return 0.
        e=np.outer(c.sum(1),c.sum(0)); k=c>0; return 1000*(c[k]*np.log2(c[k]*N/e[k])).sum()/N
    def lor(c): c=c+.5; return np.log(c[3]*c[0]/c[1]/c[2])
    def cor(c):
        N,x,y,xy,xx,yy=c; d=(N*xx-x*x)*(N*yy-y*y); return (N*xy-x*y)/np.sqrt(d) if N>2 and d>0 else 0.
    def scal(T,rows=None):
        """-> 7 x (blocks+all); rows 6 and 7: likeness one and three apart, for comparison with two apart"""
        o=np.zeros((7,NB+1)); rows=np.arange(S) if rows is None else rows
        for b in range(NB):
            i=rows[t.sb[rows]==b]; o[:,b]=[T[0][i].sum(),mi(T[1][i].sum(0)),lor(T[2][i].sum(0)),cor(T[3][i].sum(0)),T[4][i].sum(),T[5][i].sum(),T[6][i].sum()]
        for q in range(7): o[q,NB]=o[q,:NB].sum() if q in(0,4,5,6) else (o[q,:NB]*wb).sum()
        return o
    o=tab(t.id); O=scal(o); Z=[];keep=[]; v=t.id.copy()
    for k in range(R):
        q=pos[np.lexsort((r.random(len(pos)),t.p[pos]))]; v[pos]=t.id[q]; T=tab(v); Z.append(scal(T)); 
        if k<8: keep.append(T)
    Z=np.array(Z); mu=Z.mean(0); eff=lambda O,mu:np.where(np.array([1,0,0,0,1,1,1])[:,None]>0,100*(O/np.maximum(mu,1e-9)-1),O-mu); B=[]
    for _ in range(200 if R>=300 else 40):
        rows=np.concatenate([r.choice(i,len(i)) for i in(np.where(t.sb==b)[0] for b in range(NB))]); B.append(eff(scal(o,rows),np.mean([scal(x,rows) for x in keep],0))[:,NB])
    d=abs(O-mu); return dict(e=eff(O,mu),p=(1+(abs(Z-mu)>=d-1e-9).sum(0))/(R+1),z=(O-mu)/np.maximum(Z.std(0),1e-9),lo=np.percentile(B,2.5,0),hi=np.percentile(B,97.5,0),n=[len(I),len(a1),int((t.bench[t.id[a1]]>=0).sum()),len(a1),len(a2)])
def vecs(t,G):
    X=np.array([np.sqrt(t.X[t.id[g]].sum(0)) for g in G]); return X/np.maximum(np.linalg.norm(X,axis=1,keepdims=True),1e-9)
def cosm(A,B): A=A.astype(float);B=B.astype(float);A=A-A.mean(0);B=B-B.mean(0); return (A/(np.linalg.norm(A,axis=1,keepdims=True)+1e-9))@(B/(np.linalg.norm(B,axis=1,keepdims=True)+1e-9)).T
def dealt(Ms,R,r):
    """list of sheet x sheet likeness; own sheet against sheets dealt anew inside each block"""
    out=[];ob=0;z=0;n=0
    for M in Ms:
        k=len(M)
        if k<3: out.append((np.nan,1.,k)); continue
        f=np.nanmean(M); M=np.where(np.isnan(M),f,M); own=np.trace(M); off=(M.sum()-own)/(k*(k-1)); P=np.array(list(itertools.permutations(range(k)))) if k<=6 else np.argsort(r.random((R,k)),1); s=M[np.arange(k),P].sum(1); out.append((own/k-off,(s>=own-1e-9).mean() if k<=6 else (1+(s>=own-1e-9).sum())/(R+1),k))
        ob+=own-k*off; z=z+(s[r.integers(0,len(s),R)]-k*off); n+=k
    return out+[(ob/max(n,1),(1+(z>=ob-1e-9).sum())/(R+1),n)]
def pages(t,m,R,r):
    """questions 6 to 8; whole sheets are dealt"""
    M6=[];M7=[];M8=[];own=[];turn=[]; pw=[np.where((t.p==p)&m)[0] for p in range(t.p.max()+1)]
    for b in range(len(t.bn)):
        P=[p for p in range(len(pw)) if len(pw[p])>=16 and t.b[pw[p][0]]==b]; M=np.zeros((0,0))
        if P:
            E=cosm(vecs(t,[pw[p][:len(pw[p])//2] for p in P]),vecs(t,[pw[p][len(pw[p])//2:] for p in P])); sh=np.array([t.s[pw[p][0]] for p in P]); U=sorted(set(sh)); M=np.array([[np.diag(E[np.ix_(sh==a,sh==a)]).mean() if a==c else E[np.ix_(sh==a,sh==c)].mean() for c in U] for a in U])
            for a in U:
                e=E[np.ix_(sh==a,sh==a)]; k=len(e)
                if k>1: own.append((b,np.trace(e)/k-(e.sum()-np.trace(e))/k/(k-1)))
        M6.append(M); F=[]
        for a in range(t.nS):
            if t.sb[a]!=b: continue
            x=[np.where((t.s==a)&(t.lf==k)&m)[0] for k in(0,1)]
            if min(map(len,x))>=30: F.append(x)
        M7.append(cosm(vecs(t,[x[0] for x in F]),vecs(t,[x[1] for x in F])) if len(F)>2 else np.zeros((0,0)))
        A=[];H=[];A2=[];H2=[];key=[]
        for a in range(t.nS):
            if t.sb[a]!=b: continue
            for k in(0,1):
                f,g=(np.where((t.s==a)&(t.lf==k)&(t.sd==v)&m)[0] for v in(0,1))
                if min(len(f),len(g))>=24: A.append(f[-(len(f)//3):]); H.append(g[:len(g)//3]); A2.append(g[-(len(g)//3):]); H2.append(f[:len(f)//3]); key.append((a,k))
        if len({k[0] for k in key})<3: M8.append(np.zeros((0,0))); continue
        E=cosm(vecs(t,A),vecs(t,H)); d=np.diag(E)-np.diag(cosm(vecs(t,A2),vecs(t,H2))); ks=np.array([k[0] for k in key]); ds=np.array([d[ks==u].sum() for u in sorted(set(ks))]); sg=np.array(list(itertools.product([-1,1],repeat=len(ds)))) if len(ds)<=12 else r.choice([-1,1],(4000,len(ds))); turn.append((t.bn[b],d.mean(),int((d>0).sum()),len(d),((sg*ds).sum(1)>=ds.sum()-1e-9).mean())); U=sorted({k[0] for k in key}); D={k:i for i,k in enumerate(key)}
        M8.append(np.array([[np.mean(x) if (x:=[E[D[a,k],D[c,k]] for k in(0,1) if (a,k) in D and (c,k) in D]) else np.nan for c in U] for a in U]))
    x=np.array([v for _,v in own]) if own else np.zeros(1); sg=r.choice([-1,1],(R,len(x))); w=(x.mean(),(1+((sg*x).mean(1)>=x.mean()).sum())/(R+1),len(x))
    return dealt(M6,R,r),dealt(M7,R,r),dealt(M8,R,r),w,turn
def endings(t,m,r,R=20,splits=10):
    """question 9: thousandths of a bit by which a word's last two signs tell a DIFFERENT ending on the next word; page, next first sign, last-place held. Learned on half of the sheets"""
    a=np.arange(len(m)-1); a=a[m[a]&m[a+1]&(t.l[a]==t.l[a+1])]; e=[w[-2:] for w in t.V]; c=Counter(e[i] for i in t.id[m]); top={x:i for i,(x,_) in enumerate(c.most_common(25))}; ec=np.array([top.get(x,25) for x in e]); e1=ec[t.id[a]]; e2=ec[t.id[a+1]]
    lastw=np.r_[t.l[1:]!=t.l[:-1],True][a+1]; _,g=np.unique(np.c_[t.p[a],t.beg[t.id[a+1]],lastw],axis=0,return_inverse=True); g=g.ravel(); S=t.nS; sh=t.s[a]; bys=lambda y:np.bincount(sh*676+e1*26+y,minlength=S*676).reshape(S,26,26).astype(np.float32); O=bys(e2); base=np.argsort(g,kind="stable"); N=[]
    for _ in range(R): o=np.lexsort((r.random(len(g)),g)); y=np.empty_like(e2); y[base]=e2[o]; N.append(bys(y))
    N=np.array(N); dif=~np.eye(26,dtype=bool); dif[25,25]=True
    def sc(rows,k):
        v=[]
        for _ in range(k):
            q=r.permutation(rows); h=len(q)//2
            for tr,te in((q[:h],q[h:]),(q[h:],q[:h])): w=np.log2((O[tr].sum(0)+2)/(N[:,tr].sum((0,1))/R+2))*dif; v.append(1000*((O[te].sum(0)*w).sum()-(N[:,te].sum((0,1))/R*w).sum())/max(O[te].sum(),1))
        return np.mean(v)
    al=np.arange(S); o=[sc(np.where(t.sb==b)[0],splits) if (t.sb==b).sum()>3 else np.nan for b in range(len(t.bn))]+[sc(al,splits*2)]; gr=r.permutation(S)%8; j=[sc(al[gr!=k],splits) for k in range(8)]; return o,np.sqrt(7/8*((np.array(j)-np.mean(j))**2).sum()),len(a)
def rare(t,m,R,r):
    """question 10: words used 2 to 10 times in a block; pairs together on two or more sheets, against the count expected from how many each sheet shares. Rival a: mixed halves of the page's own words. Rival b: words dealt to other sheets of the block"""
    pos=np.where(m)[0]; W=np.array(t.w,object)[pos]; s=t.s[pos]; b=t.b[pos]; NB=len(t.bn); pg=t.p[pos]; ln=np.array([len(w) for w in W]); g=[np.where(pg==p)[0] for p in np.unique(pg)]; gb=[np.where(b==k)[0] for k in range(NB)]
    def st(ids):
        o=[];A=[0,0]
        for k in range(NB):
            i=gb[k]; u,x,c=np.unique(ids[i],return_inverse=True,return_counts=True); ok=((c>=2)&(c<=10))[x]; M=np.zeros((t.nS,len(u)),np.float32); M[s[i][ok],x[ok]]=1; M=M[t.sb==k]; K=M@M.T; np.fill_diagonal(K,0); f=M.sum(1); X=np.outer(f,f); np.fill_diagonal(X,0); X*=K.sum()/max(X.sum(),1); pr=(K*(K-1)/2).sum()/2; ex=(X**2/2).sum()/2; o.append(pr/max(ex,.01)); A[0]+=pr;A[1]+=ex
        return np.array(o+[A[0]/max(A[1],.01)])
    H=np.unique(W.astype(str),return_inverse=True)[1]; o=st(H); Za=[];Zb=[]
    for _ in range(R):
        cut=(ln+r.integers(0,2,len(ln)))//2; h1=[w[:c] for w,c in zip(W,cut)]; h2=[w[c:] for w,c in zip(W,cut)]; q=np.empty(len(W),int)
        for x in g: q[x]=r.permutation(x)
        d={}; Za.append(st(np.array([d.setdefault(a+h2[j],len(d)) for a,j in zip(h1,q)])))
        q=np.empty(len(W),int)
        for x in gb: q[x]=r.permutation(x)
        Zb.append(st(H[q]))
    P=lambda Z:(1+(np.array(Z)>=o-1e-9).sum(0))/(R+1); return o,np.mean(Za,0),P(Za),np.mean(Zb,0),P(Zb)
def job(a):
    """one text, one alphabet, one mask -> results. e, p: 10 x (blocks+all)"""
    name,al,kind,k,R=a; t=cached(name,al); r=np.random.default_rng([k,len(name),len(kind),al=="U"]); m=t.mask(kind,r); NB=len(t.bn); e=np.full((10,NB+1),np.nan); p=np.ones((10,NB+1)); x=order(t,m,R,r); e[:5]=x["e"][:5];p[:5]=x["p"][:5]
    d6,d7,d8,w,tn=pages(t,m,2000,r)
    for q,d in((5,d6),(6,d7),(7,d8)): e[q]=[v[0] for v in d]; p[q]=[v[1] for v in d]
    o,se,n=endings(t,m,r); e[8]=o; y=rare(t,m,min(R,399),r); e[9]=100*(y[0]/y[1]-1); p[9]=y[2]
    return a,dict(e=e,p=p,z=x["z"],lo=x["lo"],hi=x["hi"],n=x["n"],words=int(m.sum()),bn=t.bn,own=w,se=se,rare=y,near=(x["e"][4:7],x["p"][4:7]),turn=tn,sheets=[v[2] for v in d7],pairs9=n)
# ---------- texts
CACHE={}
def cached(name,al):
    if (name,al) not in CACHE: CACHE.clear(); CACHE[name,al]=Text(tokens(name),al)
    return CACHE[name,al]
def plain(s): s=unicodedata.normalize("NFD",s.lower().replace("ſ","s")); return re.findall(r"[^\W\d_]+","".join(c for c in s if not unicodedata.combining(c)))
def pour(W,seed):
    """fill the Voynich shape, sheet by sheet in the order front, back, front, back; same cuts, same unsure places"""
    T=load(); first={}; [first.setdefault(t["s"],i) for i,t in enumerate(T)]; T.sort(key=lambda t:(first[t["s"]],t["leaf"])); i=random.Random(seed).randrange(max(1,len(W)-len(T)+1)) if len(W)>=len(T) else None
    return None if i is None else [dict(t,w="?" if t["w"]=="?" else W[i+j]) for j,t in enumerate(T)]
def contest(files,k):
    """a contest fake: own words, own lines, on the pages it was written for; cuts as in the real page, line by line"""
    P={}
    for f in files:
        for x in re.split(r"(?m)^@page ",re.split(r"(?m)^@text .*$",open(f,encoding="utf8").read())[1+k])[1:]:
            n,_,b=x.partition("\n"); P[n.strip()]=[[z if re.fullmatch("[a-z]+",z:=re.sub("[{}']","",w).lower()) else "?" for w in l[2:].replace("."," ").split()] for l in b.splitlines() if l[:2] in("P ","L ")]
    T=[dict(t) for t in load() if t["p"] in P]; D=defaultdict(lambda:defaultdict(list)); [D[t["p"]][t["l"]].append(t) for t in T]
    for p,L in D.items():
        A=[len(v) for v in L.values()]; B=[len(l) for l in P[p]]; to={}
        for tag,i,j,u,v in difflib.SequenceMatcher(None,A,B,False).get_opcodes(): to.update({i+x:u+x for x in range(min(j-i,v-u))})
        for i,v in enumerate(L.values()):
            w=P[p][to[i]] if i in to else []
            for x,t in enumerate(v): t["w"]="?" if x>=len(w) and x<len(v)-1 else (w[-1] if w and x==len(v)-1 else w[x] if x<len(w) else "?")
    return T
def manuscript(name):
    """true lines. No sheet plan known: four pages running = one 'sheet', six 'sheets' = one block. First line of every text block counts as a top line; no drawings"""
    import real; T=[]; n=0; pg=0; full=0
    for q,(nm,bl) in enumerate((n_,b) for n_,b in real.raw(name)):
        l=0; L0=[]
        for B in bl:
            if len(B)<8: continue
            for h,x in enumerate(sorted(B,key=lambda a:a[2])):
                w=plain(x[3])
                if len(w)>1: L0.append((h==0,w))
        if sum(len(w) for _,w in L0)<60: continue
        for l,(top,w) in enumerate(L0):
            for i,x in enumerate(w): T.append(dict(b="part %d"%(pg//24+1),s=pg//4,leaf=pg//2%2,side="rv"[pg%2],p=pg,l=l,i=i,w=x,why=("T" if top else "")+("F" if i==0 else "")+("L" if i==len(w)-1 else "")))
        pg+=1; full+=sum(len(w) for _,w in L0)
        if full>32000: break
    return T
BK="data/raw/medieval_books/"; BOOKS=["latin_herbarium_egerton747","latin_platearius_practica","castilian_sevillana_medicina","latin_michael_scot_liber_introductorius","italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento","castilian_lilio_medicina_gordonio","castilian_lapidario_alfonso_x","castilian_libros_saber_astronomia"]
MSS=["salamanca","paris412","vienna4135","kloster48","vienna2875","herne3093","frederick"]; R3="battle/round2/texts/"; R1="battle/texts/"
FK={"fake skribe":R3+"skribe_as_published","fake Markelov":R1+"markelov","fake letter chain":R1+"letter_chain","fake drift wheel":R1+"drift_wheel"}
def tokens(name):
    if name in("ZL","IT"): return load(name)
    if name=="ZL strict spaces": return load("ZL",True)
    h,k=name.rsplit(" ",1) if name[-1].isdigit() and " " in name else (name,"0")
    if h in FK: return contest([f"{FK[h]}.{m}.txt" for m in("A1","A2","B1","B2")],int(k))
    if h=="fake self-copier": return pour([w for l in open(f"data/raw/rt2026/data__controls__selfcitation__selfcite_seed{k}.txt",encoding="utf8") for w in re.findall("[a-z]+",l)],int(k))
    if h=="Latin in Naibbe cipher": return pour(re.findall("[a-z]+",open("data/raw/rt2026/data__controls__naibbe__greshko_nathist_output_ciphertext.txt",encoding="utf8").read().lower()),0)
    if name.startswith("ms "): return manuscript(name[3:])
    if name=="book german": import sys as S; S.path.append("src"); import controls; return pour(plain(" ".join(controls.german())),0)
    return pour(plain(open(BK+name[5:]+".txt",encoding="utf8",errors="ignore").read()),0)
FAKES=[f"{f} {k}" for f in FK for k in(0,1,2)]+[f"fake self-copier {k}" for k in(1,2,3)]+["Latin in Naibbe cipher"]
REAL=["ms "+m for m in MSS]+["book "+b for b in BOOKS]+["book german"]
if __name__=="__main__":
    quick="quick" in sys.argv; t0=time.time(); J=[]
    good=[]
    for n in REAL+FAKES:
        try: T=tokens(n); c=sum(not t["why"] for t in T) if T else 0
        except Exception as e: print("left out",n,repr(e)[:150]); continue
        if c<6000 and not n.startswith("fake"): print("left out, too short:",n,c); continue
        good.append(n); print("in:",n,len(T),"words",c,"core",len({t["s"] for t in T}),"sheets",flush=True)
    if quick: good=[g for g in good if g in("ms salamanca","fake skribe 0","fake self-copier 1","book latin_platearius_practica")]
    R0,R1_,nz,ni,ny=(199,99,3,2,2) if quick else (999,299,40,20,8)
    for n in("ZL","IT","ZL strict spaces"):
        for al in "LU": J+=[(n,al,k,0,R0) for k in("full","core")]+[(n,al,"thin",k,R1_) for k in range({"ZL":nz,"IT":ni}.get(n,0))]
    for n in good:
        for al in("LU" if n.startswith(("fake","Latin")) else "L"): J+=[(n,al,k,0,R1_) for k in("full","core")]+[(n,al,"thin",k,R1_) for k in range(ny)]
    print(len(J),"jobs",flush=True); out={}
    with ProcessPoolExecutor(6) as ex:
        for a,x in ex.map(job,J,chunksize=4): out[a[:4]]=x
    pickle.dump(out,open("cleancore/quick.pkl" if quick else "cleancore/run.pkl","wb")); print("done %.0f s"%(time.time()-t0))
