"""Second follow-up, also not in the protocol: with pages in folded order, do the joins between sheets say which end came first? And the leaf arrow, leaf by leaf."""
import sys; sys.path[:0]=["across"]
from run import *
def arrow(t,ns=0):
    """joins last page of a sheet > first page of the next, 105 to 103 minus 103 to 105; bottom-top, words, both; and its share among the 720 sheet orders"""
    ix,Q=mats(t); fst=[ix[s["af"]] for s in SP]; lst=[ix[s["bb"] if "bb" in s else s["bf"]] for s in SP]; o=[]
    for m in(Q[1],Q[2],Q[1]+Q[2]):
        E=m[np.ix_(lst,fst)]; f=lambda p:sum(E[a,b]-E[b,a] for a,b in zip(p,p[1:]))/5; z=np.array([f(p) for p in itertools.permutations(range(6))]); o.append((z[0],(abs(z)>=abs(z[0])-1e-9).mean()))
    return o
def bk(a):
    f,k=a; W=words(f); r=np.random.default_rng(500+k); s=seq(SP,"F",0); return arrow(T(deal(W,s,r.integers(len(W)-need(s)))[0])) if len(W)>need(s)+10 else None
def pl(k):
    r=np.random.default_rng(k); P=text("ZL"); return [arrow(T(plant(P,"F",0,j,r))) for j in(0,1)]
if __name__=="__main__":
    big=[(str(p),k) for p in sorted(Path("data/raw/medieval_books").glob("*.txt")) if p.stat().st_size>80000 for k in range(4)]
    with ProcessPoolExecutor(8) as ex: B=[x for x in ex.map(bk,big) if x]; L=list(ex.map(pl,range(80)))
    nm=["bottom-top","words","both"]; sm=lambda X:{n:"right end %.2f, right and p<=.05 %.2f"%(np.mean([x[i][0]>0 for x in X]),np.mean([x[i][0]>0 and x[i][1]<=.05 for x in X])) for i,n in enumerate(nm)}
    print("books",len(B),sm(B)); print("planted drift inside pages",sm([x[0] for x in L])); print("planted, half in jumps",sm([x[1] for x in L]))
    for e in("ZL","IT"):
        t=T(text(e)); print(e,"plus = 105 first",{n:"%+.2f p %.3f"%x for n,x in zip(nm,arrow(t))}); ix,Q=mats(t)
        for i in(1,2): print("   leaves",nm[i-1],"front>back minus back>front",{SP[s][x][1:-1]:round(float(Q[i][ix[SP[s][x]],ix[SP[s][y]]]-Q[i][ix[SP[s][y]],ix[SP[s][x]]]),1) for s in range(6) for x,y in(("af","ab"),("bf","bb")) if y in SP[s]})
        # other cuts of the page for the leaf arrow
        ns=list(ix); lf=[(ix[s[x]],ix[s[y]]) for s in SP for x,y in(("af","ab"),("bf","bb")) if y in s]; r=np.random.default_rng(3); F=np.array([a for a,_ in lf]); V=np.array([b_ for _,b_ in lf])
        for c in(1/2,1/3,1/4,1/5):
            X=t.part(ns,1-c,1); Y=t.part(ns,0,c); E=cos(X-X.mean(0),Y-Y.mean(0)); g=lambda v:(E[F,v]-E[v,F]).mean(); z=np.array([g(r.permutation(V)) for _ in range(5000)]); print(f"   last and first {c:.2f} of the page: arrow {g(V):+.3f}, swapped backs {z.mean():+.3f}, two-sided p {(1+(abs(z-z.mean())>=abs(g(V)-z.mean())).sum())/5001:.4f}")
