"""practice.py : planted twins and real letter pairs at each Voynich pair's numbers -> practice.json, cuts.json. Voynich: only counted, not scored."""
import sys; sys.path.insert(0,"twins/text")
from lib import *; from multiprocessing import Pool; from itertools import combinations; import zlib
PAIRS=[("C","S"),("k","t"),("p","f"),("T","K"),("P","F"),("m","g"),("l","r")]
SUBS={"all":lambda p:True,"scribe1":lambda p:p[2]=="1","scribe2":lambda p:p[2]=="2","scribe3":lambda p:p[2]=="3"}
def targets():
    T=text("ZL"); o={}
    for s,f in SUBS.items():
        c=counts(sub(T,f))
        for a,b in PAIRS: o[f"{a}/{b} {s}"]=tuple(sorted((c[a],c[b]),reverse=True))
    return o
def job(a):
    tx,cfg,(hi,lo)=a; T=text(tx); c=counts(T); rng=np.random.default_rng(zlib.crc32((tx+cfg).encode())); out=[]; L=[x for x,n in c.items() if x.isalpha() and n>=30]
    if lo<5: return out
    big=[x for x in L if c[x]>=.95*(hi+lo)] 
    for k in KINDS:
        for r in range(6):
            x=big[rng.integers(len(big))]; U=Uses(T,x,"",(hi+lo,0),rng); d=score(U.with_y(plant(U,k,lo/(hi+lo),rng))); out.append(dict(text=tx,cfg=cfg,what=k,sign=x,twin=1,**{q:float(v) for q,v in d.items()}))
    Q=[(a,b) for a,b in combinations(L,2) if max(c[a],c[b])>=.5*hi and min(c[a],c[b])>=.5*lo]
    like=[q for q in Q if set(q) in [set(z) for z in("ei","mn","bp","uo","ct","dt","lr","ao","ae","fp","cg","st","iu","nu")]]; rest=[q for q in Q if q not in like]
    Q=like+[rest[i] for i in rng.permutation(len(rest))[:46]]
    for a,b in Q:
        if c[a]<c[b]: a,b=b,a
        d=score(Uses(T,a,b,(hi,lo),rng)); out.append(dict(text=tx,cfg=cfg,what=a+"/"+b,twin=0,like=(a,b) in like or (b,a) in like,**{q:float(v) for q,v in d.items()}))
    print(tx,cfg,hi,lo,"twins 95%:",np.round(np.percentile([o["S"] for o in out if o["twin"] and o["what"]!="strong habit"],95),1),"strong habit max",round(max(o["S"] for o in out if o["what"]=="strong habit"),1),"letters 5%:",np.round(np.percentile([o["S"] for o in out if not o["twin"]],5),1) if Q else None,len(Q),flush=True); return out
if __name__=="__main__":
    G=targets(); jobs=[("latin",k,v) for k,v in G.items()]+[(t,k,v) for t in("bacon","chirino") for k,v in G.items()]
    print(G)
    with Pool(3) as p: R=[x for r in p.imap_unordered(job,jobs,chunksize=1) for x in r]
    json.dump(R,open(D+"/practice.json","w"))
    cuts={}
    for k in G:
        q=[r for r in R if r["text"]=="latin" and r["cfg"]==k]
        if not q: continue
        g=lambda f:[r["S"] for r in q if f(r)]
        le=g(lambda r:not r["twin"] and r["open"]>=.15)
        cuts[k]=dict(T=np.percentile(g(lambda r:r["twin"] and "habit" not in r["what"] or r["what"]=="all+mild habit"),95),H=np.percentile(g(lambda r:r["what"]=="strong habit"),95),L=np.percentile(le,5) if len(le)>=10 else None)
    json.dump(cuts,open(D+"/cuts.json","w"),indent=1); print(json.dumps(cuts))
