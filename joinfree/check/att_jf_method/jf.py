"""Join-free word map. Rules: PROTOCOL.md. Every neighbouring pair (a,b) inside a line belongs to a stratum:
last e signs of a, first e signs of b, place in line (first pair, middle, last pair), stretch of the book. Inside a stratum the
partners are taken as exchangeable: expected count n_a*n_b/n. What is left over cannot be the join, the page or the place in line."""
import numpy as np,collections,random
def halves(L,B=500,span=4000):
    """alternate blocks of B words; pairs are compared only inside a span of `span` words"""
    H=[[],[]]; n=0
    for l in L: H[(n//B)%2].append((n//span,l)); n+=len(l)
    return H
def near(a,b):
    """one change apart or the same"""
    if a==b: return True
    if abs(len(a)-len(b))>1: return False
    if len(a)==len(b): return sum(x!=y for x,y in zip(a,b))==1
    if len(a)>len(b): a,b=b,a
    return any(b[:i]+b[i+1:]==a for i in range(len(b)))
def key(a,b,m):
    """what must be the same for two pairs to be compared"""
    e=3 if m=="three" else 2; k=(a[-e:],b[:e])
    if m in("ending","both"): k+=(b[-2:],)
    if m in("beginning","both"): k+=(a[:2],)
    return k
def pairs(H,m,nonear=False):
    P=[]
    for bl,l in H:
        for j in range(len(l)-1):
            a,b=l[j],l[j+1]
            if nonear and near(a,b): continue
            P.append((a,b,(key(a,b,m),0 if j==0 else 2 if j==len(l)-2 else 1,bl)))
    return P
class Half:
    def __init__(s,P,ix,K):
        g=collections.defaultdict(list)
        for i,(a,b,k) in enumerate(P): g[k].append(i)
        s.K=K; s.a=np.array([ix.get(a,K) for a,_,_ in P]); s.b=np.array([ix.get(b,K) for _,b,_ in P]); s.g=[np.array(v) for v in g.values() if len(v)>1]
        s.sid=np.full(len(P),-1); 
        for i,v in enumerate(s.g): s.sid[v]=i
        s.E=np.zeros((K+1,K+1)); s.V=np.zeros((K+1,K+1))
        for v in s.g:
            n=len(v); ua,ca=np.unique(s.a[v],return_counts=True); ub,cb=np.unique(s.b[v],return_counts=True); o=np.outer(ca,cb)
            s.E[np.ix_(ua,ub)]+=o/n; s.V[np.ix_(ua,ub)]+=np.outer(ca*(n-ca),cb*(n-cb))/(n*n*(n-1))
        s.ok=s.sid>=0; s.free=0
        o=np.lexsort((s.sid,)); s.ord=o[s.sid[o]>=0]
    def D(s,rng=None):
        b=s.b
        if rng is not None:
            b=b.copy(); r=rng.random(len(b)); src=s.ord; dst=src[np.lexsort((r[src],s.sid[src]))]; b[dst]=s.b[src]
        O=np.zeros((s.K+1,s.K+1)); np.add.at(O,(s.a[s.ok],b[s.ok]),1); return (O-s.E)[:s.K,:s.K]
def scores(D1,D2,S,F,k,nf):
    """S = scale; repeat score; group score: pair hidden, guessed from similar words"""
    M1=D1*S; M2=D2*S; rep=(M1*M2).sum(); g=[]
    P=np.zeros((len(k),)+M1.shape)
    for f in range(nf):
        m=F==f; U,s,Vt=np.linalg.svd(np.where(m,0,M1)*nf/(nf-1),full_matrices=False)
        for i,q in enumerate(k): P[i]+=np.where(m,(U[:,:q]*s[:q])@Vt[:q],0)
    return [rep/np.sqrt((M1**2).sum())]+[(p*M2).sum()/np.sqrt((p**2).sum()) for p in P]
def run(L,m="join",B=500,span=2000,mn=8,ks=(2,4,8),perms=100,nf=5,seed=1,scale="pe",nonear=False,Kmax=400):
    H=halves(L,B,span); P=[pairs(h,m,nonear) for h in H]; c=[collections.Counter(w for _,l in h for w in l) for h in H]; t=c[0]+c[1]
    V=[w for w,n in t.most_common(Kmax) if min(c[0][w],c[1][w])>=mn//2 and n>=mn]; ix={w:i for i,w in enumerate(V)}; K=len(V)
    h=[Half(p,ix,K) for p in P]; rng=np.random.default_rng(seed); F=rng.integers(0,nf,(K,K)); n=np.array([t[w] for w in V],float)
    if scale=="ca": S=1/np.sqrt(np.outer(n,n))*np.sqrt(n.sum())
    else: S=1/np.sqrt((h[0].E+h[1].E)[:K,:K]/2+(.25 if scale=="pe" else 1))
    f=lambda D0,D1:(np.array(scores(D0,D1,S,F,ks,nf))+np.array(scores(D1,D0,S,F,ks,nf)))/2
    r=f(h[0].D(),h[1].D()); Z=np.array([f(h[0].D(rng),h[1].D(rng)) for _ in range(perms)]); sd=Z.std(0)
    return dict(K=K,z=(r-Z.mean(0))/sd,raw=r,null=Z,V=V,h=h,S=S,var=sum(x.V[:K,:K].sum() for x in h)/sum(len(p) for p in P))
