"""Second reading IT2a: the count yardstick only (no AI was trained on it). ZL3b by the same code beside it."""
import sys;sys.path[:0]=["tinyai/attack","twins/ai"]
import json,re,numpy as np
from collections import Counter,defaultdict
import importlib.util as u
import analyze_lib as al
import read3
f=json.load(open("twins/ai/folds.json"))
for name in("ZL","IT2a"):
    P=defaultdict(list)
    for n,_,w in read3.load(name): P[n].append([list(x) for x,_ in w])
    PG=[[n,[[l,False,False] for l in L]] for n,L in P.items() if n in f]
    C=Counter(c for _,L in PG for l,_,_ in L for w in l for c in w); L=[c for c,k in C.most_common() if k>=80 and c.isalpha()]; n=len(L)
    S={g:["<"]+[c for l,_,_ in X for i,w in enumerate(l) for c in list(w)+(["\n"] if i==len(l)-1 else [" "])]+["<"] for g,X in PG}; V=sorted({c for s in S.values() for c in s}); ix={c:i for i,c in enumerate(V)}; LI=np.array([ix[c] for c in L]); cos=al.cc(dict(PG=PG),L); R=defaultdict(list)
    for fo in range(8):
        M=np.full((len(V),)*2,.5)
        for g,s in S.items():
            if f[g] not in(fo,(fo+1)%8): x=np.array([ix[c] for c in s]); np.add.at(M,(x[:-1],x[1:]),1)
        LN=np.log2(M/M.sum(1,keepdims=True)); x=np.concatenate([[ix[c] for c in s] for g,s in S.items() if f[g]==fo]); D=[]
        for i in range(n): p=np.flatnonzero(x==LI[i]); D.append((LN[x[p-1]][:,LI],LN[LI][:,x[p+1]].T))
        for i in range(n):
            for j in range(i):
                if min(len(D[i][0]),len(D[j][0]))<5: continue
                a=D[i][0][:,i]-D[i][0][:,j]; b=D[j][0][:,j]-D[j][0][:,i]; c=D[i][1][:,i]-D[i][1][:,j]; d=D[j][1][:,j]-D[j][1][:,i]
                R[frozenset((L[i],L[j]))].append(((a.mean()+b.mean())/2,(c.mean()+d.mean())/2,al.auc(a,-b),al.auc(a+c,-(b+d))))
    A={k:np.mean(v,0) for k,v in R.items()}; T=list(map(frozenset,al.VP)); q=np.array([v for k,v in A.items() if k not in T]); print(name,"counts",{k:C[k] for k in"CStkpfTKmglr"}); print("  other pairs closest/5%/median: own next hit-before hit-both",q.min(0).round(2),np.quantile(q,.05,axis=0).round(2),np.median(q,0).round(2))
    for a,b in al.VP: k=frozenset((a,b)); print("  ",a,b,"cos %.2f"%cos[L.index(a),L.index(b)],A[k].round(2)) if k in A else print("  ",a,b,"too few")
