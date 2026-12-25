"""Word cryptogram: which guide word is each target word? Poisson likelihood of neighbour counts, solved as a soft assignment (Frank-Wolfe) from many starts."""
import sys,os
for _v in("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"): os.environ[_v]="1"
import numpy as np,collections,glob
from scipy.optimize import linear_sum_assignment as LSA
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from load import *; from labels import LAB
D=(1,2,3)
class S:
    def __init__(s,secs,K):
        W=[w for _,x in secs for w in x]; sec=np.array([i for i,(_,x) in enumerate(secs) for _ in x]); c=collections.Counter(W); s.names=[w for w,_ in c.most_common(K)]; K=len(s.names); ix={w:i for i,w in enumerate(s.names)}; u=np.array([ix.get(w,-1) for w in W]); n=len(W); s.n=n; s.f=np.array([c[w] for w in s.names])/n; s.C=[]; s.N=[]
        for d in D:
            a,b=u[:-d],u[d:]; same=sec[:-d]==sec[d:]; ok=same&(a>=0)&(b>=0); M=np.zeros((K,K)); np.add.at(M,(a[ok],b[ok]),1); s.C.append(M); s.N.append(same.sum())
        # spread over blocks of 200 words: grammar words even, subject words clumped
        blk=np.arange(n)//200; nb=blk[-1]+1; occ=np.zeros((K,nb),bool); ok=u>=0; occ[u[ok],blk[ok]]=True; cnt=s.f*n; s.sp=np.log(occ.sum(1)/(nb*(1-(1-1/nb)**cnt))+1e-9); s.cnt=cnt
def terms(T,G,a=2.):
    Q=[]
    for k in range(len(D)):
        E=np.outer(T.f,T.f)*T.N[k]; Eg=np.outer(G.f,G.f)*G.N[k]; r=(G.C[k]+a)/(Eg+a); Q.append((T.C[k],np.log(r))); Q.append((-E,r-1))
    return Q
def linear(T,G,sf=.9,ss=.25):
    L=-(np.log(T.f)[:,None]-np.log(G.f)[None])**2/(2*sf**2); return L-(T.sp[:,None]-G.sp[None])**2/(2*(ss**2+.15/np.sqrt(T.cnt)[:,None]))
def solve(Q,L,P,it=60,w=1.):
    def grad(P): return w*sum(A@P@B.T+A.T@P@B for A,B in Q)+L
    def val(P): return w*sum((A*(P@B@P.T)).sum() for A,B in Q)+(L*P).sum()
    for _ in range(it):
        g=grad(P); r,c=LSA(-g); R=np.zeros_like(P); R[r,c]=1; d=R-P
        q=w*sum((A*(d@B@d.T)).sum() for A,B in Q); l=(g*d).sum()
        t=1. if q>=0 else min(1.,-l/(2*q))
        if l<1e-6: break
        P=P+t*d
    r,c=LSA(-grad(P)); 
    for _ in range(30):  # polish as hard assignment
        H=np.zeros_like(P); H[r,c]=1; r2,c2=LSA(-(grad(H)))
        H2=np.zeros_like(P); H2[r2,c2]=1
        if val(H2)<=val(H)+1e-9: break
        r,c=r2,c2
    H=np.zeros_like(P); H[r,c]=1; return c,val(H)
def start(L,rng,noise): 
    X=L+noise*rng.gumbel(size=L.shape); X=np.exp((X-X.max(1,keepdims=True))/2)
    M=X.shape[1]; K=X.shape[0]; col=np.ones(M)*K/M
    for _ in range(50): X/=X.sum(1,keepdims=True); X*=np.minimum(1,1/np.maximum(X.sum(0),1e-12))[None]
    return X/X.sum(1,keepdims=True)
def report(T,G,c,top=(30,100)):
    ok=[G.names[j]==x for x,j in zip(T.names,c)]; sh=[x in set(G.names) for x in T.names]; lab=[(LAB.get(x),LAB.get(G.names[j])) for x,j in zip(T.names,c)]; cl="FBDPIV"; per={k:np.mean([a==b for a,b in lab if a==k and b]) for k in cl if any(a==k and b for a,b in lab)}
    return dict(exact={t:f"{sum(ok[:t])}/{sum(sh[:t])}" for t in top},all=f"{sum(ok)}/{sum(sh)}",classes=round(float(np.mean(list(per.values()))),2),gram=round(float(np.mean([(a=="F")==(b=="F") for a,b in lab if a and b])),2))
def guideset(k):
    P=lambda g:[x for p in sorted(glob.glob(os.path.join(G_,"texts",g))) for x in tess(p)]
    if k=="pliny": return P("pliny_part*.tess")+P("pliny26*.tess")
    if k=="others": return P("celsus*.tess")+P("columella*.tess")+isid(G_+"/texts/isidore17.txt")+isid(G_+"/texts/isidore4.txt")
G_=os.path.dirname(os.path.abspath(__file__))
def run(T,G,starts=12,seed=0,w=1.,noise=2.):
    rng=np.random.default_rng(seed); Q=terms(T,G); L=linear(T,G); R=[solve(Q,L,start(L,rng,noise if s else 0.),w=w) for s in range(starts)]; R.sort(key=lambda z:-z[1]); ig={x:i for i,x in enumerate(G.names)}
    c=np.array([ig.get(x,-1) for x in T.names]); sh=c>=0; H=np.zeros(L.shape); H[np.flatnonzero(sh),c[sh]]=1
    def v(H,rows): return w*sum((A*(H@B@H.T)).sum() for A,B in Q)+(L*H).sum()
    b=np.zeros(L.shape); b[np.arange(len(T.names)),R[0][0]]=1; b[~sh]=0; return R,(round(v(H,sh)),round(v(b,sh)))
if __name__=="__main__":
    tg=target(38000); 
    for K,M in((60,100),(120,200),(200,350)):
        T=S(tg,K)
        for g in("pliny","others"):
            G=S(guideset(g),M); R,(vt,vf)=run(T,G); print(f"target {K} words, guide {g} {G.n} words, {M} kinds: score of truth {vt}, of best found {vf} | best:",report(T,G,R[0][0]),"| start only:",report(T,G,LSA(-linear(T,G))[1]),flush=True)
            if K==60: print("    ",[(x,G.names[j]) for x,j in zip(T.names,R[0][0])][:40])
