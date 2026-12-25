from base import *
for src in ("ZL","IT"):
    P=load(src); info=posterior(P); [setstate(l) for _,L in P for l in L]; X=[(META[n]["H"],l) for n,L in P for l in L]
    print(src,"pages",len(P),"sheets",len({sheet(n) for n,_ in P}),"lines",len(X),"paragraph-first",sum(l["top"] for _,l in X),"ordinary readable",sum(l["s"] is not None for _,l in X))
    for H in "123":
        Y=[l for h,l in X if h==H and l["s"] is not None]; print("  scribe",H,"lam %.2f"%np.mean([v for h,v in info if h==H]),"lines",len(Y),"expected added %.0f"%sum(l["p"] for l in Y),"hard",sum(l["s"]!="-" for l in Y),"| clean lines",sum(l["clean"] for l in Y),"added",sum(l["clean"] and l["s"]!="-" for l in Y))
    Y=[l for _,l in X if l["s"] is not None]
    print("  posterior spread",np.histogram([l["p"] for l in Y if l["w"][0][0] in A],bins=[0,.1,.3,.5,.7,.9,1.01])[0])
    for nm,q in (("clean",[l for l in Y if l["clean"]]),("all hard",Y)): print("  ",nm,Counter(l["s"] for l in q).most_common())
    print("   sample p:",{w:round(np.mean([l["p"] for l in Y if l["w"][0]==w]),2) for w,_ in Counter(l["w"][0] for l in Y if l["w"][0][0] in A).most_common(30)})
    c=Counter((l["s"],l["r"][0]) for l in Y if l["s"]!="-"); print("   sign>next",c.most_common(30))
