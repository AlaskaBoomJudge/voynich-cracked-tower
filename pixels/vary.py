from dig import *
P=[p for p in PG if meta.get(p[0],{}).get("L") in("A","B") and sum(len(l[0]) for l in p[1])>=80]
W=lambda p:[w for l in p[1] for w in l[0]]
f={"starts with qo":lambda w:w[:2]=="qo","ends in dy":lambda w:w[-2:]=="dy","has ii (aiin)":lambda w:"ii" in w,"ends in ol or or":lambda w:w[-2:] in("ol","or"),"starts with ch/sh":lambda w:w[0] in "CS"}
for L in "AB":
    Q=[W(p) for p in P if meta[p[0]]["L"]==L]; N=[p[0] for p in P if meta[p[0]]["L"]==L]; al=[w for q in Q for w in q]; print("Currier",L,len(Q),"pages")
    for n,g in f.items():
        r=np.array([np.mean([g(w) for w in q]) for q in Q]); m=np.mean([g(w) for w in al]); luck=np.sqrt(np.mean([m*(1-m)/len(q) for q in Q])); print(f"  {n:20s} average {100*m:4.1f}%  lowest tenth {100*np.quantile(r,.1):4.1f}  highest tenth {100*np.quantile(r,.9):4.1f}  spread {100*r.std():4.1f} (luck alone {100*luck:.1f})  {N[r.argmin()]} {100*r.min():.0f}% / {N[r.argmax()]} {100*r.max():.0f}%")
