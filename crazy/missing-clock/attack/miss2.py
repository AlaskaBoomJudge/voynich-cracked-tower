import sys,random,time,collections,os
sys.dont_write_bytecode=True; sys.path.insert(0,"crazy/missing-clock/missing"); sys.path.insert(0,"crazy/missing-clock")
import numpy as np, miss as M
from scipy.stats import betabinom
t0=time.time()
def few(T,k,q,r,common=12):
    """k of the commonest words, each banned on a share q of pages"""
    F=r.sample(M.feats([x for p in T for _,l in p["lines"] for x in l],"w")[:common],k); o=[]
    for p in T:
        ban={f for f in F if r.random()<q}; ok=[x for _,l in p["lines"] for x in l if x not in ban]
        o.append(dict(p,lines=[(t,[r.choice(ok) if x in ban else x for x in l]) for t,l in p["lines"]]))
    return o
def own(T,seed=1,B=300):
    """my score, no made books: counts per page against own beta-binomial per word (moment fit), three numbers:
    extra empty pages (z summed), sharpest single hole, spread of holes per page; chance by drawing from the fit"""
    N=np.array([sum(len(l) for _,l in p["lines"]) for p in T]); S=np.array([p["strat"] for p in T]); W=[x for p in T for _,l in p["lines"] for x in l]; g=np.random.default_rng(seed); out=[]
    for k in "ws":
        F=M.feats(W,k); C=M.counts(T,F,k); R=M.rates(C,N,list(S))
        def fit(C,R):
            e=R*N; v=((C-e)**2).sum(1)/(e*(1-R)).sum(1); nb=(e*(1-R)*N).sum(1)/(e*(1-R)).sum(1); return np.clip((v-1)/(nb-1),1e-4,.6)
        def score(C):
            R=M.rates(C,N,list(S)); rho=fit(C,R); K=(1/rho-1)[:,None]; p0=betabinom.pmf(0,N[None,:],R*K,(1-R)*K); ob=C==0
            z=(ob.sum(1)-p0.sum(1))/np.sqrt((p0*(1-p0)).sum(1)+.25); H=ob-p0
            return np.array([z.sum(),z.max(),-np.log10(np.where(ob,p0,1).min()),(H.sum(0)**2).sum()/ (p0*(1-p0)).sum()])
        s=score(C); rho=fit(C,R); K=(1/rho-1)[:,None]
        Q=np.array([score(g.binomial(N[None,:],np.clip(g.beta(R*K,(1-R)*K),0,1))) for _ in range(B)])
        out.append([(round(float((a-m)/d),1),round(float(((q>=a).sum()+1)/(B+1)),3)) for a,m,d,q in zip(s,Q.mean(0),Q.std(0),Q.T)])
    return out
if __name__=="__main__":
    m=sys.argv[1]
    if m=="weak":
        for h in "123":
            T=M.voy("ZL",h); tab=M.tabfor(T); pool=M.slots(T); c,_=M.tune(T,pool); r=random.Random(3); N=np.array([M.stat(M.fake(T,pool,c,r),tab)[0] for _ in range(80)]); mu,sd=N.mean(),N.std()
            for k in(1,3,6):
                z=[(M.stat(few(M.fake(T,pool,c,r),k,.25,r),tab)[0]-mu)/sd for _ in range(12)]; print("scribe",h,k,"of 12 commonest words banned on 1/4 of pages: z",np.round(np.sort(z),1),"found(z>3)",sum(x>3 for x in z),"/12",flush=True)
    if m=="own":
        for h in "123":
            T=M.voy("ZL",h); pool=M.slots(T); c,_=M.tune(T,pool); r=random.Random(5)
            for s in("ZL","IT"): print("Voynich",s,h,own(M.voy(s,h)),flush=True)
            print("  made",[own(M.fake(T,pool,c,r),B=100)[0] for _ in range(3)]); print("  made, 25% ban",own(M.plantw(M.fake(T,pool,c,r),.25,r),B=100)[0]); print("  made, 12% ban",own(M.plantw(M.fake(T,pool,c,r),.12,r),B=100)[0],flush=True)
            for f in("selfcopy_1","selfcopy_2",): 
                X=M.pour(open(M.R+f"recut/texts/{f}.txt",encoding="utf8").read().split(),T); print("  ",f,own(X,B=100))
            for f in("castilian_picatrix","castilian_libros_saber_astronomia","latin_herbarium_egerton747","italianmed_crescenzi_libro_sesto_orti_erbe"):
                try: X=M.pour(M.book(M.R+f"data/raw/medieval_books/{f}.txt"),T)
                except OSError: continue
                if X: print("  ",f,own(X,B=100),flush=True)
    if m=="fair": # Voynich judged as the books were: nobody tells the test about sections
        for h in "123":
            T=[dict(p,strat="x",sheet="s%d"%(i//4)) for i,p in enumerate(M.voy("ZL",h))]; tab=M.tabfor(T); M.show(f"Voynich ZL {h}, sections not given",M.judge(T,tab,100))
        P=[p for h in "123" for p in M.voy("ZL",h)]; T=[dict(p,strat="x") for p in P]; tab=M.tabfor(T); M.show("Voynich ZL all scribes pooled, not told",M.judge(T,tab,60))
