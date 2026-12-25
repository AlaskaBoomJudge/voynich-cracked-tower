"""Attack on concept 5: a proper mixture sampler (letters + sheet offsets + known word noise) in place of k-means. Order never used in sorting."""
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","concept5_page_letters"))
from c5 import *
import time
def prepG(B):
    S,W=comps(B); X=B.center(np.array([w.mean(0) for w in B.WX]))@B.white*np.sqrt(np.median(B.n)); f=np.median(B.n)
    S=B.white.T@S@B.white*f; W=B.white.T@W@B.white*f
    e,U=np.linalg.eigh(W); o=np.argsort(-e); U=U[:,o]; w=np.maximum(e[o],1e-2); return X@U,w,U.T@S@U+1e-2*np.eye(len(w)),B.n/f
def gibbs(B,rng,sweeps=120,burn=70,alpha=8.,thin=5,extra=.0,offsets=True):
    X,w,S,prec=prepG(B); n,q=X.shape; prec=1/(1/prec+extra); sh=np.zeros(n,int)
    for a,x in enumerate(B.sheets): sh[[i for l in x for i in l]]=a
    ns=sh.max()+1; Si=np.linalg.inv(S); b=np.zeros((ns,q)); 
    if offsets:
        for s in range(ns): m=sh==s; P=prec[m].sum(); c=np.linalg.inv(Si+np.diag(1/(1/P+w/m.sum()))); b[s]=c@((X[m]*prec[m][:,None]).sum(0)/P/(1/P+w/m.sum()))
    K=n+2; t=-np.ones(n,int); A=np.zeros(K); H=np.zeros((K,q)); c=np.zeros(K); out=[]
    for it in range(sweeps):
        T=max(1,2*(1-it/(burn*.7)))
        Y=X-b[sh]; H[:]=0; A[:]=0; c[:]=0
        for i in range(n):
            if t[i]>=0: A[t[i]]+=prec[i]; H[t[i]]+=prec[i]*Y[i]; c[t[i]]+=1
        for i in rng.permutation(n):
            k=t[i]
            if k>=0: A[k]-=prec[i]; H[k]-=prec[i]*Y[i]; c[k]-=1
            live=np.flatnonzero(c>0); new=np.flatnonzero(c<=0)[0]; H[new]=0;A[new]=0; J=np.r_[live,new]
            V=1/(1/w+A[J][:,None]); M=V*H[J]; v=V+1/prec[i]
            lp=-.5*(((Y[i]-M)**2/v)+np.log(v)).sum(1)+0; lp=lp/T+np.log(np.r_[c[live],alpha]); p=np.exp(lp-lp.max()); p/=p.sum()
            k=J[rng.choice(len(J),p=p)]; t[i]=k; A[k]+=prec[i]; H[k]+=prec[i]*Y[i]; c[k]+=1
        if offsets:
            V=1/(1/w+A[:,None]); mu=V*H+rng.normal(size=H.shape)*np.sqrt(V); R=X-mu[t]
            for s in range(ns):
                m=sh==s; C=np.linalg.inv(Si+np.eye(q)*prec[m].sum()); b[s]=C@(prec[m]@R[m])+np.linalg.cholesky(C)@rng.normal(size=q)
        if it>=burn and (it-burn)%thin==0: out.append(np.unique(t,return_inverse=True)[1])
    return out
def ari(a,b):
    n=np.zeros((a.max()+1,b.max()+1)); np.add.at(n,(a,b),1); c=lambda x:(x*(x-1)/2).sum(); s=c(n);x=c(n.sum(1));y=c(n.sum(0));e=x*y/(len(a)*(len(a)-1)/2); return (s-e)/((x+y)/2-e) if x+y>2*e else 0
def gtest(B,rng,O,chains=2,**kw):
    ts=[t for _ in range(chains) for t in gibbs(B,rng,**kw)][:20]; Z=0; 
    for t in ts:
        k=t.max()+1; s=scores(np.vstack([t[None],t[O]]),B.pairs,k)[:,0]; Z=Z+(s-s[1:].mean())/max(s[1:].std(),1e-9)
    return (1+(Z[1:]>=Z[0]-1e-9).sum())/len(Z),ts
def msg(B,rng): ix=[p["idx"] for p in B.P]; return latin(rng,ix[-1]+1)[ix]
if __name__=="__main__":
    mode=sys.argv[1]; B=voyb("ZL"); rng=np.random.default_rng(int(sys.argv[3]) if len(sys.argv)>3 else 11); O=shuffles(B,1000,rng); cp=comps(B); N=int(sys.argv[2]); t0=time.time()
    def rep(n,r): p=np.array([a[0] for a in r]); print(f"{n:34s} n{len(r)} p<=.02 {np.mean(p<=.02):.2f} p<=.002 {np.mean(p<=.002):.2f} median {np.median(p):.3f} types {np.median([a[1] for a in r]):.0f} agreement {np.mean([a[2] for a in r]):.2f} sec {time.time()-t0:.0f}",flush=True)
    if mode=="plant":
        for m in map(float,sys.argv[4].split(",")):
            r=[]
            for _ in range(N):
                s=msg(B,rng); C=synth(B,rng,letters=s,mult=m,comp=cp); p,ts=gtest(C,rng,O); u,v=np.unique(s,return_inverse=True); r.append((p,np.median([t.max()+1 for t in ts]),np.mean([ari(t,v) for t in ts])))
            rep(f"PLANT x{m}",r)
    if mode=="fake":
        for f in (0,.5):
            r=[]
            for _ in range(N): C=synth(B,rng,face=f,comp=cp); p,ts=gtest(C,rng,O); r.append((p,np.median([t.max()+1 for t in ts]),0))
            rep(f"FAKE sheet, facing {f}",r)
