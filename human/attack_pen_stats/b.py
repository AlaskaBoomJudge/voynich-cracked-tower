from a import *
def ols(X,y,cl):
    X=np.asarray(X,float); y=np.asarray(y,float); b=np.linalg.lstsq(X,y,rcond=None)[0]; r=y-X@b; n,k=X.shape; s2=r@r/(n-k); V=s2*np.linalg.inv(X.T@X); t=stats.t.ppf(.975,n-k); return b,np.sqrt(np.diag(V))*t,r
if __name__=="__main__":
    print("(3) DRIFT; one point per sheet; position = quire order (A=1 ... T=19); degrees per 10 quires")
    for lim in (1,1.25,1.4):
        P=pages(lim)
        def tab(f): 
            s=sheets([p for p in P if f(p)]); return [(ord(k[0])-64,np.mean(v),k) for k,v in s.items()]
        for nm,f in (("label 1 all",G["1 all"]),("label 1 to quire G",lambda p:H(p)=="1" and I[p]["Q"]<="G"),("label 1 plants",G["1 plants"]),("label 2",G["2 all"]),("label 3",G["3 all"]),("everyone",lambda p:H(p) in "123")):
            T=tab(f); x=np.array([t[0] for t in T]); y=np.array([t[1] for t in T]); b,e,_=ols(np.c_[np.ones(len(x)),x/10],y,None); rho=stats.spearmanr(x,y); print(f"  cut {lim} {nm:20s} slope {b[1]:+.1f} [{b[1]-e[1]:+.1f}, {b[1]+e[1]:+.1f}]  rank corr {rho[0]:+.2f} p={rho[1]:.3f}  {len(x)} sheets")
        T=[(ord(k[0])-64,np.mean(v),H(next(p for p in P if S(p)==k))) for k,v in sheets([p for p in P if H(p) in "123"]).items()]; x=np.array([t[0] for t in T]); y=np.array([t[1] for t in T]); l=np.array([t[2] for t in T])
        for nm,Z in (("label only",[l=="2",l=="3"]),("label + straight drift",[l=="2",l=="3",x/10]),("label + curved drift",[l=="2",l=="3",x/10,(x/10)**2])):
            b,e,_=ols(np.column_stack([np.ones(len(x)),*Z]),y,None); print(f"     {nm}: label 2 minus 1 {b[1]:+.1f} [{b[1]-e[1]:+.1f}, {b[1]+e[1]:+.1f}]; label 3 minus 1 {b[2]:+.1f} [{b[2]-e[2]:+.1f}, {b[2]+e[2]:+.1f}]")
    P=pages(1.25); print("\nlabel by quire, page means:"); 
    for q in sorted({I[p]["Q"] for p in P}): print("  ",q,{h:"%.0f (%d)"%(np.mean([ang[p] for p in P if I[p]["Q"]==q and H(p)==h]),sum(I[p]["Q"]==q and H(p)==h for p in P)) for h in "1235" if any(I[p]["Q"]==q and H(p)==h for p in P)})
    print("\nother pulls (label and kind removed): slope of angle on contrast, tilt, log strokes; sheets redrawn")
    for lim in (1.25,):
        P=[p for p in pages(lim) if p!="f54r" and H(p) in "123"]
        gr=lambda p:H(p)+K(p); 
        def sl(q,F):
            c=defaultdict(list); [c[gr(p)].append((F(p),ang[p])) for p in q]; a=np.concatenate([np.array(v)-np.mean(v,0) for v in c.values()]); return (a[:,0]@a[:,1])/(a[:,0]@a[:,0])
        for nm,F in (("contrast +1",lambda p:R[p]["contrast"]),("tilt +1 degree",lambda p:R[p]["tilt"]),("strokes doubled",lambda p:np.log2(R[p]["n"])),("back of leaf",lambda p:float("v" in p))):
            s=defaultdict(list); [s[S(p)].append(p) for p in P]; k=list(s.values()); v=[sl(sum((k[i] for i in g.integers(0,len(k),len(k))),[]),F) for _ in range(1000)]; print(f"  {nm}: {sl(P,F):+.2f} [{np.percentile(v,2.5):+.2f}, {np.percentile(v,97.5):+.2f}]")
    print("\n(4) SAME LABEL AGAINST ITSELF: contiguous blocks, sheet means")
    for lim in (1,1.25,1.4):
        P=pages(lim); d12=[p for p in P if G["1 plants"](p)],[p for p in P if G["2 plants"](p)],[p for p in P if G["2 bathing"](p)]
        m=[np.array([np.mean(v) for v in sheets(q).values()]) for q in d12]
        # is |2p-2b| larger than |1p-2p|? parametric t draws for group means
        dr=[x.mean()+x.std(ddof=1)/len(x)**.5*g.standard_t(len(x)-1,40000) for x in m]; z=abs(dr[1]-dr[2])-abs(dr[0]-dr[1]); o=abs(m[1].mean()-m[2].mean())-abs(m[0].mean()-m[1].mean()); print(f"  cut {lim}: (2 plants to bathing) minus (1 to 2, plants) {o:+.1f} [{np.percentile(z,2.5):+.1f}, {np.percentile(z,97.5):+.1f}]")
        Q=defaultdict(list); [Q[k[0]].append(np.mean(v)) for k,v in sheets([p for p in P if H(p)=="1"]).items()]; print("     label 1 quire means",{k:"%.0f/%d"%(np.mean(v),len(v)) for k,v in Q.items()},"| typical gap between two label 1 quires (3+ sheets) %.1f"%np.median([abs(np.mean(Q[a])-np.mean(Q[b])) for a,b in combinations([q for q in Q if len(Q[q])>=3],2)]), "| label 1 early A-C minus later E-G", welch(sum((Q[q] for q in "ABC"),[]),sum((Q[q] for q in "EFG"),[])))
    print("  odds for two people against one, given gap x with standard error s. Two people: usual gaps have spread sqrt(2)*B; one person: spread T")
    for tag,x,s in (("plants only",None,None),("all pages",None,None)):
        P=pages(1.25); a,b=("1 plants","2 plants") if "plants" in tag else ("1 all","2 all"); A=np.array([np.mean(v) for v in sheets([p for p in P if G[a](p)]).values()]); B_=np.array([np.mean(v) for v in sheets([p for p in P if G[b](p)]).values()]); x=A.mean()-B_.mean(); sp=np.sqrt(((A-A.mean())@(A-A.mean())+(B_-B_.mean())@(B_-B_.mean()))/(len(A)+len(B_)-2)); s=sp*np.sqrt(1/len(A)+1/len(B_)); print(f"    {tag}: gap {x:+.1f}, error {s:.1f};"," ".join(f"B={b},T={t}:{stats.norm.pdf(x,0,np.hypot(s,b*2**.5))/stats.norm.pdf(x,0,np.hypot(s,t)):.2f}" for b in (3,6,10) for t in (0,3,6)))
