"""Take one side away, then map again. Rule: PROTOCOL.md, last section"""
import sys; from jftexts import *
import jf; from multiprocessing import Pool
def app(L,f): return [y for x in L if (y:=[v for w in x if (v:=f(w))])]
D={"as it is":lambda w:w,"q dropped":lambda w:w[1:] if w[0]=="q" else w,"first sign dropped":lambda w:w[1:],"last sign dropped":lambda w:w[:-1]}
def deco(L,seed):
    """words starting with o lose their q, then get q back at random at the Voynich's own rate for the ending before"""
    c=collections.defaultdict(lambda:[0,0])
    for x in V:
        for a,b in zip(x,x[1:]):
            s=b[1:] if b[0]=="q" else b
            if s and s[0]=="o": c[a[-1]][0]+=b[0]=="q"; c[a[-1]][1]+=1
    r=random.Random(seed); O=[]
    for x in L:
        o=[]
        for w in x:
            w=w[1:] if w[0]=="q" and len(w)>1 else w
            if w[0]=="o" and o: n,m=c[o[-1][-1]]; w="q"+w if r.random()<(n+1)/(m+2) else w
            o.append(w)
        O.append(o)
    return O
def one(a): n,L=a; r=jf.run(L); return n,r["K"],r["z"]
if __name__=="__main__":
    T={}
    for i,n in enumerate(("german137","paris412","salamanca","vienna2875")):
        w=book(n,21700)
        for k,X in(("one form",strict(w,V,10+i)),("three twins",twins(w,V,20+i,(1,1,1))[0])): T["hidden + fake q",f"{n} {k}"]=deco(X,i)
    for e in("ZL","IT"):
        T["VOYNICH",e]=VO[e,"23"]
        for k in(1,2,3,4): T["look-alike",f"{e}{k}"]=lseam(VO[e,"23"],850+k-1)
    J=[((*n,d),app(L,f)) for n,L in T.items() for d,f in D.items()]; R={}
    with Pool(8) as p:
        for n,K,z in p.imap(one,J): R[n]=z
    for n in T: print(f"{n[0]:16s} {n[1]:24s}"+" | ".join(f"{d} rep {R[(*n,d)][0]:5.1f} grp {R[(*n,d)][3]:5.1f}" for d in D),flush=True)
