"""Full odds before every sign, from the copy that never saw the sheet (processor only, no graphics card). -> dig/tables.npz
Also contagion check: plant a same-length real word (same style) in 1 word of 12, see how the words after it change."""
import os; os.environ["CUDA_VISIBLE_DEVICES"]=""
import sys; sys.path.insert(0,"tinyai"); sys.argv=["x","1"]
from surprise import *
torch.set_num_threads(6)
R=json.load(open("tinyai/surprise.json")); out={}; bad=0; con=[]
rng=np.random.default_rng(0); allw=[(n,tuple(s[a:e-1])) for n,s,W in P for _,_,_,a,e in W]; by={}
for n,w in allw: by.setdefault((meta[n].get("L"),len(w)),[]).append((n,w))
for n,s,W in P:
    x=seq(n,s,False); p=table(n,x); out[n]=p[1:].astype(np.float32); b=bits(p,x)
    bad=max(bad,max(abs(b[a:e].sum()-sum(r[3])) for (i,j,w,a,e),r in zip(W,R[n])))
    pick=set(range(int(rng.integers(12)),len(W),12)); t=[]; pos=[]
    for q,(i,j,w,a,e) in enumerate(W):
        o=list(s[a:e-1])
        if q in pick:
            c=by[(meta[n].get("L"),len(o))]
            for _ in range(50):
                m,z=c[rng.integers(len(c))]
                if m!=n and list(z)!=o: o=list(z); break
        t+=o+[s[e-1]]
    b2=bits(table(n,seq(n,t,False)),seq(n,t,False))
    con.append([[i,j,int(q in pick),float(b[a:e].mean()),float(b2[a:e].mean())] for q,(i,j,w,a,e) in enumerate(W)])
np.savez_compressed("tinyai/dig/tables.npz",V=np.array(V),**out); json.dump(dict(zip([n for n,_,_ in P],con)),open("tinyai/dig/contagion.json","w")); print("largest gap to surprise.json (bits per word)",bad)
