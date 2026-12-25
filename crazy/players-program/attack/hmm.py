"""lapsing turns: two hidden stocks, chance q of changing player at every word (learnt). q near 1 = strict turns, near 0 = long spells, .5 = no turns.
score = held-out gain over q=.5 with the same kind of model; sheets split in halves. Chance copies: ../common.py (words move inside the line, neighbour habits kept)."""
import sys;sys.path.insert(0,"..")
from base import *
import common as C
from scipy.special import logsumexp
def classes(V,c,mn=12):
    k={};o=np.zeros(len(V),int)
    for i,x in enumerate(V):
        if x: o[i]=k.setdefault(("w",x) if c[i]>=mn else ("r",x[0],x[-1]),len(k)+1)
    return o,len(k)+1
class H:
    def __init__(s,T):
        s.T=T;c=np.bincount(T.w0,minlength=len(T.V));s.cl,s.K=classes(T.V,c); n=np.bincount(T.line);s.B=len(n);s.M=n.max();s.idx=np.full((s.B,s.M),-1)
        st=np.r_[0,np.cumsum(n)]
        for i in range(s.B): s.idx[i,:n[i]]=np.arange(st[i],st[i+1])
        s.lsh=T.sheet[st[:-1]];s.nl=n
    def fb(s,O,b,q,lines):
        """O lines x M classes (0 = silent)"""
        A=np.array([[1-q,q],[q,1-q]]);n,M=O.shape;e=b[:,O].transpose(1,2,0).copy();e[O==0]=1
        a=np.zeros((n,M,2));c=np.zeros((n,M));x=.5*e[:,0];c[:,0]=x.sum(1);a[:,0]=x/c[:,:1]
        for t in range(1,M): x=(a[:,t-1]@A)*e[:,t];c[:,t]=x.sum(1);a[:,t]=x/c[:,t,None]
        return A,e,a,c
    def fit(s,O,seed,it=40,q0=.85,fixq=None):
        r=np.random.default_rng(seed);bg=np.bincount(s.cl[s.T.w0],minlength=s.K).astype(float)+.01;bg[0]=0;bg/=bg.sum();q=q0
        b=bg*np.exp(r.normal(0,.5,(2,s.K)));b/=b.sum(1,keepdims=True);n,M=O.shape;ln=(O>=0)
        end=s_end=None
        for _ in range(it):
            A,e,a,c=s.fb(O,b,q,None);g=np.ones((n,M,2));sw=0.;tot=0.
            for t in range(M-2,-1,-1):
                y=e[:,t+1]*g[:,t+1]/c[:,t+1,None];xi=a[:,t,:,None]*A[None]*y[:,None,:];g[:,t]=(y@A.T)
                k=s.valid[:,t+1]; sw+=xi[k,0,1].sum()+xi[k,1,0].sum();tot+=k.sum()
            G=a*g;q=min(.98,max(.02,sw/tot))
            b=np.array([np.bincount(O.ravel(),G[:,:,z].ravel(),minlength=s.K) for z in(0,1)]);b[:,0]=0
            b+=100*bg;b/=b.sum(1,keepdims=True)
        return b,q
    def __call__(s,w):
        W=s.cl[w];O=np.where(s.idx>=0,W[s.idx],0); qs=[];tot=0;nw=0
        r=np.random.default_rng(9);S=s.lsh.max()+1;h=r.permutation(S)<S//2
        for side in(h,~h):
            tr=side[s.lsh];best=None
            for sd in(0,1,2):
                s.valid=(s.idx>=0)[tr];b,q=s.fit(O[tr],sd);l=np.log(s.fb(O[tr],b,q,None)[3]).sum()
                l0=np.log(s.fb(O[tr],b,.5,None)[3]).sum()
                if q>.5 or best is None:
                    if best is None or best[0]<l-l0 or best[2]<=.5: best=(l-l0,b,q)
            _,b,q=best; te=O[~tr]; tot+=np.log(s.fb(te,b,q,None)[3]).sum()-np.log(s.fb(te,b,.5,None)[3]).sum(); nw+=(te>0).sum(); qs.append(q)
        return (tot/nw*1000 if min(qs)>.5 else min(0,tot/nw*1000)-1e-9),np.mean(qs)
def conv(L): return [(l["sheet"],l["par"],[l["w"]]) for l in L]
def run(name,L,K=19):
    import time;t=time.time();rng=np.random.default_rng(1);T=C.Text(conv(L));w=T.fit(rng,40);h=H(T);o=h(T.w0);T.sweep(w,T.gline,rng,100);N=[]
    for _ in range(K): T.sweep(w,T.gline,rng,25);N.append(h(w))
    n=np.array([x[0] for x in N]);print(f"{name:40s} gain {o[0]:+7.2f} q {o[1]:.2f} | copies {n.mean():+6.2f} sd {n.std():.2f} max {n.max():+.2f} q {np.mean([x[1] for x in N]):.2f} | z {(o[0]-n.mean())/n.std():+5.1f} p {(1+(n>=o[0]).sum())/(K+1):.3f} {time.time()-t:.0f}s",flush=True)
if __name__=="__main__":
    s1,s23=flat(load(Z,"1")),flat(load(Z,"23")); f=load(Z,"23"); g=load(Z,"1")
    Hh=set(np.random.default_rng(3).permutation(sorted(set(s23)))[:len(set(s23))//2]);hA=[x for x in s23 if x in Hh];hB=[x for x in s23 if x not in Hh]
    J=dict(a=("plant 23 quarter lapse",lambda:plant(f,s1,s23,lapse=.25)),b=("plant 1 quarter lapse",lambda:plant(g,s1,s23,lapse=.25)),c=("plant 23 carry 10%",lambda:plant(f,s1,s23,restart=False)),
     d=("plant 1 carry 10%",lambda:plant(g,s1,s23,restart=False)),e=("plant 23 60% apart quarter lapse",lambda:plant(f,s1,s23,own=.6,lapse=.25)),h=("plant 23 random halves 10%",lambda:plant(f,hA,hB)),
     v=("VOYNICH ZL 23",lambda:f),w=("VOYNICH ZL 1",lambda:g),x=("VOYNICH IT 23",lambda:load(I,"23")),y=("VOYNICH IT 1",lambda:load(I,"1")))
    for k in sys.argv[1]: run(J[k][0],J[k][1](),int(sys.argv[2]))
