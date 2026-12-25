"""Settings chosen on practice texts only; no Voynich score is computed here."""
from habit import *
import jf; from multiprocessing import Pool
def one(a): n,L,kw=a; r=jf.run(L,perms=30,**kw); return n,kw,r["K"],r["z"],r["var"]
if __name__=="__main__":
    T={}
    for n in("egerton","dutch"):
        w=src(n); T[n+" plain"]=like(w,V); T[n+" 1form"]=strict(w,V,1); T[n+" 3twins"]=twins(w,V,1,(1,1,1))[0]; T[n+" 7forms"]=habit(w,7,3,5001)
        T[n+" plain, near-swapped"]=permute(T[n+" plain"],5,250,K2)[0]; T[n+" 1form, near-swapped"]=permute(T[n+" 1form"],5,250,K2)[0]
    T["dutch 7f shuffled"]=habit(random.Random(1).sample(w,len(w)),7,3,5001); T["seam ZL"]=sbook(V,901)
    J=[(n,L,dict(span=B,scale=s,mn=8,Kmax=400)) for n,L in T.items() for B in(2000,6000,10**9) for s in("ca","pe")]
    with Pool(9) as p:
        for n,kw,K,z,v in p.imap(one,J): print(f"{n:30s} span {kw['span']:10d} {kw['scale']} K{K:4d} free {v:.3f} | repeat z {z[0]:6.1f} | groups z 2/4/8: {z[1]:6.1f} {z[2]:6.1f} {z[3]:6.1f}",flush=True)
