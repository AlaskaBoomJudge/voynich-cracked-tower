"""How often the fixed cut-offs are right, by text and pair size -> accuracy"""
import json,os,numpy as np
from collections import defaultdict,Counter
D=os.path.dirname(os.path.abspath(__file__)); C=json.load(open(D+"/cuts.json")); R=json.load(open(D+"/practice.json"))
def call(S,op,k):
    c=C[k]
    if c["L"] is None or c["T"]>=c["L"] or op<.15: return "cannot"
    if S>=c["L"] and S>c["H"]: return "two"
    if S>=c["L"]: return "cannot"
    return "one" if S<=c["T"] else "habit"
if __name__=="__main__":
    print({k:tuple(None if v is None else round(v,1) for v in c.values()) for k,c in C.items()})
    A=defaultdict(Counter)
    for r in R:
        g="two" if not r["twin"] else "habit planted" if r["what"] in("mild habit","strong habit") else "one"
        A[r["text"],r["cfg"],g][call(r["S"],r["open"],r["cfg"])]+=1
    for k,v in sorted(A.items()): n=sum(v.values()); print(*k,{a:round(100*b/n) for a,b in v.items()},n)
    w=[(r["text"],r["what"],round(r["S"]),round(r["open"],2)) for r in R if not r["twin"] and r["cfg"] in("k/t all","T/K all","p/f all","C/S all","l/r all") and call(r["S"],r["open"],r["cfg"]) in("one","habit")]; print("letters called one or habit",w)
    for t in("latin","bacon","chirino"):
        print(t,"R twins 5/95",np.percentile([r["R"] for r in R if r["twin"] and r["text"]==t and r["cfg"] in("k/t all","C/S all","l/r all")],[5,95]).round(2),"R letters 5/50/95",np.percentile([r["R"] for r in R if not r["twin"] and r["open"]>=.15 and r["text"]==t and r["cfg"] in("k/t all","C/S all","l/r all")],[5,50,95]).round(2))
    print({k:np.round(np.mean([r["S"] for r in R if r["what"]==k and r["cfg"] in("k/t all","C/S all")]),1) for k in {r["what"] for r in R if r["twin"]}})
    print("most alike pairs",sorted({(r["what"],round(r["S"])) for r in R if r.get("like") and r["cfg"]=="k/t all" and r["text"]=="latin"},key=lambda z:z[1]))
