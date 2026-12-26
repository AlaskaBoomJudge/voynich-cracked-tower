"""If the two halves agree completely, how often is the found order the true one? Books and copied text; bathing, stars and plants B shapes."""
from books import *
def one(a):
    x=go(a); return None if x is None else (x[0],x[1],x[2]["threes","path"])
if __name__=="__main__":
    ns=["copied text (Timm)"]+sorted(p.stem for p in Path("data/raw/medieval_books").glob("*.txt") if p.stat().st_size>150000); gs=["bathing, scribe 2","stars, scribe 3","plants B, scribe 2"]
    with ProcessPoolExecutor(3) as p: R=[x for x in p.map(one,[(n,g,k) for n in ns for g in gs for k in range(100,112 if n[:4]!="copi" else 112)],chunksize=3) if x]
    for g in gs:
        for lab,f in(("books",lambda n:n[:4]!="copi"),("copied text",lambda n:n[:4]=="copi")):
            q=[x[2] for x in R if x[1]==g and f(x[0])]; a=[x for x in q if x[2]>.999]
            print(f"{g:20s}{lab:12s} n {len(q)}: true order exactly found {np.mean([x[0]>.999 for x in q]):.2f}; halves agree fully in {len(a)/len(q):.2f}; then exactly right {np.mean([x[0]>.999 for x in a]) if a else float('nan'):.2f}, true neighbors {np.mean([x[1] for x in a]) if a else float('nan'):.2f}")
