from base import *
g=np.random.default_rng(10)
def part(a,b,*z):
    Z=np.c_[np.ones(len(a)),np.array(z).T] if z else np.ones((len(a),1)); f=lambda y:y-Z@np.linalg.lstsq(Z,y,rcond=None)[0]; return r2(f(a),f(b)) if a.std()>0 else np.nan
def perm(a,b,*z,N=10000):
    r=part(a,b,*z); Z=np.c_[np.ones(len(a)),np.array(z).T] if z else np.ones((len(a),1)); H=Z@np.linalg.pinv(Z); f=lambda y:y-H@y; x,y=f(a),f(b)
    P=np.array([g.permutation(x) for _ in range(N)]); P=P-P@H.T; k=(P@y)/np.linalg.norm(P,axis=1)/np.linalg.norm(y); return r,np.mean(abs(k)>=abs(r)-1e-12)
for src in ("ZL","IT"):
    U,V,raw=build(src); X=sq([u["c"] for u in U]); G=np.array([u["g"] for u in U]); lab=np.array([u["L"] for u in U]); Q=np.array([u["Q"] for u in U]); fo=np.array([np.mean(u["fol"]) for u in U]); f1=np.array([u["fol"][0] for u in U],float); n=np.array([u["c"].sum() for u in U]); print("=====",src)
    pl=np.array([u["I"]=="H" for u in U]); A=G=="1A-plants"
    def line(X,A,B): # place, own sheet left out
        p=np.zeros(len(X))
        for i in range(len(X)): m=np.arange(len(X))!=i; a=X[A&m].mean(0); d=X[B&m].mean(0)-a; p[i]=(X[i]-a)@d/(d@d)
        return p
    LN={"A plants to bathing":line(X,A,G=="2B-bathing"),"A plants to B plants":line(X,A,pl&(lab=="B")),"early quires A-F to B plants":line(X,A&~np.isin(Q,list("GOQ")),pl&(lab=="B")),"A plants to stars":line(X,A,G=="3B-stars")}
    eq=np.mean([line(np.array([sq(g.multivariate_hypergeometric(u["c"].astype(int),350)) for u in U]),A,G=="2B-bathing") for _ in range(20)],0); LN["A plants to bathing, equal text (350 pairs)"]=eq
    ln=np.log(n)
    for t,p in LN.items():
        print(t)
        for s,m in (("all A plants",A),("without G,O,Q",A&~np.isin(Q,list("GOQ"))),("without O,Q",A&~np.isin(Q,list("OQ"))),("quires A-D",A&np.isin(Q,list("ABCD")))):
            r,pv=perm(p[m],fo[m]); rs,ps=perm(rk(p[m]),rk(f1[m])); rl,plv=perm(p[m],ln[m]); rp,pp=perm(p[m],fo[m],ln[m]); print(f"   {s:15s} n {m.sum():2d} page order r {r:+.2f} p {pv:.3f}; ranks {rs:+.2f} p {ps:.3f}; text length r {rl:+.2f} p {plv:.3f}; page order with length held {rp:+.2f} p {pp:.3f}")
    p=LN["A plants to bathing"]; print("quire averages",{h:round(p[A&(Q==h)].mean(),2) for h in "ABCDEFGOQ" if (A&(Q==h)).any()})
    m=A&~np.isin(Q,list("GOQ")); w=p[m]-np.array([p[m&(Q==h)].mean() for h in Q[m]]); print("   without G,O,Q: part of spread that is between quires %.2f"%(1-(w**2).sum()/((p[m]-p[m].mean())**2).sum()),"chance",np.round(np.mean([1-sum(((x:=q[Q[m]==h])-x.mean())@(x-x.mean()) for h in set(Q[m]))/((q-q.mean())@(q-q.mean())) for q in (g.permutation(p[m]) for _ in range(3000))]),2))
    for k in (.3,.5,.6): 
        N=18; z=g.normal(size=(20000,N)); y=k*z+np.sqrt(1-k*k)*g.normal(size=z.shape); r=[r2(a,b) for a,b in zip(z[:4000],y[:4000])]; print(f"   chance to see a true r of {k} at p .05 with 18 sheets: {np.mean(np.abs(r)>.468):.2f}",end=";")
    print()
    for h in ("2B-plants","3B-stars","2B-bathing"): m=G==h; print("  ",h,"page order r %+.2f p %.3f"%perm(p[m],fo[m]))
    # topic
    J=G=="1A-jars"; print("jars against A plants of the late quires G,O,Q: ",p[J].round(2),p[A&np.isin(Q,list("GOQ"))].round(2),"; same sheets on the plants-only line",LN["A plants to B plants"][J].round(2))
    d=X[J].mean(0)-X[A&~np.isin(Q,list("GOQ"))].mean(0); l=X[G=="2B-bathing"].mean(0)-X[A].mean(0); bp=X[pl&(lab=="B")].mean(0)-X[A].mean(0); la=X[A&np.isin(Q,list("GOQ"))].mean(0)-X[A&~np.isin(Q,list("GOQ"))].mean(0)
    print("cos: early plants>jars with A>bathing %.2f, with A plants>B plants %.2f, with early plants>late plants %.2f; early>late plants with A>B plants %.2f; A plants>B plants with A plants>bathing %.2f"%(unit(d)@unit(l),unit(d)@unit(bp),unit(d)@unit(la),unit(la)@unit(bp),unit(l)@unit(bp)))
    top=lambda v:" ".join(f"{V[i]}{v[i]:+.2f}" for i in np.argsort(-abs(v))[:12]); print("biggest pairs, A plants>bathing:",top(l),"\n              early plants>jars:   ",top(d))
