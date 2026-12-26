"""Three manuscripts copied letter by letter (and one old edition): real two-shape letters against real different letters."""
import sys; sys.path.insert(0,"twins/text")
from lib import *; from multiprocessing import Pool; from itertools import combinations
TW={"frederick":["ſs","ꝛr","vu"],"salamanca":["sſ","rꝛ","uv","ij","iy"],"vienna":["ſs","uv","iy"],"chirino":["uv","ij","iy"]}
def job(tx):
    T=text(tx); c=counts(T); L=[x for x in c if x.isalpha() and x.islower() and c[x]>=600 or x in "ꝛꝺſʒ" and c[x]>=600]; tw=[set(q) for q in TW[tx]]; o=[]
    for a,b in combinations(L,2):
        if c[a]<c[b]: a,b=b,a
        U=Uses(T,a,b); t={a,b} in tw; r=dict(text=tx,pair=a+"/"+b,twin=int(t),**{k:float(v) for k,v in score(U).items()}); r["strict"]=float(score(U,strict=True)["S"]) if t else None; o.append(r)
        if t: print(tx,r["pair"],{k:round(v,2) for k,v in r.items() if isinstance(v,float)},flush=True)
    l=[r["S"] for r in o if not r["twin"] and r["open"]>=.15]; z=sorted([(round(r["S"],1),r["pair"],round(r["open"],2)) for r in o if not r["twin"]])
    print(tx,"different letters:",len(l),"5%,median",np.percentile(l,[5,50]).round(1),"lowest",z[:8],flush=True); return o
if __name__=="__main__":
    with Pool(2) as p: R=sum(p.map(job,TW),[])
    json.dump(R,open(D+"/scribes.json","w"))
