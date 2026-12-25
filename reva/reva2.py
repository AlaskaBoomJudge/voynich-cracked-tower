"""Second run: cth, ckh, cph, cfh as own signs, because in the first run the 'restore' step could not see the bench before a lone h. Also REVA's working units (a-family joined)."""
import reva as R0
from reva import *
from alph import benched_own
import re
OWN=True
def text():
    out=[]
    for h in "123": out+=[tuple(benched_own(w)) for w in V.W("ZL",h)]
    return out
R0.text=text; R0.CM=[x for x in CM]+["cth","ckh"]
def fam(w):
    return [(x,x) for x in re.findall(r"c[tkpf]h|ch|sh|ai*[nrlm]|i+n|i+|e|.",w)]
def job(a): R0.text=text; return R0.rank(a)
def units(k):
    out=[]
    for h in "123":
        W=V.W("ZL",h); f={"cth own":benched_own,"a-family joined (REVA units)":fam}[k]; out.append(min(bill(W,f,o)[0] for o in(1,2,3)))
    return k,[round(x,2) for x in out]
if __name__=="__main__":
    claim=dict(c="e",h="e",g="m")
    with ProcessPoolExecutor(5) as p:
        for _,x,n,d,g in p.map(job,[("real",x,0,0) for x in claim]): print(f"{x} ({n} uses) REVA says {claim[x]}: {d} lead {g}",flush=True)
        ok=[(x,d[0][0],g) for _,x,n,d,g in p.map(job,[("fake",x,n,s) for n in(105,186) for x in("e","m","iin","d","o","r","ch","y") for s in(1,2,3)])]; print("fake letters: right first",sum(a==b for a,b,_ in ok),"of",len(ok),"misses",[z for z in ok if z[0]!=z[1]])
        for r in p.map(units,["cth own","a-family joined (REVA units)"]): print(*r)
