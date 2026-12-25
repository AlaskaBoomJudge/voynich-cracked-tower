"""last fake: six settings that wander wholly separately and SLOWLY (about 25 words each), carried by a share of the words, plus a small separate dislike of repeating ch/sh and i next door. Is it 'together' by their number, and does it reach as far as the Voynich?"""
from a5 import *
from a4 import *
N1=np.array([0,-.23,0,-.17,-.03,0])
def make5(S,q,beta,seed,tau):
    r=np.random.default_rng(seed); F=S.T.F; O=[]; st=None
    for i,j,u,c,fw in S.bl:
        FU=F[:,u]; cp=np.cumsum(c)/c.sum(); draw=lambda:u[np.searchsorted(cp,r.random())]
        if st is None: st=np.array([F[f,draw()] for f in range(6)])
        for x in S.L[i:j]:
            o=[]
            for k in range(len(x)):
                w=(fw if k==0 else c*S.J[S.e[o[-1]],S.s[u]])
                for f in range(6):
                    if r.random()<1/tau[f]: st[f]=F[f,draw()]
                if k: w=w*np.exp((N1[:,None]*(FU==F[:,o[-1]][:,None])).sum(0))
                if r.random()<q: w=w*np.exp(beta*(FU==st[:,None]).sum(0))
                o.append(u[np.searchsorted(np.cumsum(w),r.random()*w.sum())])
            O.append(o)
    return O
def job5(a):
    e,beta,seed=a; S=Src(VL(e)); tau=np.array((20,30,25,25,30,20)); goal=quick(S,split(S))[0]; lo,hi=0.,1.
    for it in range(9):
        q=(lo+hi)/2; m=np.mean([quick(S,make5(S,q,beta,seed+i*13+it*3,tau),8)[0] for i in(0,1)]); lo,hi=(q,hi) if m<goal else (lo,q)
    X=words(S,make5(S,q,beta,seed+700,tau)); o=row(X); T=Tx(X,near=False); g=T.strata("1000"); I=np.arange(T.n)
    far=[np.mean([np.nanmean(pairex(T,g,I[:-k],I[:-k]+k)) for k in range(lo_,hi_+1,max(1,(hi_-lo_)//12))]) for lo_,hi_ in((1,1),(2,2),(3,5),(6,10),(11,20),(21,40),(41,80),(81,160))]
    return line(f"{e} slow separate settings, beta {beta} {seed}",o)+f" | share {q:.2f} | reach 1,2,3-5,6-10,11-20,21-40,41-80,81-160: "+" ".join(f"{x:.2f}" for x in far)
if __name__=="__main__":
    with Pool(5) as p:
        for s in p.imap(job5,[(e,b,s) for b in(1.5,2.5) for e,ss in(("ZL",(1,2,3)),("IT",(1,2))) for s in ss]): print(s,flush=True)
