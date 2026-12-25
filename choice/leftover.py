"""Leftover bits: per line, per added sign, per scribe, in the whole book (compact habit model, whole sheets held out, 8 splits). Then paragraph-first lines."""
from model import *
for src in ("ZL","IT"):
    P0=build(src); B=Book(P0,12); rd=B.read; cl=np.array([bool(l.get("clean")) for _,L in P0 for l in L]); add=rd&(B.S>0); W=np.zeros(B.n);V=np.zeros(B.n)
    for sd in range(8):
        p=B.crossp(B.S,8.,seed=sd,nf=8); W+=-np.log2(np.where(B.S>0,1-p[:,0],p[:,0]))/8; q=p[:,1:]/p[:,1:].sum(1,keepdims=True); V+=np.where(add,-np.log2(q[np.arange(B.n),np.maximum(B.S-1,0)]),0)/8
    u=B.sh; bs=np.random.default_rng(1).integers(len(u),size=(3000,len(u))); agg=lambda v:np.array([v[B.g==x].sum() for x in u])
    def rat(v,m): a,b=agg(np.where(m,v,0)),agg(m.astype(float)); r=a[bs].sum(1)/b[bs].sum(1); return "%.2f [%.2f, %.2f]"%(a.sum()/b.sum(),*np.nanpercentile(r,[2.5,97.5]))
    def tot(v,m): a=agg(np.where(m,v,0)); r=a[bs].sum(1); return "%.0f [%.0f, %.0f]"%(a.sum(),*np.nanpercentile(r,[2.5,97.5]))
    print(f"\n{src}: ordinary lines {rd.sum()}, added signs {add.sum()} (clean {(cl&rd).sum()}, {(cl&add).sum()})")
    for nm,m in (("all lines",rd),("clean lines",rd&cl),("other lines",rd&~cl)): 
        a=m&add; q=np.bincount(B.S[a],minlength=7)[1:]/a.sum(); q=q[q>0]; print(f"  {nm:12s} WHETHER per line {rat(W,m)} | WHICH per added sign {rat(V,a)} (shares only {-(q*np.log2(q)).sum():.2f}) | both, per line {rat(W+V,m)}, per added sign {(W+V)[m].sum()/a.sum():.2f} | TOTAL which {tot(V,a)}, whether+which {tot(W+V,m)}")
    for h in range(3): m=rd&(B.H==h); print(f"  scribe {h+1}: whether {rat(W,m)}, which {rat(V,m&add)}, total {tot(W+V,m)} ; clean which {rat(V,m&add&cl)}")
    # surest choices
    c=np.exp2(-V[add]); print("  added signs the model gave over 90% / 50% / under 10%:",*["%.0f%%"%(100*x) for x in ((c>.9).mean(),(c>.5).mean(),(c<.1).mean())])
    # paragraph first
    D=[];Y=[];g=[];pr=-1; T="ptkf"
    prevs=None
    for n,L in P0:
        for i,l in enumerate(L):
            if not l["top"]: continue
            w=l["w"][0]
            if not ok(w): continue
            a=w[0] in T; r=w[1:] if a else w; me=META[n]; d={"H"+me["H"]:1,"I"+me.get("I","?"):1,"first" if i==0 else "later":1,"1"+r[0]:1,"2"+r[:2]:1,"l"+r[-1]:1,f"n{min(len(r),8)}":1,"L"+me.get("L","?"):1}
            for c in set(r[1:]): d["c"+c]=1
            if i: d["up"+L[i-1]["w"][0][0]]=1; d["prev"+str(pr)]=1
            Y.append(1+T.index(w[0]) if a else 0); pr=Y[-1]; D.append(d); g.append(str(sheet(n)))
    X,_=mat(D); Y=np.array(Y); g=np.array(g); L0=np.zeros(len(Y));L1=np.zeros(len(Y)); w1=np.ones(len(Y)); L2=np.zeros(len(Y))
    for sd in range(8):
        f=dict(zip(u,np.random.default_rng(sd).permutation(len(u))%8)); f=np.array([f[x] for x in g])
        for k in range(8):
            a=f!=k; t,_=fitcv(X[a],Y[a],w1[a],g[a],5,np.random.default_rng(k)); p=prob(t,X[~a],5); y=Y[~a]; j=np.arange(len(y)); L1[~a]-=np.log2(p[j,y])/8; q=np.bincount(Y[a],minlength=5)/a.sum(); L0[~a]-=np.log2(q[y])/8; pw=p[:,1:]/p[:,1:].sum(1,keepdims=True); L2[~a]-=np.where(y>0,np.log2(pw[j,np.maximum(y-1,0)]),0)/8
    print("  paragraph-first words",len(Y),dict(zip("none p t k f".split(),np.bincount(Y))),"bits each: shares only %.2f, model %.2f; which tall sign %.2f; total %.0f"%(L0.mean(),L1.mean(),L2.sum()/(Y>0).sum(),L1.sum()))
