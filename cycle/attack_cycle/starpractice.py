import sys; sys.path.insert(0,"../order")
import stars as S_
from stars import *
S_.TOT=TOT*np.where(hf=="a",1/1.28,1/1.08)
def go(a):
    k,s=a; r=np.random.default_rng([88000+s]+[ord(c) for c in k]); return k,D.test(make(k,r),r,500,PF)[0]
if __name__=="__main__":
    J=[(k,s) for k in["fitted levels","page random","wandering"]+[f"cycle {T} {c} book regular" for c in(50,25) for T in(7,12,30)] for s in range(40)]; res=defaultdict(list)
    with Pool(2) as P:
        for k,p in P.imap(go,J):
            res[k].append(p)
            if len(res[k])==40: q=np.array(res[k]); print(k,"p<=.05 %.2f p<=.01 %.2f"%(np.mean(q<=.05),np.mean(q<=.01)),flush=True)
