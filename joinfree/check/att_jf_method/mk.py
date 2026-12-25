"""fakes: own words of the same 500-word stretch, own joins, same lines; settings/memory as named"""
from cm import *
TAU=np.array((3,5,4,4,6,3))
class Src:
    def __init__(s,L,B=500):
        s.L=L; T=Tx(L); s.T=T; q=collections.Counter(); ca=collections.Counter(); cb=collections.Counter()
        for x in L:
            for a,b in zip(x,x[1:]): q[a[-2:],b[:2]]+=1; ca[a[-2:]]+=1; cb[b[:2]]+=1
        N=sum(ca.values()); ends=sorted({w[-2:] for w in T.ty}); st=sorted({w[:2] for w in T.ty}); s.e=np.array([ends.index(w[-2:]) for w in T.ty]); s.s=np.array([st.index(w[:2]) for w in T.ty]); s.J=np.ones((len(ends),len(st)))
        for i,a in enumerate(ends):
            if a in ca:
                for j,b in enumerate(st): s.J[i,j]=(q[a,b]+.5)/(ca[a]*cb[b]/N+.5)
        s.bl=[]; i=0; st0=np.cumsum([0]+[len(x) for x in L])
        while i<len(L):
            j=i;n=0
            while j<len(L) and n<B: n+=len(L[j]); j+=1
            tk=T.t[st0[i]:st0[j]]; u,c=np.unique(tk,return_counts=True); f=T.t[st0[i:j]]; fw=np.array([(f==z).sum() for z in u])+.02; s.bl.append((i,j,u,c.astype(float),fw)); i=j
def make(S,kind,beta,seed,prep=0.,tau=TAU):
    r=np.random.default_rng(seed); F=S.T.F; N=S.T.N; O=[]; beta=np.broadcast_to(np.asarray(beta,float),(6,)); st=None; hist=[]
    for i,j,u,c,fw in S.bl:
        FU=F[:,u]; cp=np.cumsum(c)/c.sum(); draw=lambda:u[np.searchsorted(cp,r.random())]
        if st is None: st=np.array([F[f,draw()] for f in range(6)])
        for x in S.L[i:j]:
            o=[]
            if kind=="line word": st=F[:,draw()].copy()
            if kind=="line apart": st=np.array([F[f,draw()] for f in range(6)])
            for k in range(len(x)):
                w=(fw if k==0 else c*S.J[S.e[o[-1]],S.s[u]])
                if hist and prep and r.random()<prep:
                    m=hist[-min(len(hist),r.integers(1,4))]; q=N[m,u]; w2=w*q
                    if w2.sum()>0: w=w2
                    z=u[np.searchsorted(np.cumsum(w),r.random()*w.sum())]; o.append(z); hist.append(z); continue
                if kind=="process":
                    for f in range(6):
                        if r.random()<1/tau[f]: st[f]=F[f,draw()]
                elif kind=="jump":
                    if r.random()<1/4: st=F[:,draw()].copy()
                elif kind=="linked":
                    if r.random()<1/2: z=draw(); g=r.random(6)<.5; st[g]=F[g,z]
                elif kind=="memory" and hist: st=F[:,hist[-min(len(hist),r.geometric(1/3))]]
                if kind!="none": w=w*np.exp((beta[:,None]*(FU==st[:,None])).sum(0))
                z=u[np.searchsorted(np.cumsum(w),r.random()*w.sum())]; o.append(z); hist.append(z)
            O.append(o); hist=hist[-20:]
    return O
def words(S,O): return [[str(S.T.ty[z]) for z in x] for x in O]
def quick(S,O,R=12):
    """mean likeness and near share at 1-3, per variable, beyond luck"""
    T=S.T; t=np.array([z for x in O for z in x]); P=inline(T,(1,2,3)); r=np.random.default_rng(9); g=T.strata("250")
    def f(t): return np.mean([np.r_[(T.F[:,t[a]]==T.F[:,t[b]]).mean(1),T.N[t[a],t[b]].mean()] for a,b in P.values()],0)
    o0=np.argsort(g,kind="stable")
    def sh():
        q=np.lexsort((r.random(T.n),g)); y=t.copy(); y[o0]=t[q]; return y
    d=100*(f(t)-np.mean([f(sh()) for _ in range(R)],0)); return d[:6].mean(),d[6],d[:6]
def tune(S,kind,seed,rep=False,pervar=False,log=None):
    goal,gn,gv=quick(S,split(S)); b=np.full(6,.4 if kind in("memory","line word","jump") else .6); p=.02 if rep else 0.
    H=[]
    for it in range(12):
        m,n,v=quick(S,make(S,kind,b,seed+7*it,p))
        g=.8 if it<5 else .4
        if rep: p=float(np.clip(p+g*(gn-n)/100,0,.2))
        if pervar: b=np.clip(b+g*.4*(gv-v),0,4)
        else: b=np.clip(b*np.clip(1+g*(goal-m)/max(goal,.1),.5,1.6),0,4)
        H.append((b.copy(),p))
    b=np.mean([x for x,_ in H[-5:]],0); p=np.mean([x for _,x in H[-5:]]); return b,p
def split(S):
    o=[];i=0
    for x in S.L: o.append(list(S.T.t[i:i+len(x)])); i+=len(x)
    return o
