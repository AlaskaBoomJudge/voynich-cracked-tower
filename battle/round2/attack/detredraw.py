"""Sheets and texts redrawn for the skribe and the drift wheel, every variant, three detectives."""
import os,sys,pickle; from cfg import *; import detective as D_
g=np.random.default_rng(5)
for v in sys.argv[1:]:
    f=HERE/f"w/{v}/det.pkl"
    if not f.exists(): continue
    D=pickle.load(open(f,"rb")); rs=[r for r in ("A1","A2","B1","B2") if ("skribe",r) in D]
    for z,n in ((0,"battle's detective"),(2,"my detective")):
        c=[]
        for _ in range(3000):
            d=[]
            for r in rs:
                X={i:np.array([[x[1] for x in t[z]] for t in D[i,r]]) for i in ("skribe","drift")}; w=np.array([x[2] for x in D["drift",r][0][z]],float); s=g.integers(len(w),size=len(w)); q=[np.average(X[i][g.integers(len(X[i]),size=len(X[i]))].mean(0)[s],weights=w[s]) for i in ("skribe","drift")]; d.append(q[0]-q[1])
            c.append(np.mean(d))
        print(f"{v:6s} {n:20s} skribe minus drift {100*np.mean(c):+.1f} points; drift harder to spot in {100*np.mean(np.array(c)>0):.0f}% of redraws",flush=True)
