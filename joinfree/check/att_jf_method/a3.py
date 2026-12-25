"""separate settings + next-door dislike or liking per variable (also separate) + a few near repeats at distances 1,2,3. Every setting still wanders alone.
Fitted to: per-variable likeness at 1 and at 2-3, and extra near pairs at 1, 2, 3. NOT fitted: the variance / bundle."""
from a2 import *
def q2(S,O,R=10):
    T=S.T; t=np.array([z for x in O for z in x]); P=inline(T,(1,2,3)); r=np.random.default_rng(9); g=T.strata("250"); o0=np.argsort(g,kind="stable")
    f=lambda t:np.array([np.r_[(T.F[:,t[a]]==T.F[:,t[b]]).mean(1),T.N[t[a],t[b]].mean()] for a,b in P.values()])
    def sh(): q=np.lexsort((r.random(T.n),g)); y=t.copy(); y[o0]=t[q]; return y
    return 100*(f(t)-np.mean([f(sh()) for _ in range(R)],0))
def make3(S,b,n1,p,seed,tau=TAU,pair=None):
    """n1: weight for matching the word just before, per variable; pair: also one weight per count of matches with the word before"""
    r=np.random.default_rng(seed); F=S.T.F; N=S.T.N; O=[]; st=None; hist=[]
    for i,j,u,c,fw in S.bl:
        FU=F[:,u]; cp=np.cumsum(c)/c.sum(); draw=lambda:u[np.searchsorted(cp,r.random())]
        if st is None: st=np.array([F[f,draw()] for f in range(6)])
        for x in S.L[i:j]:
            o=[]
            for k in range(len(x)):
                w=(fw if k==0 else c*S.J[S.e[o[-1]],S.s[u]]); a=r.random(); d=0 if a<p[0] else 1 if a<p[0]+p[1] else 2 if a<sum(p) else -1
                for f in range(6):
                    if r.random()<1/tau[f]: st[f]=F[f,draw()]
                if d>=0 and len(hist)>d and (w*N[hist[-1-d],u]).sum()>0: w=w*N[hist[-1-d],u]
                else:
                    e=(b[:,None]*(FU==st[:,None])).sum(0)
                    if k: e=e+(n1[:,None]*(FU==F[:,o[-1]][:,None])).sum(0)
                    w=w*np.exp(e)
                z=u[np.searchsorted(np.cumsum(w),r.random()*w.sum())]; o.append(z); hist.append(z)
            O.append(o); hist=hist[-20:]
    return O
def fit3(S,seed,sep=True,its=16):
    G=q2(S,split(S),20); b=np.full(6,.6); n1=np.zeros(6); p=np.array([.01,.02,.01]); H=[]
    for it in range(its):
        o=q2(S,make3(S,b,n1,p,seed+11*it)); D=G-o; g=.8 if it<7 else .4
        b=np.clip(b+g*.4*D[1:,:6].mean(0),0,4); n1=n1+g*.1*(D[0,:6]-.6*D[1:,:6].mean(0)); p=np.clip(p+g*D[:,6]/100,0,.2); H.append(np.r_[b,n1,p])
    h=np.mean(H[-6:],0); return h[:6],h[6:12],h[12:]
def job3(a):
    e,h,seed=a; S=Src(VL(e,h)); b,n1,p=fit3(S,seed); O=make3(S,b,n1,p,seed+900); X=words(S,O); pickle.dump(X,open(HERE+f"f3_{e}_{h}_{seed}.pkl","wb")); return f"{e} {h} separate+nextdoor+repeats {seed}",(np.round(b,1),np.round(n1,2),np.round(p,3)),row(X)
if __name__=="__main__":
    with Pool(5) as p:
        for h in("23","1"):
            for e in("ZL","IT"): o=row(VL(e,h)); print(line(f"VOYNICH {h} {e}",o)+" var by lag "+" ".join(f"{o[k,'v'][0]:.1f}" for k in range(1,7)),flush=True)
        for n,q,o in p.imap(job3,[(e,h,s) for h,e,ss in(("23","ZL",(1,2,3,4,5)),("23","IT",(1,2,3,4,5)),("1","ZL",(1,2,3)),("1","IT",(1,2,3))) for s in ss]): print(line(n,o)+" var by lag "+" ".join(f"{o[k,'v'][0]:.1f}" for k in range(1,7))+" | "+str(q).replace("\n",""),flush=True)
