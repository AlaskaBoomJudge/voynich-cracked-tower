from base import *
class norm:
    pdf=staticmethod(lambda x,m,s:np.exp(-.5*((x-m)/s)**2)/s/2.5066283)
g=np.random.default_rng(5)
def gmm(x,k,rng,tries=8):
    best=None
    for _ in range(tries):
        mu=np.sort(rng.choice(x,k,replace=False)); s=np.full(k,x.std()/k); w=np.full(k,1/k)
        for _ in range(60):
            d=w*norm.pdf(x[:,None],mu,s)+1e-300; z=d/d.sum(1,keepdims=True); n=z.sum(0)+1e-9; w=n/len(x); mu=(z*x[:,None]).sum(0)/n; s=np.maximum(np.sqrt((z*(x[:,None]-mu)**2).sum(0)/n),.04)
        ll=np.log((w*norm.pdf(x[:,None],mu,s)).sum(1)).sum()
        if best is None or ll>best[0]: best=(ll,w,mu,s)
    return best
for src in ("ZL","IT"):
    U,V,raw=build(src); X=sq([u["c"] for u in U]); G=np.array([u["g"] for u in U]); lab=np.array([u["L"] for u in U]); N=np.array([u["c"].sum() for u in U]).astype(int)
    P=np.array([sum((np.asarray(u["c"]) for u,l in zip(U,lab) if l==h),0) for h in "AB"])
    def line(X,g1=None):
        W=X-X.mean(0); a,s,vt=np.linalg.svd(W,full_matrices=False); A=G=="1A-plants"; B=G=="2B-bathing"; p=[]
        for i in range(len(X)):
            m=np.ones(len(X),bool); m[i]=0; a0=X[A&m].mean(0); d=X[B&m].mean(0)-a0; p.append((X[i]-a0)@d/(d@d))
        p=np.array(p); pc=W@vt[0]; pc*=np.sign(r2(pc,p)); return s**2/sum(s**2),p,pc,vt[0]*np.sign(r2(W@vt[0],p)),W@vt[1]
    sh,an,pc,v1,p2=line(X); print("=====",src,len(U),"sheets, share",sh[:4].round(3),"blind-anchored r %.3f"%r2(an,pc))
    mid=(an>.15)&(an<.55); print("between .15 and .55:",[(U[i]["g"],U[i]["fol"],round(an[i],2)) for i in np.where(mid)[0]]); s=np.sort(an); gp=np.diff(s); j=np.argsort(-gp)[:3]; print("largest gaps",[(round(s[i],2),round(s[i+1],2)) for i in j])
    print("place of A sheets by group mean",{h:round(an[G==h].mean(),2) for h in sorted(set(G))})
    # one / two / three clumps on the line
    for t,m in (("all sheets",np.ones(len(U),bool)),("plants only (same topic)",np.array([u["I"]=="H" for u in U]))):
        x=an[m]; L=[gmm(x,k,g) for k in (1,2,3)]; bic=[-2*L[k][0]+(3*(k+1)-1)*np.log(len(x)) for k in range(3)]; print(t,"n",len(x),"BIC 1,2,3 clumps",np.round(bic,1),"means",[np.round(L[k][2],2).tolist() for k in (1,2)],"spreads",[np.round(L[k][3],2).tolist() for k in (1,2)])
        for k in (1,2):
            ob=2*(L[k][0]-L[k-1][0]); w,mu,sd=L[k-1][1:]; z=[]
            for _ in range(200):
                c=g.choice(k,len(x),p=w/w.sum()); y=g.normal(mu[c],sd[c]); z.append(2*(gmm(y,k+1,g,3)[0]-gmm(y,k,g,3)[0]))
            print(f"   {k+1} against {k}: gain {ob:.1f}, chance p {np.mean(np.array(z)>=ob):.3f}")
        # flat line null: a uniform stretch with the same ends
        ob=2*(L[1][0]-L[0][0]); z=[]
        for _ in range(200): y=g.uniform(x.min(),x.max(),len(x)); z.append(2*(gmm(y,2,g,3)[0]-gmm(y,1,g,1)[0]))
        print(f"   2 against 1 when the truth is an evenly filled line: p {np.mean(np.array(z)>=ob):.3f}")
    # plants only: the jump
    pl=np.array([u["I"]=="H" for u in U]); q=np.sort(an[pl]); d=np.diff(q); print("plants only largest gap",d.max().round(2),"at",q[d.argmax()].round(2)); z=[np.diff(np.sort(g.uniform(q[0],q[-1],len(q)))).max() for _ in range(5000)]; print("   evenly filled line gives as large a gap: p",np.mean(np.array(z)>=d.max()))
    # off the line: is a middle sheet really between, or beside?
    A=X[G=="1A-plants"].mean(0); B=X[G=="2B-bathing"].mean(0); dd=B-A
    print("middle sheets, distance off the line / distance expected from sampling alone")
    for i in np.where(mid)[0]:
        t=(X[i]-A)@dd/(dd@dd); off=np.linalg.norm(X[i]-A-t*dd); mix=(1-t)*A**2+t*B**2; mix/=mix.sum(); e=np.mean([np.linalg.norm((lambda y:y-A-((y-A)@dd/(dd@dd))*dd)(sq(g.multinomial(N[i],mix)))) for _ in range(100)]); print(f"   {U[i]['g']} {U[i]['fol']} place {t:.2f} off {off:.3f} expected {e:.3f} ratio {off/e:.1f}")
    ra=[]
    for i in np.where(~mid)[0]:
        t=(X[i]-A)@dd/(dd@dd); off=np.linalg.norm(X[i]-A-t*dd); m=np.clip((1-t)*A**2+t*B**2,0,None); m/=m.sum(); e=np.mean([np.linalg.norm((lambda y:y-A-((y-A)@dd/(dd@dd))*dd)(sq(g.multinomial(N[i],m)))) for _ in range(30)]); ra.append(off/e)
    print("   other sheets, median ratio %.1f"%np.median(ra))
    # horseshoe
    print("direction 2 against place squared (horseshoe) r %.2f; against jars or not r %.2f; against stars or not r %.2f"%(r2(p2,(pc-pc.mean())**2),r2(p2,np.array(["jars" in h for h in G])),r2(p2,np.array(["stars" in h for h in G]))))
    # first direction after the A and B means are taken off
    W=X.copy(); 
    for h in "AB": W[lab==h]-=W[lab==h].mean(0)
    a,s,vt=np.linalg.svd(W,full_matrices=False); tot=((X-X.mean(0))**2).sum(); print("A/B mean difference alone holds %.3f of all spread; direction 1 of the rest: %.3f of the rest, cos with line %.2f"%(1-(W**2).sum()/tot,s[0]**2/sum(s**2),abs(vt[0]@v1)))
    # simulated books. two: A mean, B mean + spread within A/B, spread with NO tie to the A-B direction; twofree: spread as measured; none: sampling only
    def sig(W,k): # noise-free within spread: leaves of a sheet as halves
        return W
    cov={}
    for h in "AB":
        Y=W[lab==h]; cov[h]=(Y,max(0,1-np.mean((1-(X[lab==h]**2))/4/N[lab==h,None])*Y.shape[1]/max((Y**2).mean(0).sum(),1e-9)))
    print("part of inside-group spread beyond sampling",{h:round(cov[h][1],2) for h in "AB"}); dirn=unit(X[lab=="B"].mean(0)-X[lab=="A"].mean(0))
    for kind in ("sampling only","spread at right angles to line","spread as measured"):
        o=[]
        for _ in range(200):
            Z=np.zeros_like(X)
            for h in "AB":
                Y,f=cov[h]; ii=np.where(lab==h)[0]; m=X[lab==h].mean(0); 
                if kind!="sampling only": E=g.normal(size=(len(ii),len(Y)))@Y/np.sqrt(len(Y))*np.sqrt(f)
                else: E=np.zeros((len(ii),X.shape[1]))
                if "right" in kind: E-=np.outer(E@dirn,dirn)
                for a,i in enumerate(ii): p=np.maximum(m+E[a],0)**2; Z[i]=sq(g.multinomial(N[i],p/p.sum()))
            s_,a_,p_,_,_=line(Z); q=np.sort(a_); o.append((s_[0],s_[1],r2(a_,p_),((a_>.15)&(a_<.55)).sum(),np.diff(q).max()))
        o=np.array(o); ob=(sh[0],sh[1],r2(an,pc),mid.sum(),gp.max()); print(f"two groups, {kind:32s}"," ".join(f"{t} {np.median(o[:,j]):.3f} [{np.quantile(o[:,j],.05):.3f}-{np.quantile(o[:,j],.95):.3f}] book {ob[j]:.3f};" for j,t in enumerate(("share1","share2","blind-anch r","middle sheets","widest gap"))))
