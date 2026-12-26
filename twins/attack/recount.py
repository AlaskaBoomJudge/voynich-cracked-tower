from own import *
from lib import text
from multiprocessing import Pool
def go(a):
    t,s,x,y=a; T=text(t); T=[p for p in T if s is None or p[2]==s]; u=U(T,x,y)
    return a,(S0(u) if u.y.sum()>20 else None)
if __name__=="__main__":
    for t in("ZL","IT"):
        W=Counter(w for p in text(t) for l in p[5] for w in l[0]); print(t,"words",sum(W.values()),"different",len(W),"lost:",{nm(a,b):len(W)-len({w.replace(b,a) for w in W}) for a,b in PAIRS},"d/t",len(W)-len({w.replace("t","d") for w in W}))
    j=[(t,s,a,b) for t in("ZL","IT") for s in(None,"1","2","3") for a,b in PAIRS]+[("latin",None,a,b) for a,b in("ei","ao","uo","mn","bp","tc","rs","lr","gq")]+[("bacon",None,a,b) for a,b in("ei","mn","bp")]+[("ZL",None,a,b) for a,b in("dk","ao","oy","dl","rs","Ce","lo","sd","CT","pt","kl","ek","nr")]
    with Pool(3) as p:
        for a,r in p.imap(go,j): print(a[0],a[1] or "all",nm(a[2],a[3]),sh(r) if r else "too few",flush=True)
