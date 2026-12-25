from ring import *
from half import Half
from multiprocessing import Pool
MK=json.load(open("marks.json")) if os.path.exists("marks.json") else {}
def G_(w,n): return Half(w) if n=="23Bh" else Group(w,n)
def med(CA,CB,Z,sheets,cen,k=5):
    O=[score(CA,CB,Z,sheets,np.random.default_rng(100+i),cen=cen) for i in range(k)]
    f=lambda x:{q:round(float(np.median([o[x][q]-o[x]["cloud"] for o in O])),1) for q in O[0][x]}
    return dict(ring=[round(o["ring"],1) for o in O],states=[round(o["states"],1) for o in O],K=[o["K"] for o in O],R=f("R"),S=f("S"))
def geometry(G,CA,CB,Z,sheets,quires,rng,cen):
    y,V,m=prep(CA,CB,Z,6,cen); N=(CA+CB).sum(1); a=CA@Z/np.maximum(CA.sum(1),1)[:,None]@V; b=CB@Z/np.maximum(CB.sum(1),1)[:,None]@V
    if cen is None: a-=a.mean(0); b-=b.mean(0)
    else:
        for c in set(cen): I=np.array(cen)==c; a[I]-=a[I].mean(0); b[I]-=b[I].mean(0)
    self=(a*b).sum(1).mean(); q=np.array(quires); s=np.array(sheets); tw=[];ne=[];far=[]
    for i in range(len(a)):
        f=np.flatnonzero(q!=q[i])
        if len(f): j=f[((a[f]-a[i])**2).sum(1).argmin()]; tw.append(b[i]@b[j]); far.append((b[f]@b[i]).mean())
        c=np.flatnonzero((s==s[i])&(np.arange(len(a))!=i)); ne+=list(b[c]@b[i])
    S=(a.T@b+b.T@a)/2/len(a); e=np.linalg.eigvalsh(S)[::-1]
    # order of family peaks in the two halves of the sheets, same plane
    def ph(I): L=(CA+CB)[I]; F=L@G.G/L.sum(1)[:,None]; Y=L@Z/L.sum(1)[:,None]@V[:,:2]; F=F-F.mean(0); Y=(Y-Y.mean(0)); Y=Y/Y.std(0); c=F.T@Y/len(Y); return np.arctan2(c[:,1],c[:,0]),np.hypot(*c.T)
    u=sorted(set(sheets)); r=[]
    for _ in range(20):
        h=set(rng.permutation(u)[:len(u)//2]); I=np.array([x in h for x in sheets]); p1,w1=ph(I); p2,w2=ph(~I); w=w1*w2; r.append((w*np.cos(p1-p2)).sum()/w.sum())
    return dict(twin=round(np.mean(tw)/self,2),same_sheet=round(np.mean(ne)/self,2),other_quire=round(np.mean(far)/self,2),opposition=round((e[0]-e[1])/(e[0]+e[1]),2),spectrum=[round(x/e[e>0].sum(),2) for x in e],order_agree=round(float(np.mean(r)),2))
def cloud(G,rng):   # fake with the group's own spread in every direction, no shape
    a=G.CA@G.Z/np.maximum(G.CA.sum(1),1)[:,None]; b=G.CB@G.Z/np.maximum(G.CB.sum(1),1)[:,None]; m=np.zeros_like(a)
    if G.cen is not None:
        for c in set(G.cen): I=np.array(G.cen)==c; m[I]=(a[I].mean(0)+b[I].mean(0))/2
    else: m[:]=(a.mean(0)+b.mean(0))/2
    S=((a-m).T@(b-m)); S=(S+S.T)/2/G.n; e,U=np.linalg.eigh(S); e=np.clip(e,0,None); e*=np.trace(S)/e.sum(); u=rng.standard_normal((G.n,len(e)))*np.sqrt(e)@U.T
    return G.draw((u+m)@G.Z.T,rng)
def job(t):
    kind,w,n,i=t; G=G_(w,n); r=np.random.default_rng(i); q=[p["q"] for p in G.P]
    if kind=="real":
        cen2=[p["sty"]+p["kind"]+p["h"] for p in G.P]
        return t,dict(main=med(G.CA,G.CB,G.Z,G.sheets,G.cen),geo=geometry(G,G.CA,G.CB,G.Z,G.sheets,q,r,G.cen),nokind=med(G.CA,G.CB,G.Z,G.sheets,cen2,3))
    if kind=="cloud": a,b=cloud(G,r); return t,dict(geo=geometry(G,a,b,G.Z,G.sheets,q,r,G.cen))
    if kind.startswith("geo_"):
        a,b=G.make(*{"geo_wheel":("wheel",r,.7,12),"geo_unrel":("unrelated",r,.7,7),"geo_page":("pagewise",r),"geo_drift":("drift",r)}[kind]); return t,dict(geo=geometry(G,a,b,G.Z,G.sheets,q,r,G.cen))
    if kind.startswith("inj"):   # wheel put into the real pages
        s,K,un=kind[3:].split("_"); s=float(s); K=int(K); var=G.T*s/(1-s); st=r.integers(0,K,G.n)
        if un=="u": u=r.standard_normal((K,8))[st]; Y=G.dirs(8,r)
        else: S=sorted({c for x in G.V for c in x}); ph=dict(zip(S,r.uniform(0,2*np.pi,len(S)))); Y=np.array([[sum(np.cos(ph[c]) for c in x),sum(np.sin(ph[c]) for c in x)] for x in G.V]); Y-=G.base@Y; e,Q=np.linalg.eigh((Y*G.base[:,None]).T@Y); Y=Y@Q/np.sqrt(e); an=2*np.pi*st/K; u=np.c_[np.cos(an),np.sin(an)]
        u=u-u.mean(0); u/=np.sqrt((u**2).sum(1).mean()); H=np.sqrt(var)*u@Y.T; p=(G.CA+G.CB)*np.exp(np.clip(H,-6,6)); p=(p/p.sum(1,keepdims=True)).astype(float); p/=p.sum(1,keepdims=True)
        a=np.array([r.multinomial(x,y) for x,y in zip(G.NA,p)],np.float32); b=np.array([r.multinomial(x,y) for x,y in zip(G.NB,p)],np.float32); o=score(a,b,G.Z,G.sheets,r,cen=G.cen); return t,dict(ring=o["ring"],states=o["states"],K=o["K"])
if __name__=="__main__":
    what=sys.argv[1]; NM=["1A","2B","3B","23B","23Bh","all"]
    if what=="real": T=[("real",w,n,0) for n in NM for w in SRC]
    elif what=="geo": T=[(k,"ZL",n,i) for n in NM for k in("cloud","geo_wheel","geo_unrel","geo_page","geo_drift") for i in range(30)]
    elif what=="inj": T=[(f"inj{s}_{K}_{u}","ZL",n,i) for n in("1A","23B","all") for s in(.3,.5,.7) for K,u in((12,"w"),(7,"u")) for i in range(6 if n!="all" else 4)]
    with Pool(3) as p,open(f"voynich_{what}.jsonl","w",encoding="utf8") as f:
        for t,o in p.imap(job,T): f.write(json.dumps([t,o])+"\n"); f.flush(); what=="real" and print(t,json.dumps(o),flush=True)
