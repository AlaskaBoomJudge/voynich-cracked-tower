"""Second better sorter: annealed EM, letters ~N(0,W), sheet offsets ~N(0,S), word noise known. 40 starts, best 10 by fit; order never used."""
from gibbs import *
def em(B,rng,K=22,starts=40,keep=10,extra=.3):
    X,w,S,prec=prepG(B); n,q=X.shape; pr=1/(1/prec+extra); sh=np.zeros(n,int)
    for a,x in enumerate(B.sheets): sh[[i for l in x for i in l]]=a
    ns=sh.max()+1; Z=np.zeros((ns,n)); Z[sh,np.arange(n)]=1; Pn=Z@pr; Si=np.linalg.inv(S); C=np.array([np.linalg.inv(Si+np.eye(q)*p) for p in Pn])
    b0=np.array([(Z[s]*pr)@X@np.linalg.inv(np.eye(q)*Pn[s]+Pn[s]*np.linalg.inv(S)*1.0) for s in range(ns)]); C0=[]
    for s in range(ns): V=np.diag(1/Pn[s]+w/max(Z[s].sum(),1)); C0.append((S@np.linalg.inv(S+V))@((Z[s]*pr)@X/Pn[s]))
    C0=np.array(C0); sol=[]
    for _ in range(starts):
        b=C0*rng.uniform(.3,1); Y=X-b[sh]; mu=[Y[rng.integers(n)]]
        for _k in range(K-1): d=(((Y[:,None]-np.array(mu)[None])**2).sum(2)*pr[:,None]).min(1); mu.append(Y[rng.choice(n,p=d/d.sum())])
        mu=np.array(mu)*.8; pi=np.full(K,1/K); v=np.zeros((K,q))
        for it in range(60):
            T=max(1,6*.93**it) ; Y=X-b[sh]
            lp=-.5*(((Y[:,None]-mu[None])**2)+v[None]).sum(2)*pr[:,None]/T+np.log(pi); m=lp.max(1,keepdims=True); r=np.exp(lp-m); r/=r.sum(1,keepdims=True)
            A=(r*pr[:,None]).sum(0); v=1/(1/w+A[:,None]); mu=v*((r*pr[:,None]).T@Y); pi=(r.sum(0)+.3)/(n+.3*K)
            R=X-r@mu; g=(Z*pr)@R; b=np.einsum("sij,sj->si",C,g)
        Y=X-b[sh]; t=r.argmax(1); obj=(-.5*((Y-mu[t])**2).sum(1)*pr+np.log(pi[t])).sum()-.5*(mu**2/w).sum()-.5*np.einsum("si,ij,sj",b,Si,b)+.5*np.log(v/w).sum()
        sol.append((obj,np.unique(t,return_inverse=True)[1]))
    sol.sort(key=lambda x:-x[0]); return [t for _,t in sol[:keep]]
def etest(B,rng,O,**kw):
    ts=em(B,rng,**kw); Z=0
    for t in ts: s=scores(np.vstack([t[None],t[O]]),B.pairs,t.max()+1)[:,0]; Z=Z+(s-s[1:].mean())/max(s[1:].std(),1e-9)
    return (1+(Z[1:]>=Z[0]-1e-9).sum())/len(Z),ts
if __name__=="__main__":
    B=voyb("ZL"); rng=np.random.default_rng(int(sys.argv[2])); O=shuffles(B,1000,rng); cp=comps(B); N=int(sys.argv[1]); t0=time.time()
    def rep(n,r): p=np.array([a[0] for a in r]); print(f"{n:26s} n{len(r)} p<=.02 {np.mean(p<=.02):.2f} p<=.002 {np.mean(p<=.002):.2f} median {np.median(p):.3f} types {np.median([a[1] for a in r]):.0f} agreement {np.mean([a[2] for a in r]):.2f} sec {time.time()-t0:.0f}",flush=True)
    for a in sys.argv[3].split(","):
        r=[]
        for _ in range(N):
            if a[0]=="f": C=synth(B,rng,face=float(a[1:]),comp=cp); v=np.zeros(len(B.P),int)
            else: s=msg(B,rng); C=synth(B,rng,letters=s,mult=float(a),comp=cp); v=np.unique(s,return_inverse=True)[1]
            p,ts=etest(C,rng,O); r.append((p,np.median([t.max()+1 for t in ts]),np.mean([ari(t,v) for t in ts])))
        rep("FAKE" +a if a[0]=="f" else "PLANT x"+a,r)
