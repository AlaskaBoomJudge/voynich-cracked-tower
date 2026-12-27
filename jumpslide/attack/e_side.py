"""Plants A: are the two pages of one side of the flat sheet alike? Outer and inner side apart, facing pages, one sheet out, other features. All follow-up."""
import sys; sys.path[:0]=["jumpslide/attack","jumpslide"]
from b_known import *
rng=np.random.default_rng(4); PA=[g for g in G if "plants A" in g][0]
def pairs(P,use="both"):
    W=R.Text({n:[(l[0],l[3]) for l in L] for n,L in P.items()},use=use).pieces(5); o={}
    for s,ns in G[PA].items():
        u={R.UNIT[n]["pos"]:n for n in ns if n in W and R.UNIT[n]["ok"]}; A=R.Acc(); f=sorted(R.num(n) for n in u.values())
        for a,c,k in(("af","bb","outer"),("ab","bf","inner"),("af","ab","leaf"),("bf","bb","leaf"),("af","bf","diag"),("ab","bb","diag")):
            if a in u and c in u:
                kk=[k]+(["side"] if k in("outer","inner") else [])+([("facing" if f[-1]-f[0]==1 else "inner, not facing")] if k=="inner" else [])
                for i in range(2):
                    for j in range(2):
                        if i!=j:
                            for x in kk: A.add(x,float(W[u[a]][0][i]@W[u[c]][0][j]),W[u[a]][1][i]*W[u[c]][1][j])
        o[s]=A
    return o
def con(o,a,c,out=None):
    d=[((A.r(a)-A.r(c))*1e3,1/(1/A[a][1]+1/A[c][1])**.5,s) for s,A in o.items() if a in A and c in A and s!=out]; x=test(np.array([z[0] for z in d]),np.array([z[1] for z in d]),rng,20000); return x,d
for src in("ZL","IT"):
    P=load(src)
    for use in("both","pairs","choices"):
        o=pairs(P,use); print(src,use,end=": ")
        for a in("side","outer","inner","facing","inner, not facing"):
            for c in("leaf","diag"): x,_=con(o,a,c); print(f"{a}-{c} {x[0]:+.2f} p {x[1]:.3f} n{x[2]}",end=" | ")
        print()
        if use=="both":
            _,d=con(o,"side","leaf"); print("  side-leaf by sheet",{s:round(float(v),1) for v,_,s in d},"| one sheet out, worst p",max((con(o,"side","leaf",s)[0][1],s) for *_,s in d))
