"""Copying meter on 12 texts; shorten keeps shape and nothing else than the four merges; gen_e features against its learning sheets (own checks of the author)."""
import kit,ring; from gen_e_side import *; import syllable as SY
rd=lambda p:kit.parse(Path(p).read_text(encoding="utf8"))
if __name__=="__main__":
    for r in ("A1","A2","B1","B2"):
        L=rd(B/f"give/{r}.learn.txt")[0]
        for n in ("syllable_as_published","syllable_refitted"):
            c=[ring.copied(t,L) for t in rd(OUT/f"{n}.{r}.txt")[:12]]; print(n,r,"known %.0f runs %.2f slack %.2f"%tuple(sum(x[i] for x in c)/12 for i in (0,1,3)),flush=True)
    for r in ("B1","B2"):
        for f in (B/f"give/{r}.learn.txt",OUT/f"syllable_refitted.{r}.txt"):
            a=rd(f); b=kit.parse(short_text(f.read_text(encoding="utf8"))); sh=lambda T:[[(k["key"],p["name"],[(x,len(l)) for x,l in p["lines"]]) for k in t for p in k["pages"]] for t in T]; W=lambda T:{"".join(w) for t in T for l in kit.T.lines_of(t) for w in l}
            print("shorten",f.name,"shape kept",sh(a)==sh(b),"| different words",len(W(a)),"->",len(W(b)),"| letters t f left outside rare signs:",sum(any(c in RARE.sub("",w) for c in "tf") for w in W(b)))
        T=learn(r,Code()); print(r,"learning  ",{k:round(v,3) for k,v in yard(T).items()})
        for k in ("best","refit"):
            _,X,_=texts(k,r,range(9000,9012)); Y=[yard(x) for x in X]; print(r,NAME[k],{q:round(sum(y[q] for y in Y)/12,3) for q in Y[0]})
