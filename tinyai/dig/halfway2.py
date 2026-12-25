"""Runs of lines again, on plain sign counts: stronger shuffles for the top, IT2a, paragraph starts, and other texts poured into the same pages."""
import halfway_core as H
from halfway_core import *
import sys
def get(name):
    if name=="ZL": return {n:[l for l,_,_ in L] for n,L in PG}
    if name=="IT2a": return {n:[[w for w,*_ in words(t)] for _,t in IT.get(n,[])] for n,_ in PG}
    if name=="latin": return {n:[l for l,_,_ in L] for n,L in json.load(open("tinyai/latin.json"))["PG"]}
    w=open(f"recut/texts/{name}.txt",encoding="utf8").read().split(); w=w*(1+36000//len(w)); it=iter(w); return {n:[[join(next(it)) for _ in l] for l,_,_ in L] for n,L in PG}
def go(name,NP=300,only=None):
    X=get(name); top=[c for c,_ in Counter(c for L in X.values() for l in L for w in l for c in w).most_common(22)]; out={}
    for n,L in X.items():
        L=[l for l in L if l]
        if len(L)<10 or (only and n not in only): continue
        M=np.array([[sum(w.count(c) for w in l) for c in top] for l in L],float); W=M.sum(1); p=M.sum(0)/W.sum(); k=M.sum(0)>=8; M=M[:,k]; H.SD2=(p*(1-p))[k]
        t,a,b=scan(M,W,4); s=np.array([scan(M,W,4,rng.permutation(len(M)))[0] for _ in range(NP)]); out[n]=((1+(s>=t).sum())/(NP+1),(t-s.mean())/s.std(),a,b,len(M))
    return out
if __name__=="__main__":
    Z={}
    for name in("ZL","IT2a","latin","selfcopy_1","naibbe"):
        try: Z[name]=o=go(name)
        except Exception as e: print(name,"failed",e); continue
        p=np.array([v[0] for v in o.values()]); z=np.array([v[1] for v in o.values()]); print(f"{name:12s} pages {len(p)}: p<.05 {100*(p<.05).mean():.0f}% (luck 5), p<.01 {100*(p<.01).mean():.0f}% (luck 1), middle z {np.median(z):.2f}, top z {np.sort(z)[::-1][:6].round(1)}",flush=True)
    # edges at paragraph starts?
    E=Z["ZL"]; hit=[];lk=[]
    for n,(p,z,a,b,m) in E.items():
        if p>=.05: continue
        s={i for i,(l,t,e) in enumerate(dict(PG)[n]) if t and i}
        if not s: continue
        for c in (a,b):
            if 0<c<m: hit.append(c in s); lk.append(np.mean([x in s for x in range(4,m-3)] or [0]))
    print("edges of the runs (p<.05 pages) on a paragraph start:",sum(hit),"of",len(hit),"luck",round(sum(lk),1))
    best=sorted(E,key=lambda n:-E[n][1])[:10]; A=go("ZL",20000,best); B=go("IT2a",5000,best)
    for n in sorted(best,key=lambda n:A[n][0]): print("  ",n,"ZL lines",A[n][2]+1,"-",A[n][3],"of",A[n][4],f"p {A[n][0]:.5f} x167 = {min(1,167*A[n][0]):.3f} z {A[n][1]:.1f} | IT2a lines",B[n][2]+1,"-",B[n][3],f"p {B[n][0]:.4f} z {B[n][1]:.1f}")
