"""Exploratory (2026-12-24): is a Voynich word a bundle of variables, each with its own course through the text?
Each word is split into variables. For each variable: how alike are words k apart, beyond words of the same 250-word stretch in random order (z over 200 reshuffles that keep place in line: first, middle, last)."""
import os,sys,re,collections,math,random
import numpy as np
P=os.path.dirname(os.path.abspath(__file__))+"/../recut/"
rd=lambda f:[x for l in open(P+f+".txt",encoding="utf-8") if (x:=l.split())]
SL={"q start":lambda w:w[0]=="q","tall sign":lambda w:next((c for c in w if c in "ktpfKTPF"),"-"),"ch/sh":lambda w:next((c for c in w if c in "CS"),"-"),"e count":lambda w:min(3,w.count("e")),"i count":lambda w:min(3,w.count("i")),"d inside":lambda w:"d" in w,"ending":lambda w:w[-1],"length":lambda w:min(9,len(w))}
def run(L,F,lags=(1,2,3,5,10,20),R=200,seed=1):
    rng=np.random.default_rng(seed); W=[w for x in L for w in x]; pos=np.array([0 if j==0 else 2 if j==len(x)-1 else 1 for x in L for j in range(len(x))]); ln=np.array([i for i,x in enumerate(L) for _ in x]); n=len(W); g=(np.arange(n)//250)*3+pos
    up=np.full(n,-1); st={}; 
    k=0; prev=None
    for x in L:
        for j in range(len(x)):
            if prev and j<prev[1]: up[k+j]=prev[0]+j
        prev=(k,len(x)); k+=len(x)
    o0=np.lexsort((g,)); O={}
    for f,fn in F.items():
        v=np.unique([str(fn(w)) for w in W],return_inverse=True)[1]
        def sc(v):
            s=[]
            for k in lags: m=(ln[:-k]==ln[k:]) if k<=5 else np.ones(n-k,bool); s.append((v[:-k]==v[k:])[m].mean())
            i=np.where(up>=0)[0]; s.append((v[i]==v[up[i]]).mean()); return np.array(s)
        r=sc(v); Z=[]
        for _ in range(R):
            q=np.lexsort((rng.random(n),g)); u=v.copy(); u[o0]=v[q]; Z.append(sc(u))
        Z=np.array(Z); O[f]=((r-Z.mean(0))/Z.std(0),100*(r-Z.mean(0)))
    return O
def show(n,L,F):
    print(f"\n{n}\n{'':12s}"+"".join(f"{'+'+str(k):>14s}" for k in(1,2,3,5,10,20))+f"{'line above':>14s}")
    for f,(z,d) in run(L,F).items(): print(f"{f:12s}"+"".join(f"{a:+7.1f}%({b:+4.0f})" for a,b in zip(d,z)),flush=True)
if __name__=="__main__":
    print("likeness beyond luck, in percentage points (z)")
    for n in("voynich_ZL_23","voynich_IT_23","voynich_ZL_1","seam_ZL_23_1","selfcopy_1","naibbe"): show(n,rd("texts/"+n),SL)
    LA={"first letter":lambda w:w[0],"ending":lambda w:w[-1],"length":lambda w:min(9,len(w)),"vowel count":lambda w:min(4,sum(c in "aeiouy" for c in w)),"has s":lambda w:"s" in w}
    for n in("latin_clean","german_clean"): show(n,rd("texts/"+n),LA)
    print("\nHow freely do the variables combine inside a word? (1 = freely, 0 = one fixes all)")
    for n,F in(("voynich_ZL_23",SL),("seam_ZL_23_1",SL),("selfcopy_1",SL),("naibbe",SL),("latin_clean",LA)):
        W=[w for x in rd("texts/"+n) for w in x]; H=lambda v:-sum(c/len(W)*math.log2(c/len(W)) for c in collections.Counter(v).values()); F={k:f for k,f in F.items() if k!="length"}; h=[H([str(f(w)) for w in W]) for f in F.values()]; print(f"{n:16s} variables apart {sum(h):.2f} bits, together {H([tuple(str(f(w)) for f in F.values()) for w in W]):.2f} bits, whole word {H(W):.2f}")
