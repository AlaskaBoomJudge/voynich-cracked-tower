import json,re,numpy as np
from collections import Counter,defaultdict
J=json.load(open("tinyai/zl.json")); PG=J["PG"]; meta=J["meta"]; R=json.load(open("tinyai/surprise.json"))
UN=str.maketrans({"C":"ch","S":"sh","T":"cth","K":"ckh","P":"cph","F":"cfh"}); un=lambda w:w.translate(UN)
sheet=lambda n:(meta[n].get("Q"),meta[n].get("B"))
ORDER=[n for n,L in PG if any(l for l,_,_ in L)]
def seqs():
    P=[]
    for n,L in PG:
        s=[];W=[]
        for i,(l,t,e) in enumerate(L):
            for j,w in enumerate(l):
                a=len(s); s+=list(w)+["=" if (e and j==len(l)-1) else "\n" if j==len(l)-1 else " "]; W.append((i,j,"".join(w),a,len(s)))
        if s: P.append((n,s,W))
    return P
P=seqs()
def folds(k=8):   # own copy of the published rule
    S={}
    for n,s,_ in P: S.setdefault(sheet(n),[]).append((n,len(s)))
    load=[{} for _ in range(k)]; f={}; g=lambda sh:(meta[S[sh][0][0]].get("H"),meta[S[sh][0][0]].get("L"))
    for sh in sorted(S,key=lambda x:(-sum(c for _,c in S[x]),str(x))):
        z=sum(c for _,c in S[sh]); i=min(range(k),key=lambda i:(load[i].get(g(sh),0)*2+load[i].get("all",0))); f[sh]=i; load[i][g(sh)]=load[i].get(g(sh),0)+z; load[i]["all"]=load[i].get("all",0)+z
    return {n:f[sheet(n)] for n,_,_ in P}
f=folds()
def rk(v): v=np.asarray(v,float); u,i,c=np.unique(v,return_inverse=True,return_counts=True); e=np.cumsum(c); return (e-(c-1)/2)[i]
sp=lambda a,b:float(np.corrcoef(rk(a),rk(b))[0,1]); pe=lambda a,b:float(np.corrcoef(a,b)[0,1])
