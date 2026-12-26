import json,os,numpy as np
D=os.path.dirname(os.path.abspath(__file__)); R=json.load(open(D+"/practice.json")); C={}
for k in sorted({r["cfg"] for r in R}):
    T=[];H=[];L=[]
    for t in("latin","bacon","chirino"):
        q=[r for r in R if r["text"]==t and r["cfg"]==k]; le=[r["S"] for r in q if not r["twin"] and r["open"]>=.15]
        T.append(np.percentile([r["S"] for r in q if r["twin"] and r["what"] not in("mild habit","strong habit")],95)); H.append(np.percentile([r["S"] for r in q if r["what"]=="strong habit"],95)); L.append(np.percentile(le,5) if len(le)>=10 else -1)
    C[k]=dict(T=max(T),H=max(H),L=min(L) if min(L)>=0 else None)
json.dump(C,open(D+"/cuts2.json","w"),indent=1); print({k:[None if x is None else round(x,1) for x in v.values()] for k,v in C.items()})
def verdict(S,op,c):
    if op<.15 or c["L"] is None or c["T"]>=c["L"]: return "cannot tell"
    if S<=c["T"]: return "one"
    if S>=c["L"]: return "two" if S>c["H"] else "cannot tell"
    return "one+habit" if S<=c["H"] else "in between"
