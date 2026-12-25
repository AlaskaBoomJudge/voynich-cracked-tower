"""Are line-first d s y t p words newer (not seen inside on other sheets) than inside words with the same scribe, first and second sign? 95% range by sheets."""
import sys; sys.path.insert(0,"undo/attack")
from lib import *
for src in("ZL","IT"):
    R=recs(load(src)); L=Look(R)
    for t,S in(("all",None),("scribe 1","1"),("scribe 2","2"),("scribe 3","3"),("before ch/sh","C"),("before a","a"),("before o","o")):
        f=lambda r:r["w"][0] in DF and (S is None or r["H"]==S or (S in "Cao" and r["w"][1] in (S if S!="C" else "CS"))); by=defaultdict(lambda:defaultdict(lambda:[0,0])); cn=defaultdict(lambda:defaultdict(lambda:[0,0]))
        for r in R:
            if r["z"] in"FI" and f(r): q=(by if r["z"]=="F" else cn)[r["s"]][(r["H"],r["w"][:2],min(len(r["w"]),8))]; q[0]+=1; q[1]+=L(r["w"],r["s"])==0
        sh=list({*by,*cn}); K=sorted({k for d in(by,cn) for v in d.values() for k in v}); ix={k:i for i,k in enumerate(K)}
        A=np.zeros((2,len(sh),len(K),2))
        for d,D in enumerate((by,cn)):
            for i,s in enumerate(sh):
                for k,v in D[s].items(): A[d,i,ix[k]]=v
        def st(w): a,b=np.tensordot(w,A[0],1),np.tensordot(w,A[1],1); u=(a[:,0]>0)&(b[:,0]>0); return 100*a[u,1].sum()/a[u,0].sum(),100*(a[u,0]*b[u,1]/b[u,0]).sum()/a[u,0].sum(),a[u,0].sum()
        v=st(np.ones(len(sh))); B=[(lambda x:x[0]-x[1])(st(rng.multinomial(len(sh),np.ones(len(sh))/len(sh)).astype(float))) for _ in range(500)]
        print(f"{src} {t:13s} n {v[2]:.0f}: new {v[0]:.0f}% against {v[1]:.0f}% inside, matched on scribe, first two signs, length: {v[0]-v[1]:+.1f} [{np.percentile(B,2.5):+.0f},{np.percentile(B,97.5):+.0f}]")
