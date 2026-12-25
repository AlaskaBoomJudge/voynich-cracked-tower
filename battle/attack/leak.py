"""Does any contestant see the judged words? Give it the same layout filled with dummy words, same seed, and compare."""
from lib import *
if __name__=="__main__":
    print("shared sheet keys, learn/judge:",{r:len({str(b["key"]) for b in halves(*ROUNDS[r])[0]}&{str(b["key"]) for b in halves(*ROUNDS[r])[1]}) for r in ROUNDS})
    P=lambda t:[p["name"] for b in t for p in b["pages"]]; print("shared pages:",{r:len(set(P(halves(*ROUNDS[r])[0]))&set(P(halves(*ROUNDS[r])[1]))) for r in ROUNDS})
    H0=ring.halves
    def dummy(g,q):
        a,b=H0(g,q); return a,[dict(key=s["key"],pages=[dict(name=p["name"],lines=[(ps,[("x",)]*len(l)) for ps,l in p["lines"]]) for p in s["pages"]]) for s in b]
    for r in ("A1","B2"):
        g,q=ROUNDS[r]; learn,_=halves(g,q); ring.SET[r]=dict(markelov=ring.settings(r),tune=((.03,.2,12),.5))
        for n in C1:
            import subprocess
            ring.halves=H0; a=make1(n,r,77); a2=make1(n,r,77); ring.halves=dummy; b=make1(n,r,77); ring.halves=H0
            wa,wa2,wb=T.words_of(a),T.words_of(a2),T.words_of(b); print(r,f"{n:36s} words {len(wa)}; same again: {wa==wa2}; same with dummy pages: {wa==wb}",flush=True)
