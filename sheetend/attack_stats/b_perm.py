"""likeness table, page test, exact pairing tests, leave one out"""
from data import *
def prep(P,equal=False,logit=False):
    """group -> leaves sorted by folio: (sheet, R, n)"""
    D={}
    for g in dict.fromkeys(p["g"] for p in P):
        Q=[p for p in P if p["g"]==g]; m=sum(p["y"] for p in Q)/sum(p["n"] for p in Q)
        if logit:
            for p in Q: p["r"]=math.log((p["y"]+.5)/(p["n"]-p["y"]+.5)); p["w"]=1.
            mm=np.mean([p["r"] for p in Q])
            for p in Q: p["r"]-=mm
        elif equal:
            mm=np.mean([p["y"]/p["n"] for p in Q if p["n"]>=1])
            for p in Q: p["r"]=(p["y"]/p["n"]-mm)/(mm*(1-mm))**.5; p["w"]=1.
        else:
            for p in Q: p["r"]=(p["y"]-p["n"]*m)/(m*(1-m))**.5; p["w"]=float(p["n"])
        D[g]=Q
    return D
def tab(D):
    N=Counter();W=Counter()
    for g,Q in D.items():
        m=sum(p["y"] for p in Q)/sum(p["n"] for p in Q); s=(m*(1-m))**.5
        for i,p in enumerate(Q):
            r=(p["L"][:,0]-m*p["L"][:,1])/s; n=p["L"][:,1]
            N["page"]+=(r.sum()**2-(r*r).sum())/2; W["page"]+=(n.sum()**2-(n*n).sum())/2
            for q in Q[:i]:
                k="leaf" if q["f"]==p["f"] else "sheet" if q["s"]==p["s"] else "far"; N[k]+=p["r"]*q["r"]; W[k]+=p["w"]*q["w"]
    z=N["far"]/W["far"]; return {k:N[k]/W[k]-z for k in("page","leaf","sheet")}
def matchings(u):
    if not u: yield []; return
    a=u[0]
    for b in u[1:]:
        for r in matchings([x for x in u[1:] if x!=b]): yield [(a,b)]+r
def leaves(Q):
    F=sorted({p["f"] for p in Q}); return F,np.array([sum(p["r"] for p in Q if p["f"]==f) for f in F]),np.array([sum(p["w"] for p in Q if p["f"]==f) for f in F]),[next(p["s"] for p in Q if p["f"]==f) for f in F]
def allpair(Q,lowhigh=False):
    """every way to pair: (num, den); first item = the real one"""
    F,R,n,s=leaves(Q); A=R[:,None]*R; B=n[:,None]*n; k=len(F); real=[(i,j) for i in range(k) for j in range(i+1,k) if s[i]==s[j]]
    if lowhigh:
        lo=[i for i,j in real]; hi=[j for i,j in real]; M=[list(zip(lo,h)) for h in itertools.permutations(hi)]
    else: M=list(matchings(list(range(k))))
    M=np.array([real]+M); return A[M[:,:,0],M[:,:,1]].sum(1),B[M[:,:,0],M[:,:,1]].sum(1),(R.sum()**2-(R*R).sum())/2,(n.sum()**2-(n*n).sum())/2
def test(D,lowhigh=False,T=1000000,seed=0):
    X=[allpair(Q,lowhigh) for Q in D.values()]; C=sum(x[2] for x in X); E=sum(x[3] for x in X)
    f=lambda a,b:a/b-(C-a)/(E-b); v=f(sum(x[0][0] for x in X),sum(x[1][0] for x in X)); size=np.prod([len(x[0])-1. for x in X])
    if size<=1.1e7:
        a=np.zeros(1);b=np.zeros(1)
        for x in X: a=(a[:,None]+x[0][1:]).ravel(); b=(b[:,None]+x[1][1:]).ravel()
        return v,(f(a,b)>=v-1e-12).mean(),"exact"
    if all(np.ptp(x[1])<1e-9 for x in X):   # equal weights: order set by the numerator only -> exact by sorted halves
        Y=[x[0][1:] for x in X]; big=np.sort(Y[-1]); a=np.zeros(1)
        for y in Y[:-1]: a=(a[:,None]+y).ravel()
        t=sum(x[0][0] for x in X); return v,(len(big)-np.searchsorted(big,t-a-1e-9)).sum()/size,"exact"
    r=np.random.default_rng(seed); a=0;b=0
    for x in X: i=r.integers(1,len(x[0]),T); a=a+x[0][i]; b=b+x[1][i]
    return v,(1+(f(a,b)>=v-1e-12).sum())/(T+1),"1M draws"
def leaftest(D,T=200000,seed=1):
    """pages of a sheet redealt to two leaves"""
    r=np.random.default_rng(seed); v=0; q=np.zeros(T); V=0; W=0; Z=[];tot=0;tn=0
    for Q in D.values():
        for s in {p["s"] for p in Q}:
            S=sorted([p for p in Q if p["s"]==s],key=lambda p:p["f"]); R=np.array([p["r"] for p in S]);n=np.array([p["w"] for p in S]); k=len(S)
            I=[(i,j) for i in range(k) for j in range(i+1,k) if S[i]["f"]==S[j]["f"]]
            if not I or k<3: continue
            o=np.array([[(R[a[i]]*R[a[j]],n[a[i]]*n[a[j]]) for i,j in I] for a in itertools.permutations(range(k))]).sum(1); Z.append(o); tot+=(R.sum()**2-(R*R).sum())/2; tn+=(n.sum()**2-(n*n).sum())/2
    a=b=0;x=y=0
    for o in Z: i=r.integers(0,len(o),T); a=a+o[i,0];b=b+o[i,1]; x+=o[0,0];y+=o[0,1]
    f=lambda a,b:a/b-(tot-a)/(tn-b); return f(x,y),(1+(f(a,b)>=f(x,y)-1e-12).sum())/(T+1)
def pagetest(P,T=4000,seed=2):
    """binomial deviance of pages inside a sheet, lines redealt among its pages"""
    r=np.random.default_rng(seed); S=[]
    for s in {(p["g"],p["s"]) for p in P}:
        Q=[p for p in P if (p["g"],p["s"])==s]; S.append((np.concatenate([p["L"] for p in Q]),np.cumsum([0]+[len(p["L"]) for p in Q])[:-1]))
    def st(perm):
        t=0
        for L,e in S:
            M=np.add.reduceat(L[r.permutation(len(L))] if perm else L,e).astype(float); m=L[:,0].sum()/max(1,L[:,1].sum()); ok=M[:,1]>0
            if 0<m<1: t+=((M[ok,0]-m*M[ok,1])**2/(M[ok,1]*m*(1-m))).sum()
        return t
    v=st(0); q=np.array([st(1) for _ in range(T)]); return v,q.mean(),(v-q.mean())/q.std(),(1+(q>=v).sum())/(T+1)
if __name__=="__main__":
    for rd in("ZL","IT2a"):
        for lab,names in [("B",Bg)]+[(g,[g]) for g in Bg]+[("A",Ag),("plantsA",["plantsA"]),("jarsA",["jarsA"])]:
            P=load(names,rd); P=[p for p in P if p["n"]>0]; pt=pagetest(P,2000); D=prep(P); t=tab(D)
            print(f"\n{rd} {lab}: page {t['page']:+.3f} leaf {t['leaf']:+.3f} sheet {t['sheet']:+.3f} share {t['sheet']/t['page']:.2f} | page chi2 {pt[0]:.0f} v {pt[1]:.0f} dealt, z {pt[2]:.1f} p {pt[3]:.4f}",flush=True)
            if names[-1] in Ag: continue
            for w,kw in(("by words",{}),("pages equal",dict(equal=True)),("log odds, pages equal",dict(logit=True))):
                D=prep(P,**kw); a=test(D);b=test(D,True); l=leaftest(D); print(f"   {w:22s} sheet any pairing {a[0]:+.3f} p {a[1]:.4f} {a[2]}; low with high {b[0]:+.3f} p {b[1]:.4f} {b[2]}; leaf p {l[1]:.3f}",flush=True)
    for w,kw in(("by words",{}),("log odds",dict(logit=True))):
        print("\nleave one sheet out,",w)
        P=load(Bg)
        for s in sorted({(p["g"],p["s"]) for p in P}):
            Q=[p for p in P if (p["g"],p["s"])!=s]; t=tab(prep(Q)); D=prep(Q,**kw); a=test(D,T=200000); b=test(D,True); print("  without",s,"share %.2f any p %.3f low-high p %.3f"%(t["sheet"]/t["page"],a[1],b[1]),flush=True)
