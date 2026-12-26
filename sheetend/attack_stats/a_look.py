from data import *
print("zl meta example",J["meta"]["f103r"]); 
for rd in("ZL","IT2a"):
    for g in Bg+Ag:
        P=load([g],rd); n=sum(p["n"] for p in P); print(rd,g,"pages",len(P),"leaves",len({p["f"] for p in P}),"sheets",len({p["s"] for p in P}),"sheets with 2 leaves",sum(len({q["f"] for q in P if q["s"]==s})==2 for s in {p["s"] for p in P}),"n",n,"rate %.3f"%(sum(p["y"] for p in P)/n))
P=load(Bg); have={p["name"] for p in P}
for f in list(range(26,56))+list(range(75,85))+list(range(103,117)):
    for r in "rv":
        n=f"f{f}{r}"
        m=J["meta"].get(n)
        if n not in have and m and m.get("L")=="B": print("left out",n,m)
print(Counter(w[-5:] for n,L in J["PG"] .items() for l,_,_ in L for w in l if w.endswith("in")).most_common(12)) if isinstance(J["PG"],dict) else print(type(J["PG"]))
