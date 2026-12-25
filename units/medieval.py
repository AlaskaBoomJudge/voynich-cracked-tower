"""Spot check of the attack: f/ff and triples in medieval recipe manuscripts; Voynich ii before n and elsewhere; triples."""
import importlib.util as u,os
s=u.spec_from_file_location("units_runs",os.path.join(os.path.dirname(os.path.abspath(__file__)),"runs.py")); R=u.module_from_spec(s); s.loader.exec_module(R)
from units import *
import texts
top=[]; tri=[]
for m in texts.MSS:
    W=[controls.cl(w) for x in texts.manuscript(m).values() for _,r in x for w,_ in r if controls.cl(w)]
    for x,c in R.runs(W).items():
        n=sum(c.values())
        if n>=100: top.append((round(c[2]/max(1,c[1]),2),m,x,c[1],c[2],round(100*n/len(W),1)))
        if n>=300: tri.append((round(100*c[3]/n,2),m,x,c[3],n))
print("manuscripts",len(texts.MSS)); print("highest double/single (ratio, book, letter, singles, doubles, runs per 100 words):",sorted(top,reverse=True)[:9]); print("highest share of triples % :",sorted(tri,reverse=True)[:8])
for h in "123":
    W=list(R.vlines("data/raw/zl/ZL3b-n.txt",h)); d=R.runs(W); a=collections.Counter(); b=collections.Counter()
    for w in W:
        for m in re.finditer(r"i+",w): (a if w[m.end():m.end()+1]=="n" else b)[len(m[0])]+=1
    print("scribe",h,"i before n",dict(a),"elsewhere",dict(b),"| triples % i",round(100*d["i"][3]/sum(d["i"].values()),1),"e",round(100*d["e"][3]/sum(d["e"].values()),1))
