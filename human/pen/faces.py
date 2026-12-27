"""A folded sheet has four pages: left leaf front/back (1r,1v), right leaf front/back (2r,2v). Lying flat, one face holds 1r and 2v, the other 1v and 2r.
Compare: same face; same leaf (two sides); neither (1r-2r, 1v-2v). Baseline: other sheets of the same quire and label, matched for the kind of page pair."""
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open("human/pen/sheets.py",encoding="utf8").read())
def build(val,lim=1.25,keep=lambda p:True):
    X={}
    for p in F:
        if not re.match(r"^f\d+[rv]$",p) or p not in I or not F[p].get("text") or F[p]["text"][1]<lim or not I[p].get("B") or not keep(p): continue
        m=sorted(mid[S(p)])
        if len(m)!=2: continue
        X[S(p)+(I[p]["H"],),("1" if fo(p)==m[0] else "2")+p[-1]]=val(p)
    return X
KIND={"same face":[("1r","2v"),("1v","2r")],"same leaf, two sides":[("1r","1v"),("2r","2v")],"neither":[("1r","2r"),("1v","2v")]}
def table(tag,val,lim=1.25,circ=True,keep=lambda p:True):
    X=build(val,lim,keep); sh=sorted({k[0] for k in X}); d=(lambda a,b:abs(gap(a,b))) if circ else (lambda a,b:abs(a-b)); print(f"\n{tag}: {len(X)} pages, {len(sh)} sheets")
    def per(k):
        o={}
        for n,ps in KIND.items(): v=[d(X[k,a],X[k,b]) for a,b in ps if (k,a) in X and (k,b) in X]; o[n]=v
        return o
    A={k:per(k) for k in sh}; base={n:[d(X[k,a],X[l,b]) for k in sh for l in sh if k!=l and (k[0],k[2])==(l[0],l[2]) for a,b in ps if (k,a) in X and (l,b) in X] for n,ps in KIND.items()}
    B=[[sh[i] for i in g.integers(0,len(sh),len(sh))] for _ in range(2000)]; m=lambda ks,n:np.mean(sum((A[k][n] for k in ks),[]))
    for n in KIND: v=[m(b,n) for b in B]; print(f"   {n:22s} {m(sh,n):.2f} [{np.percentile(v,2.5):.2f}, {np.percentile(v,97.5):.2f}]  ({len(sum((A[k][n] for k in sh),[]))} pairs)   other sheets {np.mean(base[n]):.2f}")
    for a,b in (("same leaf, two sides","same face"),("neither","same face")): v=[m(x,a)-m(x,b) for x in B]; print(f"   {a} minus same face {m(sh,a)-m(sh,b):+.2f} [{np.percentile(v,2.5):+.2f}, {np.percentile(v,97.5):+.2f}]")
    full=[k for k in sh if all((k,q) in X for q in ("1r","1v","2r","2v"))]
    w=lambda k,s:sum(d(X[k,a],X[k,b]) for a,b in KIND[s]); t=sum(w(k,"same face") for k in full); z=[sum(w(k,s) for k,s in zip(full,g.choice(list(KIND),len(full)))) for _ in range(5000)]; print(f"   {len(full)} complete sheets: which pairing is closest:",{n:sum(min(KIND,key=lambda s:w(k,s))==n for k in full) for n in KIND},f"; chance of same-face total this small if pairing did not matter {np.mean(np.array(z)<=t):.4f}")
if __name__=="__main__":
    table("ANGLE",a); table("ANGLE, before line tilt off",lambda p:F[p]["raw"][0])
    table("ANGLE, without middle sheets",a,keep=lambda p:not inner(p))
    for h in "123": table("ANGLE label "+h,a,keep=lambda p:I[p]["H"]==h)
    table("ink darkness",lambda p:F[p]["dk"],1.0,False); table("thick against thin (log)",lambda p:np.log(F[p]["text"][1]),1.0,False); table("line tilt",lambda p:F[p]["lt"],1.0,False)
