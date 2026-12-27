"""Star section: the arrow with own measure and every variant. Order of columns everywhere: front top, front foot, back top, back foot."""
import csv,itertools,re,json,sys; import numpy as np; from collections import defaultdict
AS=[(105,114),(104,115),(106,113),(107,112),(108,111),(103,116)]; LV=[103,104,105,106,107,108,111,112,113,114,115]; SH={l:i for i,s in enumerate(AS) for l in s}
sd=lambda r:{**{k:r[k] for k in("page","line","word")},**{k:float(r[k]) for k in("x","y","dark","red","width","skin","skinr","core")}}
def words(f):
    D=defaultdict(list); [D[r["page"]].append(sd(r)) for r in csv.DictReader(open(f"across/attack_ink/words_{f}.csv",encoding="utf8"))]
    for p in D:
        n=0; pl=None; L=sorted({int(r["line"]) for r in D[p]}); ends={l:max(r["x"] for r in D[p] if int(r["line"])==l) for l in L}; full=np.quantile(list(ends.values()),.7); q=None
        for r in D[p]: r["L"]=int(r["line"])
        firsts={l for i,l in enumerate(L) if i==0 or ends[L[i-1]]<full-90}   # line after a short line = paragraph start
        for l in L:
            w=[r for r in D[p] if r["L"]==l]
            for j,r in enumerate(w): r["first"]=l in firsts; r["pos"]=j/max(len(w)-1,1); r["j0"]=j==0
    return D
H=words("half"); O=words("old")
def star():
    D=defaultdict(list)
    for r in csv.DictReader(open("starink/measure.csv")):
        if r["kind"]=="word": D[r["page"]].append(dict(page=r["page"],L=int(r["line"]),x=float(r["x"]),y=float(r["y"]),dark=float(r["dark"]),skin=np.log(float(r["skin"]))))
    return D
F=star()
def ends(w,cut):
    y=np.array([r["y"] for r in w])
    if isinstance(cut,float): a,b=np.quantile(y,[cut,1-cut]); return y<=a,y>=b
    # lines counted from the page's top and foot; lines are slanted, so by line number
    L=np.array([r["L"] for r in w]); u=sorted(set(L)); return np.isin(L,u[:cut]),np.isin(L,u[-cut:])
def table(D,m="dark",cut=.25,keep=None,leaves=LV,agg=np.median):
    X=[]
    for l in leaves:
        v=[]
        for s in "rv":
            w=[r for r in D[f"f{l}{s}"] if keep is None or keep(r)]; t,f=ends(w,cut); k=np.array([r[m] for r in w]); v+=[agg(k[t]),agg(k[f])]
        X.append(v)
    return np.array(X)
def cen(X,g=None):
    X=X.astype(float).copy(); g=np.zeros(len(X)) if g is None else np.asarray(g)
    for u in set(g): X[g==u]-=X[g==u].mean(0)
    return X
def flips(d,grp):
    U=sorted(set(grp)); s=np.array([d[[g==u for g in grp]].sum() for u in U]); o=abs(s.sum()); T=np.array(list(itertools.product((1,-1),repeat=len(U))))@s; return float(np.mean(abs(T)>=o-1e-9))
N=[0]
def arrow(X,leaves=LV,g=None,tag="",show=True):
    N[0]+=1; x=cen(X,g); x=x/x.std(0); fw,bw=x[:,1]*x[:,2],x[:,3]*x[:,0]; d=fw-bw; sh=[SH[l] for l in leaves]; c=x.T@x/len(x); p1,p2=flips(d,list(leaves)),flips(d,sh)
    # same thing with plain gaps in ink, no scaling
    z=cen(X,g); e=abs(z[:,3]-z[:,0])-abs(z[:,1]-z[:,2])
    if show: print(f"{tag:46s} n {len(x):2d} | carry on {c[1,2]:+.2f} wrong way {c[3,0]:+.2f} arrow {d.mean():+.2f} p leaf {p1:.3f} sheet {p2:.3f} | foot-foot {c[1,3]:+.2f} top-top {c[0,2]:+.2f} own page {c[0,1]:+.2f} {c[2,3]:+.2f} | gaps smaller {int((e>0).sum())}/{len(e)} p {flips(e,list(leaves)):.3f}")
    return c,d
if __name__=="__main__":
    ex=lambda *q:[l for l in LV if l not in q]
    print("PAGE VALUES own measure, quarters"); X=table(H); [print(l,"abcdef"[SH[l]],np.round(v,2)) for l,v in zip(LV,X)]
    print("\n(a) measures")
    for t,D in(("own, 2014",H),("own, 2004 photos",O),("starink full size",F)): arrow(table(D),tag=t+" dark")
    for m in("red","width"): arrow(table(H,m),tag="own, 2014 "+m)
    arrow(table(O,"width"),tag="own, 2004 width"); W=lambda D:arrow(np.array(table(D,"dark")+table(D,"width")),tag="dark x width (total ink)"); W(H)
    print("\n(e) without the ink-switch pages")
    for t,D in(("own 2014",H),("own 2004",O),("starink",F)):
        for q in((104,),(115,),(104,115),(104,105,115)): arrow(table(D,leaves=ex(*q)),ex(*q),tag=f"{t} minus {q}")
    arrow(table(H,"width",leaves=ex(104,115)),ex(104,115),tag="width minus (104, 115)")
    print("\nleave one out, own 2014"); [arrow(table(H,leaves=ex(q)),ex(q),tag=f"minus {q}") for q in LV]
    print("\n(d) sizes")
    for c in(.12,.2,1/3,.5,3,5,8): 
        arrow(table(H,cut=c),tag=f"all, cut {c}"); arrow(table(H,cut=c,leaves=ex(104,115)),ex(104,115),tag=f"  minus 104 115, cut {c}")
    arrow(table(H,agg=np.mean),tag="mean instead of median")
    print("\n(b) skin, light, sides")
    side={int(r["leaf"]):r["rougher"][-1] for r in csv.DictReader(open("sheet_survey/sides/leaves.csv"))}
    def adj(D,cols,sm=False):
        """take word-level effects out with page means kept: slopes from inside pages only"""
        R=[r for p in D if p!="x" for r in D[p]]; P=[r["page"] for r in R]; A=np.array([cols(r) for r in R],float); y=np.array([r["dark"] for r in R]); ix=defaultdict(list); [ix[p].append(i) for i,p in enumerate(P)]; A2,y2=A.copy(),y.copy()
        for i in ix.values(): A2[i]-=A2[i].mean(0); y2[i]-=y2[i].mean()
        b=np.linalg.lstsq(A2,y2,rcond=None)[0]; e=y-(A-A.mean(0))@b; E=defaultdict(list)
        for r,v in zip(R,e): E[r["page"]].append({**r,"dark":v})
        return E,b
    E1,b=adj(H,lambda r:[r["skin"],r["skinr"]]); print("skin slopes",b.round(2)); arrow(table(E1),tag="local skin out (inside-page slope)")
    E2,b=adj(H,lambda r:[r["skin"],r["skinr"],r["x"]/1400,r["y"]/2000,(r["x"]/1400)**2,(r["y"]/2000)**2,r["x"]*r["y"]/2.8e6]); arrow(table(E2),tag="skin + common shading over the page out")
    arrow(table(H,"core"),tag="raw ink core, no skin division"); arrow(table(H,"skin"),tag="skin brightness itself"); 
    def res(X,Z):
        Y=X.copy(); 
        for j in range(4): a=np.c_[np.ones(len(X)),Z[:,j]]; Y[:,j]=X[:,j]-a@np.linalg.lstsq(a,X[:,j],rcond=None)[0]
        return Y
    arrow(res(table(H),table(H,"skin")),tag="page-end skin regressed out")
    arrow(table(H),g=[side[l] for l in LV],tag="hair/flesh centered"); arrow(table(H,leaves=ex(104,115)),ex(104,115),g=[side[l] for l in ex(104,115)],tag="hair/flesh centered, minus 104 115")
    print("\n(d) letters")
    T="ktpf"; feat=lambda r:[*[r["word"].count(c) for c in "ktpfedaoiyqlrsnm"],r["word"].count("sh"),r["word"].count("ch"),len(r["word"]),r["pos"],r["j0"],r["first"],r["skin"]]
    E3,b=adj(H,feat); arrow(table(E3),tag="letters, line place, first line, skin out"); arrow(table(E3,leaves=ex(104,115)),ex(104,115),tag="  minus 104 115")
    arrow(table(H,keep=lambda r:not r["first"]),tag="no paragraph-first lines"); arrow(table(H,keep=lambda r:not set(r["word"])&set(T)),tag="no tall signs"); arrow(table(H,keep=lambda r:not set(r["word"])&set("pf")),tag="no p f"); arrow(table(H,keep=lambda r:r["L"]>2),tag="without the page's first two lines")
    arrow(table(H,keep=lambda r:r["x"]<700),tag="left half only"); arrow(table(H,keep=lambda r:r["x"]>=700),tag="right half only")
    print("\nvariants of the arrow",N[0])
    # what a plain picture without direction would give
    print("\n(b) is it a carry-on or unequal steadiness? pairs of page ends, product of links (one common factor makes all three equal; a chain F-top F-foot B-top B-foot makes the first largest)")
    for t,D,l in(("all 11",H,LV),("minus 104 115",H,ex(104,115)),("2004 all",O,LV)):
        c,_=arrow(table(D,leaves=l),l,show=False); print(f"  {t}: chain {c[0,1]*c[2,3]:+.2f} place {c[0,2]*c[1,3]:+.2f} crossed {c[1,2]*c[0,3]:+.2f}   spread of ends",table(D,leaves=l).std(0).round(3)); print(c.round(2))
