"""more fakes: (R) six settings wander wholly separately, but only a share q of the words are records of them (strong match), the rest are filler;
(H) one hidden state (one of K word families) that lasts some words, or a whole line; (0) join only. One strength number tuned to mean likeness."""
from a2 import *
def fam(S,K,seed):
    from scipy.cluster.vq import kmeans2
    T=S.T; X=np.concatenate([np.eye(T.F[f].max()+1)[T.F[f]] for f in range(6)],1); w=np.bincount(T.t,minlength=len(T.ty)); r=np.random.default_rng(seed); Y=X[np.repeat(np.arange(len(w)),np.minimum(w,30))]; c,_=kmeans2(Y+r.normal(0,1e-3,Y.shape),K,seed=seed,minit="++"); return ((X[:,None]-c[None])**2).sum(2).argmin(1)
def make4(S,kind,s,seed,K=12,beta=3.,tau=TAU):
    r=np.random.default_rng(seed); F=S.T.F; O=[]; st=None; h=None; C=fam(S,K,seed%7) if kind.startswith("state") or kind.startswith("line") else None
    for i,j,u,c,fw in S.bl:
        FU=F[:,u]; cp=np.cumsum(c)/c.sum(); draw=lambda:u[np.searchsorted(cp,r.random())]
        if st is None: st=np.array([F[f,draw()] for f in range(6)]); h=draw()
        for x in S.L[i:j]:
            o=[]
            if kind=="line state": h=draw()
            for k in range(len(x)):
                w=(fw if k==0 else c*S.J[S.e[o[-1]],S.s[u]])
                if kind=="records":
                    for f in range(6):
                        if r.random()<1/tau[f]: st[f]=F[f,draw()]
                    if r.random()<s: w=w*np.exp(beta*(FU==st[:,None]).sum(0))
                elif kind!="join":
                    if kind=="state" and r.random()<1/4: h=draw()
                    w=w*np.exp(s*(C[u]==C[h]))
                o.append(u[np.searchsorted(np.cumsum(w),r.random()*w.sum())])
            O.append(o)
    return O
def tune4(S,kind,seed,**k):
    goal=quick(S,split(S))[0]; hi=1. if kind=="records" else 5.; lo=0.
    for it in range(9):
        s=(lo+hi)/2; m=np.mean([quick(S,make4(S,kind,s,seed+i*13+it*3,**k),8)[0] for i in(0,1)])
        if m<goal: lo=s
        else: hi=s
    return (lo+hi)/2
def job4(a):
    e,kind,k,seed=a; S=Src(VL(e,a[4] if len(a)>4 else "23")); s=tune4(S,kind,seed,**k) if kind!="join" else 0; O=make4(S,kind,s,seed+700,**k); X=words(S,O); pickle.dump(X,open(HERE+f"f4_{e}_{kind}_{'_'.join(map(str,k.values()))}_{seed}.pkl".replace(" ","_"),"wb")); return f"{e} {kind} {k} {seed}",round(s,2),row(X)
if __name__=="__main__":
    J=[(e,k,q,s) for k,q in(("join",{}),("records",dict(beta=3.)),("records",dict(beta=1.5)),("state",dict(K=6)),("state",dict(K=15)),("state",dict(K=40)),("line state",dict(K=15))) for e,ss in(("ZL",(1,2,3,4)),("IT",(1,2))) for s in ss]
    with Pool(5) as p:
        for n,q,o in p.imap(job4,J): print(line(n,o)+" var by lag "+" ".join(f"{o[k,'v'][0]:.1f}" for k in range(1,7))+f" | strength {q}",flush=True)
