"""own loader; does not import run.py / lib.py. page = (group,sheet,leaf no,side,lines) ; line = (number of -aiin, number of -ain or -aiin)"""
import json,re,itertools,math,sys,time; import numpy as np
from collections import defaultdict,Counter
J=json.load(open("tinyai/zl.json",encoding="utf8"))
KIND={("B","2","H"):"plantsB",("B","2","B"):"bathing",("B","3","S"):"stars",("A","1","H"):"plantsA",("A","1","P"):"jarsA"}
Bg=["plantsB","bathing","stars"]; Ag=["plantsA","jarsA"]
def it2a():
    P=defaultdict(list)
    for l in open("replication/IT2a-n.txt",encoding="latin-1"):
        m=re.match(r"<(f\w+)\.\d+\w*,.P\w>\s+(.*)",l)
        if m:
            t=re.sub(r"<[-~]>",".",m[2]); t=re.sub(r"<.*?>","",t); t=re.sub(r"\[(.*?):.*?\]",r"\1",t); t=re.sub(r"@\d+;","*",t); t=re.sub(r"[{}'\s]","",t)
            P[m[1]].append([w for w in re.split("[.,]",t) if w])
    return P
def load(names,rd="ZL",endrule=None):
    T={n:[l for l,_,_ in L] for n,L in J["PG"]} if isinstance(J["PG"],list) else {n:[l for l,_,_ in L] for n,L in J["PG"].items()}
    X=T if rd=="ZL" else it2a(); out=[]
    for n in T:
        m=J["meta"][n]; k=(m.get("L"),m.get("H"),m.get("I")); a=re.match(r"f(\d+)([rv])",n)
        if n=="f115r": k=("B","3","S")
        g=KIND.get(k)
        if not a or g not in names or not X.get(n): continue
        L=[]
        for l in X[n]:
            y=[1 if w[-4:]=="aiin" else 0 for w in l if re.search(r"(?<!i)i{1,2}n$",w) and re.search(r"aii?n$",w)]
            if y: L.append((sum(y),len(y)))
            else: L.append((0,0))
        out.append(dict(g=g,s=m["Q"]+m["B"],f=int(a[1]),side=a[2],name=n,L=np.array(L),y=sum(a for a,_ in L),n=sum(b for _,b in L),h=m.get("H"),lang=m.get("L")))
    return out
