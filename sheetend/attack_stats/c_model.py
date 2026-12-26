"""logistic model: log odds = group mean + sheet + leaf + page + line, each a normal. Nested, so the likelihood is computed exactly (sums on a fine scale), group means integrated out.
total = SD of sheet+leaf+page; share = sheet part of that variance; u = leaf part of the rest"""
from data import *
H=.1; E=np.arange(-5,7+H/2,H); G=len(E); D2=(E[:,None]-E)**2; _K={}
def K(sd):
    sd=round(float(sd),4)
    if sd<.04: return None
    if sd not in _K:
        k=np.exp(-D2/2/sd/sd); _K[sd]=k/k.sum(1,keepdims=True)
    return _K[sd]
def smooth(l,sd):
    """rows of log likelihood on E -> log of its mean over a normal step"""
    k=K(sd)
    if k is None: return l
    m=l.max(1,keepdims=True); return np.log(np.exp(l-m)@k.T+1e-300)+m
class Mod:
    def __init__(s,P,lines=(0,.3,.6,.9)):
        P=sorted([p for p in P if p["n"]>0],key=lambda p:(p["g"],p["s"],p["f"],p["side"])); s.lines=lines
        lp=-np.log1p(np.exp(-E)); lq=-np.log1p(np.exp(E)); s.pl={}
        for a in lines:
            Y=np.concatenate([p["L"] for p in P]); e=np.cumsum([0]+[len(p["L"]) for p in P])[:-1]
            s.pl[a]=np.add.reduceat(smooth(Y[:,:1]*lp+(Y[:,1:]-Y[:,:1])*lq,a),e)
        st=lambda k:[i for i in range(len(P)) if i==0 or k(P[i])!=k(P[i-1])]
        a=st(lambda p:(p["g"],p["f"])); b=[i for i in st(lambda p:(p["g"],p["s"]))]; c=st(lambda p:p["g"]); s.a=a; s.b=[a.index(i) for i in b]; s.c=[b.index(i) for i in c]
    def ll(s,line,tot,share,u):
        v=tot*tot; x=smooth(s.pl[line],(v*(1-share)*(1-u))**.5); x=np.add.reduceat(x,s.a); x=smooth(x,(v*(1-share)*u)**.5); x=np.add.reduceat(x,s.b); x=smooth(x,(v*share)**.5); x=np.add.reduceat(x,s.c)
        m=x.max(1); return float((m+np.log(np.exp(x-m[:,None]).mean(1))).sum())
SH=np.round(np.arange(0,1.001,.05),3); TT=np.round(np.arange(.1,2.21,.15),3); UU=np.array([0,.2,.4,.6,.8,1.])
def full(M,SH=SH,TT=TT,UU=UU): return np.array([[[[M.ll(a,t,s,u) for u in UU] for t in TT] for s in SH] for a in M.lines])
def summary(lab,L,SH=SH,TT=TT,UU=UU,lines=None):
    b=L.max(); i=np.unravel_index(L.argmax(),L.shape); prof=L.max((0,2,3)); ok=SH[prof>b-1.92]; W=np.exp(L-b)*(1-SH)[None,:,None,None].clip(.025); W[:,0]*=.5; W[:,-1]*=.5; W[...,0]*=.5; W[...,-1]*=.5; ps=W.sum((0,2,3)); ps/=ps.sum(); c=np.cumsum(ps)
    pt=L.max((0,1,3)); okt=TT[pt>b-1.92]; q=lambda x:SH[np.searchsorted(c,x)]
    print(f"{lab}: best line {lines[i[0]]} total {TT[i[2]]:.2f} share {SH[i[1]]:.2f} u {UU[i[3]]:.1f} | share 95% likelihood range {ok.min():.2f}-{ok.max():.2f} | flat prior on the three shares: middle {q(.5):.2f}, 95% {q(.025):.2f}-{q(.975):.2f}, P(<.2) {ps[SH<.2].sum():.2f} P(>.8) {ps[SH>.8].sum():.2f} | total 95% {okt.min():.2f}-{okt.max():.2f}")
    print("    2 x gain: from sheet %.2f; from leaf %.2f; from page %.2f; from line %.2f"%(2*(b-prof[0]),2*(b-L[...,0].max()),2*(b-max(L[:,-1].max(),L[...,-1].max())),2*(b-L[0].max())),flush=True)
if __name__=="__main__":
    for rd in("ZL","IT2a"):
        for lab,names in [("B",Bg)]+[(g,[g]) for g in Bg]+[("A",Ag),("plantsA",["plantsA"])]:
            t0=time.time(); M=Mod(load(names,rd)); z=M.pl[0]; L=full(M); base=M.ll(0,.0,0,0); summary(rd+" "+lab,L,lines=M.lines); print("    2 x gain of all page/leaf/sheet spread over none (lines free) %.2f; %.0f s"%(2*(L.max()-max(M.ll(a,0,0,0) for a in M.lines)),time.time()-t0),flush=True)
