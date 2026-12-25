"""main.py practice|voynich|practice1|voynich1 [threads]. Rules: PROTOCOL.md"""
import sys; A=sys.argv[1:]; from jftexts import *
import jf; from multiprocessing import Pool
MODES=[("join",0),("three",0),("ending",0),("beginning",0),("both",0),("join",1),("both",1)]
def one(a):
    n,L=a; o=[]
    for m,x in MODES: r=jf.run(L,m,nonear=bool(x)); o.append((m+(" no twins" if x else ""),r["K"],r["var"],r["z"]))
    return n,sum(map(len,L)),o
if __name__=="__main__":
    N=10400 if A[0].endswith("1") else 21700
    T=build(N) if A[0].startswith("practice") else {("VOYNICH","scribe 1" if N<15000 else "scribes 2+3",e):VO[e,"1" if N<15000 else "23"] for e in("ZL","IT")}
    with Pool(int(A[1]) if len(A)>1 else 10) as p:
        for n,k,o in p.imap(one,T.items()):
            print(f"{n[0]:8s} {n[1]:30s} {n[2]:12s} {k:6d}w "+" | ".join(f"{m} K{K} {100*v:.1f}% rep {z[0]:.1f} grp {z[3]:.1f} ({z[1]:.1f} {z[2]:.1f})" for m,K,v,z in o),flush=True)
