"""own rewrite of the join-free map"""
import os
for v in("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"): os.environ[v]="1"
import numpy as np,collections,random,math,pickle,re,sys
import scipy.linalg as sl
H=os.path.dirname(os.path.abspath(__file__)); D=pickle.load(open(H+"/d.pkl","rb")); VOY=D["V"]; V=VOY["ZL23"]
fl=lambda L:[w for x in L for w in x]
def lay(w,L=V):
    o=[];i=0
    for x in L:
        if i>=len(w): break
        o.append(w[i:i+len(x)]); i+=len(x)
    return o
def score(L,seed=1,perms=40,k=8,B=500,span=2000,ea=2,eb=2,place="3",mn=8,K=400,nf=5):
    c=[collections.Counter(),collections.Counter()]; rows=[[],[]]; n=0
    for l in L:
        h=(n//B)%2; s=n//span; c[h].update(l)
        for j in range(len(l)-1):
            p=(j==0)+2*(j==len(l)-2 and j>0) if place=="3" else (min(j,3),min(len(l)-2-j,3)) if place=="exact" else 0
            rows[h].append((l[j],l[j+1],(l[j][-ea:] if ea else "",l[j+1][:eb] if eb else "",p,s)))
        n+=len(l)
    t=c[0]+c[1]; W=[w for w,m in t.most_common(K) if m>=mn and min(c[0][w],c[1][w])>=mn//2]; ix={w:i for i,w in enumerate(W)}; K=len(W); r=np.random.default_rng(seed)
    P=[]
    for h in(0,1):
        a=np.array([ix.get(x,-1) for x,_,_ in rows[h]]); b=np.array([ix.get(y,-1) for _,y,_ in rows[h]]); u={}; g=np.array([u.setdefault(z,len(u)) for _,_,z in rows[h]])
        ng=np.bincount(g).astype(float); A=np.zeros((K+1,len(ng)));Bm=np.zeros((K+1,len(ng))); np.add.at(A,(a,g),1); np.add.at(Bm,(b,g),1); E=((A/ng)@Bm.T)[:K,:K]; P.append((a,b,g,E))
    Sc=1/np.sqrt((P[0][3]+P[1][3])/2+.25); F=r.integers(0,nf,(K,K))
    def res(h,sh):
        a,b,g,E=P[h]
        if sh: o=np.argsort(g,kind="stable"); q=np.lexsort((r.random(len(g)),g)); b2=b.copy(); b2[o]=b[q]; b=b2
        O=np.zeros((K+1,K+1)); np.add.at(O,(a,b),1); return (O[:K,:K]-E)*Sc
    def one(X,Y):
        rep=(X*Y).sum()/np.sqrt((X**2).sum()); p=np.zeros((K,K)); q=np.zeros((K,K))
        for f in range(nf):
            m=F==f; Z=np.where(m,0,X); G=Z@Z.T; w,U=sl.eigh(G,subset_by_index=[K-k,K-1],check_finite=False); p+=np.where(m,U@(U.T@Z),0)
            C=Z.T@Z; np.fill_diagonal(G,0); np.fill_diagonal(C,0); q+=np.where(m,G@Z+Z@C,0)
        return np.array([rep,(p*Y).sum()/np.sqrt((p**2).sum()),(q*Y).sum()/np.sqrt((q**2).sum())])
    def st(sh): X,Y=res(0,sh),res(1,sh); return (one(X,Y)+one(Y,X))/2
    t=st(False); Z=np.array([st(True) for _ in range(perms)]); return (t-Z.mean(0))/Z.std(0),K
# ---- own dressing: every unit owns forms from the Voynich's word list (then invented ones); writer picks the form that suits the join
q=collections.Counter(); ca=collections.Counter(); cb=collections.Counter()
for x in V:
    for a,b in zip(x,x[1:]): q[a[-2:],b[:2]]+=1; ca[a[-2:]]+=1; cb[b[:2]]+=1
N0=sum(ca.values()); J=lambda a,b:(q[a[-2:],b[:2]]+.5)/(ca[a[-2:]]*cb[b[:2]]/N0+.5)
def forms(n,r):
    c=collections.Counter(fl(V)); b=sorted(c,key=lambda w:-c[w]*math.exp(r.gauss(0,.3)))[:n]; h=set(b); lg=[w for w in b if len(w)>2]
    while len(b)<n:
        w=r.choice(lg); i=r.randrange(1,len(w)); z=w[:i]+r.choice("eiolkdCar")+w[i:]
        if z not in h: h.add(z); b.append(z)
    return b
def table(s,k,r,div=3):
    c=collections.Counter(s); ty=[w for w,_ in c.most_common()]; B=iter(forms(sum(min(k,1+c[w]//div) for w in ty),r)); return {w:[next(B) for _ in range(min(k,1+c[w]//div))] for w in ty}
def dress(s,k,seed,fill=0.,st=3):
    r=random.Random(seed); m=table(s,k,r); u=[];i=0
    while len(u)<21700 and i<len(s):
        if r.random()<fill: u.append(None)
        else: u.append(s[i]); i+=1
    pool=[r.choice(m[w]) for w in s]; O=[]
    for x in lay(u):
        o=[]
        for w in x: g=m[w] if w is not None else r.choices(pool,k=30); o.append(g[0] if len(g)==1 else r.choices(g,[J(o[-1],z)**st for z in g])[0] if o else r.choice(g))
        O.append(o)
    return O
def spaces(L,p,seed):
    """each gap lost with chance p; each word of 4+ signs cut in two with chance p"""
    r=random.Random(seed); X=[]
    for x in L:
        o=[]; glue=False
        for w in x:
            ps=[w]
            if len(w)>3 and r.random()<p: i=r.randrange(2,len(w)-1); ps=[w[:i],w[i:]]
            if glue: o[-1]+=ps[0]; ps=ps[1:]
            o+=ps; glue=r.random()<p
        X.append(o)
    return X
fmt=lambda z:f"rep {z[0]:5.1f} grp {z[1]:5.1f} alt {z[2]:5.1f}"
