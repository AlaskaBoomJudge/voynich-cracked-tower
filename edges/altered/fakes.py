"""Planted fakes. Words come from the same page and place class; order is new, so nothing about body-after-ending survives except what is planted."""
import numpy as np
from lib import *
def simmat(U):
    m=max(map(len,U)); n=len(U); ln=np.array([len(u) for u in U])
    A=np.zeros((n,m),np.uint8); Z=np.zeros((n,m),np.uint8)
    for i,u in enumerate(U): b=u.encode(); A[i,:len(b)]=list(b); Z[i,:len(b)]=list(b[::-1])
    out=np.zeros((n,n),np.float32)
    for i in range(n):
        lm=np.minimum(ln,ln[i]); p=np.cumprod(A==A[i],1).sum(1); q=np.cumprod(Z==Z[i],1).sum(1); out[i]=np.minimum(np.minimum(p,lm)+np.minimum(q,lm),lm)/np.maximum(ln,ln[i])
    return out
class Maker:
    def __init__(s,D):
        s.D=D; w=D["w"]; s.N=len(w); s.ok=np.array([bool(x) for x in w])
        s.con=np.zeros(s.N,bool); s.con[1:]=(D["brk"][1:]==0)&(D["i"][1:]>0)
        s.U=sorted(set(w[s.ok])); s.bod=[split1(u)[1] for u in s.U]
        s.V=sorted(set(s.U)|set(s.bod)|{"q"+b for b in s.bod if b[:1]=="o"}|{a+split2(u)[1] for u in s.U for a in("","o","y","qo")}); s.id={u:i for i,u in enumerate(s.V)}
        s.t=np.array([s.id[x] if x else -1 for x in w]); s.sim=None
        s.b1=np.array([s.id[split1(u)[1]] for u in s.V if 1] if all(split1(u)[1] in s.id for u in s.V) else [s.id.get(split1(u)[1],i) for i,u in enumerate(s.V)])
        s.e=np.array([{"y":0,"l":1,"o":2}[ecls(u)] for u in s.V])
        i,n=D["i"],D["n"]; s.pc=np.where(i==0,0,np.where(i==n-1,1,2))+3*D["top"]
        s.pool={}; s.gp={}
        for c in set(s.pc):
            m=(s.pc==c)&s.ok; s.gp[c]=s.t[m]
            for p in set(D["page"]): 
                x=s.t[m&(D["page"]==p)]; s.pool[c,p]=x if len(x)>=8 else s.gp[c]
        s.E=np.full(s.N,3); c=np.where(s.con)[0]; s.E[c]=np.where(s.t[c-1]>=0,s.e[s.t[c-1]],3)
        s.fit_q(); s.fit_op()
    def groups(s,kind):
        k=[ (u[:1] if kind=="choose" else split1(u)[1][:1] if kind=="alter" else split2(u)[1][:1]) for u in s.V]
        u,g=np.unique(k,return_inverse=True); return g,len(u)
    def fit_q(s):
        D=s.D; ob=np.array([t>=0 and s.V[s.b1[t]][:1]=="o" for t in s.t]); ix=np.where(ob)[0]; q=np.array([s.V[t][0]=="q" for t in s.t[ix]],float)
        cols=[s.b1[s.t[ix]],s.E[ix],np.unique(D["page"].astype(str),return_inverse=True)[1][ix],s.pc[ix]]; X=[]; lam=[]; s.off=[]; k=0
        for c,l in zip(cols,(1.,.05,2.,.5)): m=c.max()+1; M=np.zeros((len(ix),m)); M[np.arange(len(ix)),c]=1; X.append(M); lam+=[l]*m; s.off.append(k); k+=m
        X=np.hstack(X); u=X.sum(0)>0; X=X[:,u]; lam=np.array(lam)[u]; b=np.zeros(X.shape[1])
        for _ in range(12): p=1/(1+np.exp(-X@b)); W=p*(1-p); b+=np.linalg.solve((X*W[:,None]).T@X+np.diag(lam),X.T@(q-p)-lam*b)
        s.beta=np.zeros(k); s.beta[u]=b; s.pg=np.unique(D["page"].astype(str),return_inverse=True)[1]
    def fit_op(s):
        s.ops=["","o","y","qo","q","qy"]; sq=[split2(s.V[t]) if t>=0 else None for t in s.t]; bs=sorted({x[1] for x in sq if x}); s.bi2={b:i for i,b in enumerate(bs)}; gs=sorted({b[0] for b in bs}); gi={g:i for i,g in enumerate(gs)}
        A=np.zeros((len(bs),4,6))
        for x,e in zip(sq,s.E):
            if x: A[s.bi2[x[1]],e,s.ops.index(x[0])]+=1
        G=np.zeros((len(gs),4,6)); gb=np.array([gi[b[0]] for b in bs]); np.add.at(G,gb,A); PG=(G+.2)/(G+.2).sum(2,keepdims=True)
        exp=(A.sum(2)[:,:,None]*PG[gb]).sum(1); R=(A.sum(1)+2)/(exp+2); s.PO=PG[gb]*R[:,None,:]; s.PO/=s.PO.sum(2,keepdims=True)
    def make(s,kind,logf,gam,rng,M=40):
        if gam and s.sim is None: s.sim=simmat(s.V)
        g,_=s.G[kind]; mix=kind=="mix"; lfC=logf; out=np.full(s.N,-1); Es=np.full(s.N,3); D=s.D; prev=-1
        if mix: lfC,lfA=logf; gC,_=s.G["choose"]; gA,_=s.G["alter"]
        R=rng.random((s.N,4)); 
        for n in range(s.N):
            if not s.ok[n]: prev=-1; continue
            if not s.con[n]: prev=-1
            c=s.pc[n]; P=s.pool[c,D["page"][n]]; Q=s.gp[c]; k=rng.integers(0,1<<30,M); cand=P[k%len(P)]; m=int(M*.3); cand=np.concatenate([cand[m:],Q[k[:m]%len(Q)]])
            e=s.e[prev] if prev>=0 else 3; Es[n]=e
            kd=kind if not mix else ("choose" if R[n,0]<.5 else "alter")
            lf=(lfC if kd=="choose" else lfA)[e] if mix else logf[e]; gg=(gC if kd=="choose" else gA) if mix else g
            w=lf[gg[cand]]
            if gam and prev>=0: w=w+gam*s.sim[prev][cand]
            cw=np.cumsum(np.exp(w)); t=cand[min(np.searchsorted(cw,R[n,1]*cw[-1]),M-1)]
            if kd=="alter" and s.V[s.b1[t]][:1]=="o":
                b=s.b1[t]; x=s.beta[s.off[0]+b]+s.beta[s.off[1]+e]+s.beta[s.off[2]+s.pg[n]]+s.beta[s.off[3]+c]; t=b if R[n,2]>1/(1+np.exp(-x)) else s.id["q"+s.V[b]]
            if kd=="alter3":
                b=split2(s.V[t])[1]; po=np.cumsum(s.PO[s.bi2[b],e]); o=s.ops[min(np.searchsorted(po,R[n,2]),5)]; u=o+b; t=s.id.get(u,t)
            out[n]=t; prev=t
        return out,Es
    def tune(s,kind,gam,rng,its=6):
        if not hasattr(s,"G"): s.G={k:s.groups(k) for k in("choose","alter","alter3")}; s.G["mix"]=s.G["choose"]
        if kind=="mix": return (s.tune("choose",gam,rng,its),s.tune("alter",gam,rng,its))
        g,K=s.G[kind]; m=s.ok&(s.E<3); T=np.zeros((4,K)); np.add.at(T,(s.E[m],g[s.t[m]]),1); lf=np.zeros((4,K))
        for _ in range(its):
            o,Es=s.make(kind,lf,gam,rng); F=np.zeros((4,K)); mm=s.ok&(Es<3); np.add.at(F,(Es[mm],g[o[mm]]),1)
            lf[:3]+=np.log((T[:3]+1)/(T[:3]+1).sum(1,keepdims=True))-np.log((F[:3]+1)/(F[:3]+1).sum(1,keepdims=True)); lf=np.clip(lf,-4,4)
        return lf
    def asD(s,o): D=dict(s.D); D["w"]=np.array([s.V[t] if t>=0 else "" for t in o],object); return D
    def neigh(s,t):
        """likeness of next-door words minus that of random words of the same page"""
        if s.sim is None: s.sim=simmat(s.V)
        c=np.where(s.con&s.ok)[0]; c=c[s.ok[c-1]]; a=s.sim[t[c-1],t[c]].mean(); r=np.random.default_rng(1); b=[]
        for p in set(s.D["page"]): x=t[(s.D["page"]==p)&s.ok]; b.append((s.sim[r.permutation(np.repeat(x,5)),np.repeat(x,5)].mean(),len(x)))
        b=np.array(b); return a-(b[:,0]*b[:,1]).sum()/b[:,1].sum()
