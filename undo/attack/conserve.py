import sys; sys.path.insert(0,"undo/attack")
from lib import *
print("ARE THE PLAIN WORDS MISSING AT LINE STARTS? share of words by plain start (c) and by d/s/y/t/p + c. If a sign is simply added, plain+signed at line starts should equal plain+signed inside")
for src in("ZL","IT"):
    R=recs(load(src))
    for H in"123":
        for z in("F","S","I"):
            X=[r["w"] for r in R if r["H"]==H and r["z"]==z]; n=len(X); print(f"  {src} scribe {H} {z} "," | ".join(f"{t}: {100*sum(w[0] in c for w in X)/n:4.1f}+{100*sum(w[0] in DF and w[1] in c for w in X)/n:4.1f}={100*sum(w[0] in c or (w[0] in DF and w[1] in c) for w in X)/n:4.1f}" for t,c in(("ch,sh","CS"),("o","o"),("a","a"),("q","q"),("k,tall","kKTPF"),("l,r","lr"))))
