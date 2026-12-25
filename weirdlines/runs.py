from core import *
def R(s,p):
    w=s.ids[p[s.pad]]; a=(w[:,1:]==w[:,:-1])&(w[:,1:]<len(s.V)); a[:, :]&=np.array([("?" not in v) for v in s.V]+[False])[w[:,1:]]
    t=a[:,1:]&a[:,:-1]; q=t[:,1:]&t[:,:-1]; return a.sum(),t.any(1).sum(),q.any(1).sum()
for f in("ZL","IT"):
    s=Txt(load(f)); rng=np.random.default_rng(9); N=np.array([R(s,s.perm(rng)) for _ in range(200)]); print("LATER",f,"doubles, lines with 3+ in a row, lines with 4+ :",R(s,np.arange(s.N+1)),"lucky mean",N.mean(0),"range 95%",np.percentile(N,[2.5,97.5],axis=0).tolist())
