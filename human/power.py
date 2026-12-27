"""Would the eyes-or-memory test notice? Same scribe, same layout, looking planted at known strength. Star list and bathing pages pooled as one text."""
import sys; sys.path[:0]=["human","pen","battle/round2","battle"]
from eyes2 import *; import scribe
def one_(a):
    n,o,s=a; P=[]
    for g in ("home","stars","bath"):
        S=sheets(g); tx=[("s"+str(i),[(p["name"],p["lines"]) for p in b["pages"]]) for i,b in enumerate(S)]; b=scribe.Scribe(tx,**o); P+=[dict(name=p,lines=L) for _,Q in b.write(tx,random.Random(s)) for p,L in Q]
    C=[c for c in map(curves,P) if c[0][0] and c[1]]; return n,st(C,0)
if __name__=="__main__":
    z=json.load(open("human/frozen.json")); V={"no looking":z["none"],"memory, tuned":z["memory"],"eyes, tuned":z["eyes"],"both, tuned":z["both"]}
    for l in (.2,.4): V[f"eyes strong, look {l}"]={**z["none"],"look":l,"eye":1,"sx":4,"sy":1,"pull":60}
    V["memory strong, look 0.4"]={**z["none"],"look":.4,"eye":0,"tau":8,"pull":60}
    R=defaultdict(list)
    with ProcessPoolExecutor(8) as p:
        for n,v in p.map(one_,[(n,o,s) for n,o in V.items() for s in range(8)]): R[n].append(v)
    for n,v in R.items(): v=np.array(v); print(f"{n:28s}","  ".join(f"{t} {m:+.2f} (spread {s:.2f})" for t,m,s in zip(("peak","slope","level"),v.mean(0),v.std(0))),flush=True)
