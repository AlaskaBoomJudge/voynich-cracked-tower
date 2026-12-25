"""Attack 2: full 17 facts and slow slot for the clerk-like codes of a1, with the study's own scoring; also seeds. Facts limits as in table.py"""
import sys; sys.path[:0]=["numerals","pixels","numerals/attack"]
from a1 import *; import pickle
F="order signs twins len lensd kinds top100 top1 wo tie over ls le look dbl pgdiff fade".split()
R0=pickle.load(open("numerals/part2_voynich.pkl","rb"))[:2]; lo={f:min(v[1][f] for v in R0) for f in F}; hi={f:max(v[1][f] for v in R0) for f in F}
def ok(f,x): return abs(x)<=.02 if f=="over" else x>=1-1.5*(1-lo[f]) if f=="order" else lo[f]/1.5<=x<=hi[f]*1.5
def make(la,kind,N,rng):
    if kind=="reuse .8": return reuse(la,N,.8,rng)
    if kind=="reuse .85 + 25% nulls": return nulls(reuse(la,N,.85,rng),N,.25,300,rng)
    if kind=="uneven spellings (8)": return hom(la,N,8,1,rng)
    if kind=="uneven spellings (8) + 25% nulls": return nulls(hom(la,N,8,1,rng),N,.25,300,rng)
    if kind=="list + 40% nulls": return nulls(encode("a",la,[N])[0],N,.4,1000,rng)
def job2(a):
    la,kind,seed=a; V=voy()["23"]; N=len(flat(V)); rng=np.random.default_rng(seed); o=make(la,kind,N,rng); mm=model()
    top=max([x for x in o if x<10**6]); nn=len({x for x in o if x>=10**6})
    # nulls: numbers mixed among the real ones, i.e. unused numbers of the same list
    free=rng.permutation(np.setdiff1d(np.arange(1,top+3*nn+400),np.array([x for x in o if x<10**6]))); o=[x if x<10**6 else int(free[(x-10**6)%len(free)]) for x in o]
    # 2 ways of writing: numbers in counting order; or list numbered so that common entries get the short numbers
    W=voynote(mm,max(o)); P=pour(V,[W[x-1] for x in o]); f=facts(P); s=slow(P,starts=1); c=Counter(o); rk={x:i for i,(x,_) in enumerate(c.most_common())}; Ws=sorted(W[:],key=lambda w:len(w)); P2=pour(V,[Ws[rk[x]] for x in o]); f2=facts(P2)
    return a,f,ssum(s),f2
if __name__=="__main__":
    J=[(la,k,sd) for sd in(1,2) for la in KEY for k in("reuse .8","reuse .85 + 25% nulls","uneven spellings (8)","uneven spellings (8) + 25% nulls","list + 40% nulls")]
    with Pool(4) as p:
        for a,f,s,f2 in p.imap(job2,J):
            for t,g in(("counting order",f),("short for common",f2)): print(a,t,"facts met",sum(ok(k,g[k]) for k in F),"missed",{k:round(float(g[k]),3) for k in F if not ok(k,g[k])},"| kinds %.2f top100 %.2f order %.3f"%(g["kinds"],g["top100"],g["wo"]))
            print("     strongest slot",[round(float(x),2) for x in s[0][:4]],flush=True)
