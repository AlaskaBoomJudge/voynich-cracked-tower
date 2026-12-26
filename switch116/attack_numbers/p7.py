from base import *; import itertools
P=read(); d=P["f116r"]; X=tab(d["L"],kt); Y=tab(d["L"],ed); s=[i for i,x in enumerate(d["st"]) if x]+[50]; bl=[np.arange(a,b) for a,b in zip(s,s[1:])]
pm=list(itertools.permutations(range(8))); n=len(pm)
for nm,Z in(("k/t",X),("edy/ey",Y)):
    v=np.array([Gc(Z[np.concatenate([bl[i] for i in p])]).max() for p in pm]); g=Gc(Z).max(); ends=np.array([set(p[:2])=={6,7} or set(p[-2:])=={6,7} for p in pm]); print(nm,"paragraph orders p %.4f"%(v>=g-1e-9).mean(),"; orders with 7 and 8 together at one end %.4f, of these at least as large %.3f; others at least as large %d"%(ends.mean(),(v[ends]>=g-1e-9).mean(),(v[~ends]>=g-1e-9).sum()))
