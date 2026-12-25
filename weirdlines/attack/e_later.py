import sys; sys.path.insert(0,"weirdlines"); import core; from core import *; from scipy.stats import binom
core.FILES["RF"]="replication/RF1b-er.txt"
def strings(L,s,B=1000):
    W=s.V; C=Counter(); u=[{w[k:k+3] for k in range(len(w)-2)} if "?" not in w else set() for w in W]
    for i,c in enumerate(s.cnt):
        for t in u[i]: C[t]+=c
    k=[t for t,c in C.items() if c>=5]; x={t:i for i,t in enumerate(k)}; X=np.zeros((len(W)+1,len(k)),np.int16)
    for i,q in enumerate(u):
        for t in q:
            if t in x: X[i,x[t]]=1
    p=np.array([C[t]/s.N for t in k]); X=sp.csr_matrix(X); n=np.array([len(z["words"]) for z in L])
    def f(P):
        K=0
        J=sp.csr_matrix((np.ones(s.N,np.int16),(s.li,s.ids[P[:-1]])),shape=(s.n,len(W)+1)); K=(J@X).tocoo(); m=K.data>=3; v=-np.log10(np.maximum(binom.sf(K.data[m]-1,n[K.row[m]],p[K.col[m]]),1e-300)); o=np.zeros(s.n); np.maximum.at(o,K.row[m],v); return o,K,m,v
    o,K,m,v=f(np.arange(s.N+1)); rng=np.random.default_rng(8); M=np.array([f(s.perm(rng))[0].max() for _ in range(B)])
    for i in np.argsort(-o)[:6]:
        j=np.where(K.row[m]==i)[0]; j=j[v[j].argmax()]; print("   strings:",L[i]["id"],k[K.col[m][j]],int(K.data[m][j]),"score %.1f share of lucky books with any such line %.3f"%(o[i],np.mean(M>=o[i])))
for f in("ZL","IT","RF"):
    L=load(f); s=Txt(L); ids=[x["id"] for x in L]; print(f,len(L),flush=True); strings(L,s)
    if f=="RF":
        s.lucky(1000,0,seed=31); s.Bg=1; s.R[:,:,6]=0; E=s.E(s.score(g=False))
        for t,k in {"f111v.33":4,"f113v.22":2,"f114r.14":5,"f75r.38":2,"f102r2.3":4}.items(): print("  RF",t,E[ids.index(t),k].round(3)," ".join(L[ids.index(t)]["words"]))
        print("  RF lines E<=1",(E[:,:6]<=1).sum(0)," top",[(ids[i],KINDS[E[i,:6].argmin()],E[i,:6].min().round(3)) for i in np.argsort(E[:,:6].min(1))[:10]])
