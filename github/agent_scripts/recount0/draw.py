"""I663 + A35: words opening the text after a drawing"""
import random, collections
from base import *
rng=random.Random(9)
bare=lambda w: w[0] in "kt"
dys=lambda w: w[0] in "dy" or (w[0]=="s" and not w.startswith("sh"))
F={"bare k/t":bare,"d/y/s":dys,"q":lambda w:w[0]=="q","o":lambda w:w[0]=="o","ends m":lambda w:w[-1]=="m","p/f":lambda w:w[0] in "pf"}
def pos(L):
    P=collections.defaultdict(list)
    for l in L:
        for i,s in enumerate(l["segs"]):
            for j,w in enumerate(s):
                if not w: continue
                P["line start" if i==j==0 else "after drawing" if j==0 else "before drawing" if j==len(s)-1 and i<len(l["segs"])-1 else "line end" if j==len(s)-1 else "inner"].append((l,w))
    return P
for n in VF:
    A=[l for l in paras(n)]; L=[l for l in A if len(l["segs"])>1]
    for nm,X in (("interrupted lines",L),("interrupted, hand 1",[l for l in L if l.get("H")=="1"]),("interrupted, hand 2",[l for l in L if l.get("H")=="2"]),("interrupted, hand 3",[l for l in L if l.get("H")=="3"]),("whole lines, herbal hand 1",[l for l in A if len(l["segs"])==1 and l.get("H")=="1"])):
        P=pos(X); print(n,nm,len(X))
        for p in ("line start","after drawing","inner","before drawing","line end"):
            if P[p]: print(f"   {p:15s} {len(P[p]):5d}  "+"  ".join(f"{k} {sum(f(w) for _,w in P[p])} ({100*sum(f(w) for _,w in P[p])/len(P[p]):.1f}%)" for k,f in F.items()))
        q=lambda p:(sum(bool(re.match(r"qo[kt]",w)) for _,w in P[p]),sum(bool(re.match(r"q?o[kt]",w)) for _,w in P[p])); print("   q share in (q)ok/(q)ot",{p:q(p) for p in P})
    # permutation: keep line start word, deal the others among other places of the same line
    for k in ("bare k/t","d/y/s","q"):
        f=F[k]; S=[]
        for l in L:
            fl=[w for s in l["segs"] for w in s]; idx=[];c=0
            for i,s in enumerate(l["segs"]):
                if i: idx.append(c)
                c+=len(s)
            S.append((fl,idx))
        def cnt(sh):
            t=0
            for fl,idx in S:
                r=fl[1:]
                if sh: rng.shuffle(r)
                t+=sum(1 for i in idx if r[i-1] and f(r[i-1]))
            return t
        o=cnt(False); N=[cnt(True) for _ in range(1000)]; m=sum(N)/1000; sd=(sum((x-m)**2 for x in N)/999)**.5
        print(f"{n} {k}: after drawing {o}, dealt in line {m:.1f} +- {sd:.1f}, z {(o-m)/sd:+.1f}, min {min(N)} max {max(N)}")
    # is it simply uncommon words? k/t types at the after-drawing place: what replaces them
    P=pos(L); print("  gallows anywhere-in-first-2 after drawing v inner:",[round(100*sum(bool(re.match(r"^.?[kt]",units(w))) for _,w in P[p])/len(P[p]),1) for p in ("line start","after drawing","inner")])
    print("  top openers after drawing",collections.Counter(units(w)[:2] for _,w in P["after drawing"]).most_common(12)); print("  top openers line start",collections.Counter(units(w)[:2] for _,w in P["line start"]).most_common(12)); print("  top inner",collections.Counter(units(w)[:2] for _,w in P["inner"]).most_common(12))
    print("  y+k/t opener: ",{p:round(100*sum(bool(re.match("^y[kt]",w)) for _,w in P[p])/len(P[p]),1) for p in P})
