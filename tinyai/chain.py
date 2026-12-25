"""Yardstick: letter chains with fallback (Witten-Bell) on the same split. Page context only inside the order."""
import sys;sys.path.insert(0,'tinyai')
from gpt import *
from collections import defaultdict,Counter
f=folds(); N=len(V)-3
def fit(S,o):
    C=[defaultdict(Counter) for _ in range(o+1)]
    for s in S:
        s=["<pg>"]*o+list(s)
        for i in range(o,len(s)):
            for k in range(o+1): C[k][tuple(s[i-k:i])][s[i]]+=1
    return C
def bits(C,s,o):
    r=[];s=["<pg>"]*o+list(s)
    for i in range(o,len(s)):
        p=1/N
        for k in range(o+1):
            c=C[k].get(tuple(s[i-k:i])); 
            if c: n=sum(c.values()); t=len(c); p=(c[s[i]]+t*p)/(n+t)
        r.append(-math.log2(p))
    return r
res={}
for o in range(1,8):
    tot=n=0
    for k in range(8):
        C=fit([s for m_,s,_ in P if f[m_] not in(k,(k+1)%8)],o)
        for m_,s,_ in P:
            if f[m_]==k:
                b=bits(C,s,o); tot+=sum(b); n+=len(b)
                if o==4: res[m_]=np.array(b)
    print(o,round(tot/n,4),flush=True)
np.savez("tinyai/out/"+os.environ.get("TXT","zl")+"_chain4.npz",**res)
