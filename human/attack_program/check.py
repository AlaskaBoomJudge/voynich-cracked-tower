"""Leaks, my own rescoring of the stored texts, which switches do nothing, shared drawers."""
from al import *
def one(a):
    n,r=a; X=parse(Path(f"human/texts/{n}.{r}.txt").read_text(encoding="utf8")); return n,r,[mypts(ruler_of(r),measure(t,info(r)[2],info(r)[3],77+i)) for i,t in enumerate(X)]
if __name__=="__main__":
    for r in MAIN+PR+DEAL:
        L,J,_,kn,lt,lay=info(r); f=lambda X:[[["".join(w) for w in l] for _,l in p["lines"]] for b in X for p in b["pages"]]; g=lambda X:[[["".join(w) for w in l] for _,l in P] for _,Q in X for _,P in Q]
        print(r,"learn file = learning half:",f(L)==g(lt),"| layout words:",set(w for p in g(lay) for l in p for w in l),"| layout shape = judged:",[[len(l) for l in p] for p in f(J)]==[[len(l) for l in p] for p in g(lay)],"| pages in both halves:",len({p["name"] for b in L for p in b["pages"]}&{p["name"] for b in J for p in b["pages"]}),"sheets",len(L),len(J),"judged words",len(T.words_of(J)))
        b=scribe.Scribe(lt); hit=sum(1 for c in b.C if len(c)==2 and c[0]=="^" and c[1]); f1=Fix(lt)
        k=("^","y"); s=b.C[k]; a=f1.C[("prev","y")]; c=f1.C[k]; print("   drawer ^y holds",s.total(),"counts; starts after a word in -y:",a.total(),"; second signs after first y:",c.total(),"| top true second signs",c.most_common(4),"| drawer says",s.most_common(4))
        n1=sum(1 for t in [b.C]+list(b.P.values()) for c in t.values() for v in c.values() if v==1); print("   table",b.size,"seen once",n1)
    with ProcessPoolExecutor(3) as p:
        R=defaultdict(dict)
        for n,r,P in p.map(one,[(n,r) for n in ("both","memory","eyes","none") for r in MAIN]): R[n][r]=np.array(P)
    for n in R: P=np.array([R[n][r] for r in MAIN]); t=tot(P); print("RESCORED",n,round(t.mean(),2),np.round(t.mean(1),1),"text spread",np.round(t.std(1),1),"seed error of mean",round(float((t.std(1)/t.shape[1]**.5).mean()/2),2))
