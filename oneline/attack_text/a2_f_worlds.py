"""Simulated books, inside-group spread tuned so the total equals the book. (a) two clusters; (f) other worlds."""
from base import *
g=np.random.default_rng(8)
for src in ("ZL","IT"):
    U,V,raw=build(src); X=sq([u["c"] for u in U]); G=np.array([u["g"] for u in U]); lab=np.array([u["L"] for u in U]); n=len(U); two=np.array([len(u["cl"])==2 and min(c.sum() for c in u["cl"])>120 for u in U]); fo=np.array([u["fol"][0] for u in U],float)
    NL=[[int(c.sum()) for c in u["cl"]] for u in U]
    def stats(CL):
        X=sq([sum(c) for c in CL]); W=X-X.mean(0); a,s,vt=np.linalg.svd(W,full_matrices=False); A=G=="1A-plants"; B=G=="2B-bathing"; p=np.zeros(n); q=np.full((n,2),np.nan)
        for i in range(n):
            m=np.arange(n)!=i; a0=X[A&m].mean(0); d=X[B&m].mean(0)-a0; p[i]=(X[i]-a0)@d/(d@d)
            if two[i]: q[i]=[(sq(c)-a0)@d/(d@d) for c in CL[i]]
        x=[];y=[];o=[];f=[]
        for h in set(G):
            j=np.where((G==h)&two)[0]
            if len(j)>2: x+=list(q[j,0]-q[j,0].mean()); y+=list(q[j,1]-q[j,1].mean())
            j=np.where(G==h)[0]
            if len(j)>2: o+=list(p[j]-p[j].mean()); f+=list(fo[j]-fo[j].mean())
        R=X.copy()
        for h in "AB": R[lab==h]-=R[lab==h].mean(0)
        s1=[np.linalg.svd(R[lab==h],full_matrices=False)[2][0] for h in "AB"]
        z=np.sort(p); sh=s**2/sum(s**2); return dict(share1=sh[0],share2=sh[1],blind=abs(r2(W@vt[0],p)),middle=((p>.15)&(p<.55)).sum(),gap=np.diff(z).max(),leafr=r2(x,y),pageorder=r2(o,f),cosAB=abs(s1[0]@s1[1]))
    def draw(m): # m: n x 2 x V square-root profiles
        return [[g.multinomial(NL[i][k],(lambda p:p/p.sum())(np.maximum(m[i],0)**2)) for k in range(len(NL[i]))] for i in range(n)]
    ob=stats([u["cl"] for u in U]); within=lambda X,key:sum(((X[key==h]-X[key==h].mean(0))**2).sum() for h in set(key))
    tA=X[lab=="A"].mean(0); tB=X[lab=="B"].mean(0); ln=unit(tB-tA); cen={h:X[G==h].mean(0) for h in set(G)}
    def noise(key,perp=False):
        E=np.zeros_like(X)
        for h in set(key):
            j=key==h; Y=X[j]-X[j].mean(0); E[j]=g.normal(size=(j.sum(),j.sum()))@Y/np.sqrt(j.sum())
        return E-np.outer(E@ln,ln) if perp else E
    A0=X[G=="1A-plants"].mean(0); B0=X[G=="2B-bathing"].mean(0); L0=B0-A0; place=(X-A0)@L0/(L0@L0)
    base2=np.array([tA if l=="A" else tB for l in lab]); baseG=np.array([cen[h] for h in G])
    def off():  # spread off the line, all sheets, resampled
        Y=X-A0-np.outer(place,L0); return g.normal(size=(n,n))@(Y-Y.mean(0))/np.sqrt(n)
    def drift(key,perp): # each style drifts slowly along its OWN random direction taken from its own spread, over page order
        E=np.zeros_like(X)
        for h in "AB":
            j=np.where(lab==h)[0]; Y=X[j]-X[j].mean(0); d=unit(g.normal(size=len(j))@Y); 
            if perp: d=unit(d-(d@ln)*ln)
            t=np.argsort(np.argsort(fo[j]))/(len(j)-1)-.5; E[j]=np.outer(t,d)*np.sqrt((Y**2).sum()/len(j)*.2*12)+.8*g.normal(size=(len(j),len(j)))@Y/np.sqrt(len(j))
        return E
    # name: (mean part, spread maker, target total inside-group spread key)
    WD={"two clusters, spread off the line only":(lambda:base2,lambda:noise(lab,True),lab),
        "two clusters, spread as measured":(lambda:base2,lambda:noise(lab),lab),
        "topics: picture x style means, no time":(lambda:baseG,lambda:noise(G),G),
        "topics, spread off the line only":(lambda:baseG,lambda:noise(G,True),G),
        "two books, each drifts its own way":(lambda:base2,lambda:drift(lab,False),lab),
        "one steady drift, evenly spread places":(lambda:A0+np.outer(g.permutation(np.linspace(-.05,1,n)),L0),off,None),
        "one drift, places as in the book":(lambda:A0+np.outer(place,L0),off,None)}
    print("=====",src); K=list(ob); print(f"{'':42s}"+"".join(f"{k:>20s}" for k in K)); print(f"{'BOOK':42s}"+"".join(f"{ob[k]:20.2f}" for k in K))
    one=np.array(["x"]*n); tot=((X-X.mean(0))**2).sum()
    for nme,(m,e,key) in WD.items():
        # tune the size of the spread
        lo,hi=0,1.5; tar=within(X,key) if key is not None else tot
        for _ in range(9):
            f=(lo+hi)/2; v=np.mean([within(sq([sum(c) for c in draw(m()+f*e())]),key if key is not None else one) for _ in range(4)]); lo,hi=(f,hi) if v<tar else (lo,f)
        o=[stats(draw(m()+f*e())) for _ in range(150)]
        print(f"{nme:36s} x{f:.2f} "+"".join(f"{np.median([z[k] for z in o]):8.2f}[{np.quantile([z[k] for z in o],.05):.2f},{np.quantile([z[k] for z in o],.95):.2f}]" for k in K),flush=True)
