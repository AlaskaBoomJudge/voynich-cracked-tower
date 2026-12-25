"""follow-up of the two settings where the Voynich topped the look-alikes. New look-alikes: own join table for each stretch of C words (habits that drift through the book), with and without half-remembering"""
from core import *
from multiprocessing import Pool
def local(L,C,k,mem):
    """each stretch of C words made separately with its own joins; words from the same 500 words"""
    O=[]; i=0
    while i<len(L):
        j=i;n=0
        while j<len(L) and n<C: n+=len(L[j]); j+=1
        O+=lseam(L[i:j],k*100+i); i=j
    if not mem: return O
    # half-remembering: swap inside the look-alike -> choose among 6 same-first-two-same-last-two-free candidates by likeness
    r=random.Random(k); w=fl(O); B=[collections.defaultdict(list) for _ in range(len(w)//500+1)]
    for t,z in enumerate(w): B[t//500][z[:2],z[-2:]].append(z)
    t=0; H=[]; X=[]
    for x in O:
        o=[]
        if r.random()<.5: H=[]
        for z in x:
            g=B[t//500][z[:2],z[-2:]]
            if H and len(g)>1: m=fe(H[-1-min(len(H)-1,int(r.expovariate(.7)))]); z=r.choices(g,[math.exp(mem*sum(a==b for a,b in zip(fe(y),m))) for y in g])[0]
            o.append(z); H=(H+[z])[-20:]; t+=1
        X.append(o)
    return X
SET={"1-1 span all":dict(e=(1,1),span=99999),"2-4 apart 1-1":dict(dist=(2,3,4),e=(1,1)),"2-2 span all":dict(span=99999)}
def job(a):
    n,s=a; e=n[0]; L=V if e=="ZL" else IT
    if n[1]=="scribe1": L=T[f"Voynich_{e}_1"]
    elif n[1].startswith("local"): L=local(L,int(n[1].split()[1]),n[2],1. if "mem" in n[1] else 0)
    r=run(L,ks=(2,4,8,16),perms=40,**SET[s]); return n,s,r["z"],carry(L,4)[0]
if __name__=="__main__":
    N=[(e,"VOY",0) for e in("ZL","IT")]+[(e,"scribe1",0) for e in("ZL","IT")]+[(e,k,i) for k in("local 3000","local 1500","local 3000 mem") for e in("ZL","IT") for i in range(1,6)]
    with Pool(5) as p: R=p.map(job,[(n,s) for n in N for s in SET],chunksize=1)
    for s in SET:
        print("==",s," rep | k2 k4 k8 k16")
        for k in("VOY","scribe1","local 3000","local 1500","local 3000 mem"):
            for e in("ZL","IT"):
                x=[(z,c) for n,q,z,c in R if q==s and n[0]==e and n[1]==k]; print(f"{k:15s} {e} carry {np.mean([c for _,c in x]):.1f} rep "+" ".join(f"{z[0]:.1f}" for z,_ in x)+" | k2 "+" ".join(f"{z[1]:.1f}" for z,_ in x)+" | k8 "+" ".join(f"{z[3]:.1f}" for z,_ in x))
