from twinnull_f import *
# scribe 1 plant pages: is the high twin slow change, or a few odd pages?
for w in SRC:
    G=grp("1H",w); NA,NB=G.NA.astype(float),np.maximum(G.NB,1).astype(float); s=np.array(G.sheets); qs=[p["q"] for p in G.P]; print(w,dict(Counter(qs))); q=np.array(qs); A,B=halves_(G,None); v=tw(A,B,NA,NB,None,s,q)
    S=A.T@B; S=(S+S.T)/2/G.n; e,U=np.linalg.eigh(S); t=np.trace(S); e=np.clip(e,0,None); e*=t/e.sum(); ix=np.unique(s,return_inverse=True)[1]; pos=np.arange(G.n); d=np.abs(pos[:,None]-pos[None])
    for nm,parts in(("sheet 50%, page 20%, slow drift 30%",(.5,.2,.3,12)),("sheet 35%, page 15%, drift 50%",(.35,.15,.5,20)),("drift 70%, page 30%",(0,.3,.7,12))):
        L=np.linalg.cholesky(np.exp(-d/parts[3])+1e-6*np.eye(G.n)); o=[]
        for i in range(300):
            r=seed((w,nm,i)); k=len(e); x=(np.sqrt(parts[0])*r.standard_normal((ix.max()+1,k))[ix]+np.sqrt(parts[1])*r.standard_normal((G.n,k))+np.sqrt(parts[2])*L@r.standard_normal((G.n,k)))*np.sqrt(e)@U.T; o.append(tw(x+r.standard_normal(x.shape)/np.sqrt(np.maximum(NA,1))[:,None],x+r.standard_normal(x.shape)/np.sqrt(NB)[:,None],NA,NB,None,s,q))
        print(" twin %.2f vs"%v,nm,"%.2f [%.2f,%.2f] p(high) %.3f"%(np.median(o),*np.percentile(o,(5,95)),(1+(np.array(o)>=v).sum())/301))
    # drop one quire at a time; and drop the 8 most unusual pages
    print(" leave one quire out",[ (k,round(tw(A[q!=k],B[q!=k],NA[q!=k],NB[q!=k],None,s[q!=k],q[q!=k]),2)) for k in sorted(set(qs))])
    y=((A*B).sum(1)); K=np.argsort(-y)[8:]; print(" without 8 most unusual pages %.2f"%tw(A[K],B[K],NA[K],NB[K],None,s[K],q[K]))
