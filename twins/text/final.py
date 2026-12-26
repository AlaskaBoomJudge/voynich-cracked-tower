"""verdict table -> final.txt"""
import json,os,numpy as np
from cuts2 import C,verdict,D
V=json.load(open(D+"/voynich.json")); P=json.load(open(D+"/practice.json")); S=json.load(open(D+"/scribes.json"))
def left(r): q=r["n1"]/(r["n0"]+r["n1"]); return 100*r["open"]*(1-r["S"]/100)/(-(q*np.log2(q)+(1-q)*np.log2(1-q)))
N=dict(C="ch",S="sh",T="cth",K="ckh",P="cph",F="cfh"); nm=lambda p:"/".join(N.get(x,x) for x in p.split("/"))
if __name__=="__main__":
    from collections import defaultdict,Counter
    A=defaultdict(Counter)
    for r in P: A[r["text"],"habits" if r["what"] in("mild habit","strong habit") else "one" if r["twin"] else "two",r["cfg"]][verdict(r["S"],r["open"],C[r["cfg"]])]+=1
    print("accuracy at each pair's numbers, whole book, three texts together")
    for k in [k for k in C if k.endswith("all")]:
        for g in("one","habits","two"):
            t=sum((A[x,g,k] for x in("latin","bacon","chirino")),Counter()); n=sum(t.values()); print(k,g,{a:round(100*b/n) for a,b in t.items()},n)
    print("manuscripts, k/t cuts:"); c=C["k/t all"]
    for t in("frederick","salamanca","vienna","chirino"):
        q=[r for r in S if r["text"]==t and not r["twin"] and r["open"]>=.15]; print(t,"letters",dict(Counter(verdict(r["S"],r["open"],c) for r in q)),"real twins",[(r["pair"],round(r["S"],1),round(r["open"],2),round(left(r)),verdict(r["S"],r["open"],c)) for r in S if r["text"]==t and r["twin"]])
    print("Voynich")
    for r in V:
        if r["kind"]!="main" or r["S"] is None or r["text"]=="naibbe": continue
        print(r["text"],r["sub"],nm(r["pair"]),int(r["n0"]),int(r["n1"]),"S %.1f strict %.1f null95 %.1f | open %.2f left %.0f | R %.2f null [%.2f %.2f] ->"%(r["S"],r["strict"],np.percentile(r["nullS"],95),r["open"],left(r),r["R"],*np.percentile(r["nullR"],[2.5,97.5])),verdict(r["S"],r["open"],C[f"{r['pair']} {r['sub']}"]))
    for t in("ZL","IT"):
        b=[r for r in V if r["kind"]=="back" and r["text"]==t and r["sub"]=="all" and r["S"] is not None]; b=[r for r in b if set(r["pair"].replace("/","")) not in [set(x) for x in("CS","kt","pf","TK","PF","mg","lr")]]
        print(t,"other pairs",len(b),"leftover top",sorted([(round(left(r)),nm(r["pair"])) for r in b],reverse=True)[:14])
    l=[left(r) for r in P if not r["twin"] and r["cfg"]=="k/t all"]; w=[left(r) for r in P if r["twin"] and r["cfg"]=="k/t all"]; print("leftover, real letters 50/95/max",np.percentile(l,[50,95,100]).round(1),"planted twins 5/50",np.percentile(w,[5,50]).round(1)); 
    z=[left(r) for r in S if not r["twin"]]; print("leftover manuscripts letters 95/max",np.percentile(z,[95,100]).round(1))
