from a import *; from b import ols
import io,contextlib
def pooled(a,b): r=stats.ttest_ind(a,b); c=r.confidence_interval(); return "%+.1f [%+.1f, %+.1f] p=%.3f"%(np.mean(a)-np.mean(b),c.low,c.high,r.pvalue)
print("\n\n##### D #####\nPOOLED-spread ranges, with and without f54r")
for lim in (1,1.25,1.3,1.4):
    for ex in ((),("f54r",)):
        P=[p for p in pages(lim) if p not in ex]; M=lambda n:[np.mean(v) for v in sheets([p for p in P if G[n](p)]).values()]
        print(f" cut {lim} without {ex}:"," | ".join(f"{a}-{b} {pooled(M(a),M(b))}" for a,b in (("1 plants","2 plants"),("1 plants, quires D-G","2 plants"),("2 plants","2 bathing"),("2 all","3 all"),("1 all","2 all"))))
        X,Y=[list(sheets([p for p in P if G[n](p)]).values()) for n in ("1 plants","2 plants")]; print("     1-2 plants",shuf(X,Y))
        for nm,f in (("label 1 all",G["1 all"]),("label 1 to G",lambda p:H(p)=="1" and I[p]["Q"]<="G")):
            s=sheets([p for p in P if f(p)]); x=np.array([ord(k[0])-64 for k in s])/10; y=np.array([np.mean(v) for v in s.values()]); b,e,_=ols(np.c_[np.ones(len(x)),x],y,None); print(f"     drift {nm} {b[1]:+.1f} [{b[1]-e[1]:+.1f}, {b[1]+e[1]:+.1f}] per 10 quires, rank {stats.spearmanr(x,y)[0]:+.2f} p={stats.spearmanr(x,y)[1]:.3f}")
P=pages(1.25); q=lambda h:[np.mean(v) for v in (lambda d:d.values())((lambda s:{k:[np.mean(s[x]) for x in s if x[0]==k] for k in {x[0] for x in s}})(sheets([p for p in P if H(p)==h])))]
print("quires as units, 1 all - 2 all:",pooled(q("1"),q("2")),len(q("1")),len(q("2")))
print("\nCONJOINT, harder checks (cut 1.25, no f54r). Gap to other sheets of same quire+label minus gap between conjoint leaves; one-sided shuffle inside quire+label")
def conj(P,val,N=5000,partner=None):
    L=defaultdict(list); [L[leaf(p)].append(val(p)) for p in P]; k=list(L); y=np.array([np.mean(L[a]) for a in k]); inf={leaf(p):(S(p),I[p]["Q"]+H(p)) for p in P}; sh=np.array([inf[a][0] for a in k]); qu=np.array([inf[a][1] for a in k]); i,j=np.triu_indices(len(k),1); ok=qu[i]==qu[j]; i,j=i[ok],j[ok]; c=sh[i]==sh[j]
    T=lambda y:(lambda d:d[~c].mean()-d[c].mean())(abs(y[i]-y[j])); o=T(y); n=0
    for _ in range(N):
        z=y.copy()
        for q in set(qu): w=np.where(qu==q)[0]; z[w]=y[g.permutation(w)]
        n+=T(z)>=o-1e-9
    d=abs(y[i]-y[j]); return f"conjoint {d[c].mean():.2f} ({c.sum()}), others {d[~c].mean():.2f}, difference {o:+.2f}, p={(n+1)/(N+1):.4f}"
P=[p for p in pages(1.25) if p!="f54r"]; mx={q:max(int(I[p]["B"]) for p in I if I[p].get("Q")==q) for q in {I[p]["Q"] for p in P}}
mid=lambda p:int(I[p]["B"])==mx[I[p]["Q"]]
for nm,q in (("all",P),("middle sheets left out",[p for p in P if not mid(p)]),("label 1",[p for p in P if H(p)=="1"]),("label 2",[p for p in P if H(p)=="2"]),("label 3",[p for p in P if H(p)=="3"]),("plants only",[p for p in P if K(p)=="H"]),("without quires M and T",[p for p in P if I[p]["Q"] not in "MT"]),("fronts only",[p for p in P if p[-1]=="r"]),("backs only",[p for p in P if p[-1]=="v"]),("f54r put back",P+["f54r"]),("cut 1.0",[p for p in pages(1)])): print(f"  {nm}: {conj(q,ang.get)}")
print("  tilt not taken off:",conj(P,lambda p:ang[p]+R[p]["tilt"]))
print("  same test on contrast:",conj(P,lambda p:R[p]["contrast"])); print("  on line tilt:",conj(P,lambda p:R[p]["tilt"])); print("  on ink width:",conj(P,lambda p:R[p]["width"])); print("  on strokes:",conj(P,lambda p:np.log2(R[p]["n"])))
Z=np.array([[1,R[p]["contrast"],R[p]["tilt"],R[p]["width"],np.log2(R[p]["n"])] for p in P]); y=np.array([ang[p] for p in P]); res=dict(zip(P,y-Z@np.linalg.lstsq(Z,y,rcond=None)[0])); print("  angle after contrast, tilt, width, strokes taken out:",conj(P,res.get))
for lab in ("all",*sorted({I[p]["Q"] for p in P})):
    if lab!="all":
        s=defaultdict(lambda:defaultdict(list)); [s[S(p)+"/"+H(p)][leaf(p)].append(ang[p]) for p in P if I[p]["Q"]==lab]; print("   ",lab,{k:[round(np.mean(x)) for x in v.values()] for k,v in s.items()})
# facing-page neighbours: leaves next to each other in reading order, not conjoint
L=defaultdict(list); [L[int(leaf(p))].append(ang[p]) for p in P]; inf={int(leaf(p)):(S(p),I[p]["Q"]+H(p)) for p in P}
d=[abs(np.mean(L[a])-np.mean(L[a+1])) for a in L if a+1 in L and inf[a][1]==inf[a+1][1] and inf[a][0]!=inf[a+1][0]]; print("  leaves next to each other in the book, not conjoint: mean gap %.1f (%d)"%(np.mean(d),len(d)))
