import os
for v in("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"): os.environ[v]="1"
import numpy as np,collections,random,pickle,math,sys,time
import scipy.linalg as sl
import jf
W=os.path.dirname(os.path.abspath(__file__))
T,G,M=pickle.load(open(W+"/t.pkl","rb")); V=T["Voynich_ZL_23"]; IT=T["Voynich_IT_23"]
fl=lambda L:[w for x in L for w in x]
def like(w,L):
    o=[];i=0
    for x in L:
        if i>=len(w): break
        o.append(w[i:i+len(x)]); i+=len(x)
    return o
# ---- map, generalised. e=(signs of a, signs of b) held; dist = how far apart; ka,kb = optional dicts word->key
def gpairs(H,e=(2,2),dist=(1,),place=1,ka=None,kb=None,nonear=False):
    P=[]
    for bl,l in H:
        n=len(l)
        for d in dist:
            for j in range(n-d):
                a,b=l[j],l[j+d]
                if nonear and jf.near(a,b): continue
                x=ka[a] if ka else a[-e[0]:] if e[0] else ""; y=kb[b] if kb else b[:e[1]] if e[1] else ""
                pl=0 if not place else (0 if j==0 else 2 if j+d==n-1 else 1) if place==1 else (min(j,3),min(n-1-j-d,3))
                P.append((a,b,(x,y,pl,bl,d)))
    return P
def low(A,k):
    """best rank-k parts, by eigen decomposition of the square (same result as full SVD)"""
    n=A.shape[0]; w,U=sl.eigh(A@A.T,subset_by_index=[n-k,n-1],driver="evr",check_finite=False); return U[:,::-1]
def scores(D1,D2,S,F,ks,nf):
    M1=D1*S; M2=D2*S; rep=(M1*M2).sum(); P=np.zeros((len(ks),)+M1.shape); mk=max(ks)
    for f in range(nf):
        m=F==f; X=np.where(m,0,M1)*nf/(nf-1); U=low(X,mk); C=U.T@X
        for i,q in enumerate(ks): P[i]+=np.where(m,U[:,:q]@C[:q],0)
    return [rep/np.sqrt((M1**2).sum())]+[(p*M2).sum()/np.sqrt((p**2).sum()) for p in P]
def run(L,B=500,span=2000,mn=8,ks=(2,4,8),perms=40,nf=5,seed=1,scale="pe",Kmax=400,full=False,**kw):
    H=jf.halves(L,B,span); P=[gpairs(h,**kw) for h in H]; c=[collections.Counter(w for _,l in h for w in l) for h in H]; t=c[0]+c[1]
    VV=[w for w,n in t.most_common(Kmax) if min(c[0][w],c[1][w])>=mn//2 and n>=mn]; ix={w:i for i,w in enumerate(VV)}; K=len(VV)
    h=[jf.Half(p,ix,K) for p in P]; rng=np.random.default_rng(seed); F=rng.integers(0,nf,(K,K)); n=np.array([t[w] for w in VV],float)
    S=1/np.sqrt(np.outer(n,n))*np.sqrt(n.sum()) if scale=="ca" else 1/np.sqrt((h[0].E+h[1].E)[:K,:K]/2+(.25 if scale=="pe" else 1))
    ks=[min(k,K-1) for k in ks]
    f=lambda D0,D1:(np.array(scores(D0,D1,S,F,ks,nf))+np.array(scores(D1,D0,S,F,ks,nf)))/2
    r=f(h[0].D(),h[1].D()); Z=np.array([f(h[0].D(rng),h[1].D(rng)) for _ in range(perms)]); z=(r-Z.mean(0))/Z.std(0)
    return dict(K=K,z=z,var=sum(x.V[:K,:K].sum() for x in h)/sum(len(p) for p in P))
# ---- the Voynich's habits
q=collections.Counter(); ca=collections.Counter(); cb=collections.Counter()
for x in V:
    for u,v in zip(x,x[1:]): q[u[-2:],v[:2]]+=1; ca[u[-2:]]+=1; cb[v[:2]]+=1
N0=sum(ca.values()); PM=lambda u,z:(q[u[-2:],z[:2]]+.5)/(ca[u[-2:]]*cb[z[:2]]/N0+.5)
TALL=set("ktpfKTPF")
def feat(w): return (next((c for c in w if c in TALL),"-"),next((c for c in w if c in "CS"),"-"),min(3,w.count("e")),min(3,w.count("i")),"d" in w,w[-1])
IN="eioadlykCSr"
def base_forms(V,n,seed):
    r=random.Random(seed); ty=[w for w,_ in collections.Counter(fl(V)).most_common()]; b=[]
    for i in range(0,len(ty),8): x=ty[i:i+8]; r.shuffle(x); b+=x
    b=b[:n]; have=set(b); lg=[w for w in ty if len(w)>2]
    while len(b)<n:
        w=r.choice(lg); i=r.randrange(1,len(w)); z=w[:i]+r.choice(IN)+w[i:]
        if z not in have: have.add(z); b.append(z)
    return b
def own(s,k,seed,div=3):
    """up to k unrelated forms per word, owned by it alone"""
    c=collections.Counter(s); ty=[w for w,_ in c.most_common()]; nf=[min(k,1+c[w]//div) for w in ty]; B=base_forms(V,sum(nf),seed); m={}; i=0
    for w,z in zip(ty,nf): m[w]=B[i:i+z]; i+=z
    return m
def stockmap(sr,k,seed):
    """forms with the Voynich's own counts; k per group; words share groups (as in stock())"""
    c=collections.Counter(fl(V)); ty=[w for w,_ in c.most_common()]; r=random.Random(seed); b=[]
    for i in range(0,len(ty),60): x=ty[i:i+60]; r.shuffle(x); b+=x
    Gp=[b[i:i+k] for i in range(0,len(b),k)]; Gp.sort(key=lambda g:-sum(c[w] for w in g)); cum=np.cumsum([sum(c[w] for w in g) for g in Gp]); N=cum[-1]
    s=collections.Counter(sr); n=len(sr); ks=list(s); r.shuffle(ks); ks.sort(key=lambda w:-s[w]); a0=0; iv={}
    for w in ks: iv[w]=(a0,s[w]); a0+=s[w]
    def pick(w,r): p,l=iv[w]; return Gp[min(len(Gp)-1,int(np.searchsorted(cum,(p+r.random()*l)*N/n,side="right")))]
    return pick,c
cv=collections.Counter(fl(V)); c1=collections.Counter(x[0] for x in V); cl=collections.Counter(x[-1] for x in V); NL=len(V)/sum(cv.values())
BLK=[]; 
_f=fl(V)
for i in range(0,len(_f),500): BLK.append(collections.Counter(_f[i:i+500]))
FE={}
def fe(z):
    if z not in FE: FE[z]=feat(z)
    return FE[z]
def write(sr,get,seed,st=2,mem=0.,page=0.,pos=0.,wt=None,frame=V):
    """dress words sr. get(w,r)->list of forms; choice weighs join^st * exp(mem*likeness to one recalled recent word) * page favourites^page * line-start/-end favourites^pos"""
    r=random.Random(seed); O=[]; hist=[]; n=0
    for x in like(sr,frame):
        o=[]
        if r.random()<.5: hist=[]
        for j,w in enumerate(x):
            g=get(w,r); 
            if len(g)>1:
                u=[1.]*len(g)
                if wt: u=[wt[z] for z in g]
                if o: u=[a*PM(o[-1],z)**st for a,z in zip(u,g)]
                if mem and hist:
                    d=0
                    while r.random()>1/3 and d<len(hist)-1: d+=1
                    m=fe(hist[-1-d]); u=[a*math.exp(mem*sum(p==y for p,y in zip(fe(z),m))) for a,z in zip(u,g)]
                if page: b=BLK[min(len(BLK)-1,n//500)]; u=[a*((b[z]+.3)/(cv[z]*500/21700+.3))**page for a,z in zip(u,g)]
                if pos and j==0: u=[a*((c1[z]+.5)/(cv[z]*NL+.5))**pos for a,z in zip(u,g)]
                if pos and j==len(x)-1: u=[a*((cl[z]+.5)/(cv[z]*NL+.5))**pos for a,z in zip(u,g)]
                z=r.choices(g,u)[0] if sum(u)>0 else r.choice(g)
            else: z=g[0]
            o.append(z); hist.append(z); hist=hist[-20:]; n+=1
        O.append(o)
    return O
def carry(L,R=10):
    """mean likeness of the six features 1-3 words apart (and 2-4 over a line end), points above words reshuffled in 250-word stretches keeping place"""
    w=fl(L); n=len(w); X=np.stack([np.unique([str(fe(z)[i]) for z in w],return_inverse=True)[1] for i in range(6)]); ps=np.array([0 if j==0 else 2 if j==len(x)-1 else 1 for x in L for j in range(len(x))]); ln=np.array([i for i,x in enumerate(L) for _ in x]); g=(np.arange(n)//250)*3+ps; o0=np.lexsort((g,)); r=np.random.default_rng(3)
    def f(X): return np.array([np.mean([(X[:,:-k]==X[:,k:])[:,ln[:-k]==ln[k:]].mean() for k in(1,2,3)]),np.mean([(X[:,:-k]==X[:,k:])[:,ln[k:]-ln[:-k]==1].mean() for k in(2,3,4)])])
    t=f(X); Z=[]
    for _ in range(R): p=np.arange(n); p[o0]=np.lexsort((r.random(n),g)); Z.append(f(X[:,p]))
    return 100*(t-np.mean(Z,0))
def looks(L):
    """page vocabulary and line favourites, for comparison with the Voynich"""
    w=fl(L); c=collections.Counter(w); B=[w[i:i+500] for i in range(0,len(w)-499,500)]; r=random.Random(1)
    d=lambda B:np.mean([len(set(b)) for b in B]); s=w[:]; r.shuffle(s); pg=1-d(B)/d([s[i:i+500] for i in range(0,len(s)-499,500)])
    def kl(sel): 
        a=collections.Counter(sel); n=len(sel); return sum(v/n*math.log2((v/n)/(c[z]/len(w))) for z,v in a.items() if c[z]>=20)
    return len(c),100*pg,kl([x[0] for x in L]),kl([x[-1] for x in L])
def lseam(L,seed,B=500):
    r=random.Random(seed); q=collections.defaultdict(collections.Counter)
    for x in L:
        for a,b in zip(x,x[1:]): q[a[-2:]][b[:2]]+=1
    O=[]; i=0
    while i<len(L):
        j=i;n=0
        while j<len(L) and n<B: n+=len(L[j]); j+=1
        X=L[i:j]; by=collections.defaultdict(list); f=[x[0] for x in X]
        for x in X:
            for w in x: by[w[:2]].append(w)
        for x in X:
            o=[r.choice(f)]
            for _ in x[1:]:
                c=[(k,v) for k,v in q[o[-1][-2:]].items() if k in by]; o.append(r.choice(by[r.choices([k for k,_ in c],[v for _,v in c])[0]] if c else [w for v in by.values() for w in v]))
            O.append(o)
        i=j
    return O
FR={"torrella":"latin_torrella_imagini","vienna4135":"Vienna_4135_Latin","german137":"F137_magic_German","german120":"F120_surgery_German","german167":"F167_herbal_recipes_German","paris412":"Paris_fr._412_French","salamanca":"Salamanca_2709_Castilian","vienna2875":"Vienna_2875_German"}
book=lambda n:fl(T[FR.get(n,n)])[:21700]
