"""Is EVERY line-first word an ordinary word with an added sign? (owner's claim)"""
import sys; sys.path[:0]=["path","pixels"]
exec(open("undo/edges.py",encoding="utf8").read().split('print("1 WHICH')[0])
Iw=[w for *_,p,w in R if p=="I"]; I=Counter(Iw); nI=len(Iw); is_=Counter(w[0] for w in Iw)
for z,nm_ in (("F","LINE STARTS"),("T1","PARAGRAPH STARTS")):
    X=[w for *_,p,w in R if p==z]; n=len(X); c=Counter(w[0] for w in X); print(nm_,n)
    exc={k:max(0,c[k]/n-is_[k]/nI) for k in c}; print(f"  least share that must differ in first sign: {100*sum(exc.values()):.0f}%")
    print("  first sign | share here / inside | typical use inside of the word as written -> first sign dropped (median uses per 10,000) | mostly commoner once dropped")
    for k,v in c.most_common(12):
        ws=[w for w in X if w[0]==k and len(w)>2]; a=[1e4*I[w]/nI for w in ws]; b=[1e4*I[w[1:]]/nI for w in ws]; ci=[w for w in Iw if w[0]==k and len(w)>2]; m=100*np.mean([I[w[1:]]>I[w]-1 for w in ci]) if len(ci)>20 else float("nan")
        print(f"   {k}: {100*v/n:4.1f}% / {100*is_[k]/nI:4.1f}% | {np.median(a):5.1f} -> {np.median(b):5.1f} | {100*np.mean([y>x for x,y in zip(a,b)]):3.0f}% (inside words {m:.0f}%)")
    # rebuild: drop the sign from the surplus only, chosen where the word is unknown or rare as written; does the start mix become the inside mix?
    drop=[k for k in exc if exc[k]>.005]; Y=[]
    for w in X:
        k=w[0]
        if k in drop and len(w)>2:
            pa=I[w]/nI*sum(1 for _ in (0,)); keep=(is_[k]/nI)/(c[k]/n); Y.append(w if rng.random()<keep else w[1:])
        else: Y.append(w)
    f=lambda W:Counter(w[0] for w in W); g=f(Y); L="oCqSdalkysrt"; print("  start mix, inside: "," ".join(f"{k} {100*is_[k]/nI:.0f}" for k in L)); print("  as written:        "," ".join(f"{k} {100*c[k]/n:.0f}" for k in L)); print("  surplus undone:    "," ".join(f"{k} {100*g[k]/len(Y):.0f}" for k in L)); print(f"  distance from inside mix: {js(c,is_):.1f} -> {js(g,is_):.1f}")
    ek=[w for w in X if w[0] in "qoC" and len(w)>2]; print(f"  words starting q, o or ch as written: {100*len(ek)/n:.0f}% of all; real inside words {100*np.mean([I[w]>0 for w in ek]):.0f}% as written, {100*np.mean([I[w[1:]]>0 for w in ek]):.0f}% without first sign")
