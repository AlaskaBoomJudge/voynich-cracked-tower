"""Are the practice pairs at the right counts? Latin and Castilian letter pairs, thinned by me to each Voynich pair's counts, my measure, 12 pairs a book."""
from own import *
from lib import text
from itertools import combinations
from multiprocessing import Pool
W={"ch/sh":(10189,4265),"k/t":(9221,5163),"l/r":(9517,6569),"cth/ckh":(888,864),"p/f":(1303,355),"m/g":(939,122)}
def go(a):
    t,k=a; T=text(t); C=Counter(c for p in T for l in p[5] for w in l[0] for c in w); r=np.random.default_rng(3); w=W[k]; q=[(a,b) if C[a]>=C[b] else (b,a) for a,b in combinations(sorted(C),2) if max(C[a],C[b])>=.8*w[0] and min(C[a],C[b])>=.8*w[1]]; q=[q[i] for i in r.permutation(len(q))[:12]]; o=[]
    for a,b in q:
        R=uses(T,a,b); y=np.array([x[9] for x in R]); keep=np.sort(np.r_[r.permutation(np.flatnonzero(~y))[:w[0]],r.permutation(np.flatnonzero(y))[:w[1]]]); z=S0(U(T,a,b,[R[i] for i in keep])); o.append((z["S"],z["left"],z["R"]))
    return t,k,np.array(o)
if __name__=="__main__":
    with Pool(3) as p:
        for t,k,o in p.imap(go,[(t,k) for t in("latin","bacon","chirino") for k in W]): print(t,k,len(o),"pairs: S low/middle/high",np.percentile(o[:,0],[0,50,100]).round(0),"left",np.percentile(o[:,1],[0,50,100]).round(0),"R",np.percentile(o[:,2],[0,50,100]).round(2),flush=True)
