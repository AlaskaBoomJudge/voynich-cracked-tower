from mp import *; from multiprocessing import Pool; import zlib
BO=D["B"]; T={}
for e in("ZL23","IT23"): T["VOYNICH",e]=VOY[e]
for k in("ZL0","ZL1","ZL2","ZL3","IT0","IT1"): T["look-alike",k]=D["LA"][k]
T["self","1"]=D["O"]["self1"]; T["naibbe","1"]=D["O"]["naibbe"]
for n in("german137","salamanca","paris412","vienna2875"): T["one form",n]=dress(BO[n],1,31); T["seven",n]=dress(BO[n],7,32)
SET={"preset":{},"span1000":dict(span=1000),"block300":dict(B=300),"6 dirs":dict(k=6),"exact place":dict(place="exact"),"one sign held":dict(ea=1,eb=1),"one sign, whole book":dict(ea=1,eb=1,span=10**7),"two signs, whole book":dict(span=10**7)}
def job(a):
    n,s,sd=a; return a,score(T[n],seed=sd,**SET[s])
if __name__=="__main__":
    JJ=[(n,"preset",sd) for n in T if n[0]=="VOYNICH" for sd in(101,102,103,104,105)]+[(n,"preset",101) for n in T if n[0]!="VOYNICH"]+[(n,s,201) for s in SET if s!="preset" for n in T if n[0] in("VOYNICH","look-alike") or n[1] in("salamanca","vienna2875")]
    with Pool(5) as p:
        for (n,s,sd),(z,K) in p.imap(job,JJ): print(f"{n[0]:11s} {n[1]:11s} {s:22s} seed{sd} K{K} {fmt(z)}",flush=True)
