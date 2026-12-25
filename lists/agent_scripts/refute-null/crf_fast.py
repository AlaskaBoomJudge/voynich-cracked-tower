import os
os.environ.setdefault("OPENBLAS_NUM_THREADS","1")
from lib import *
from scipy.optimize import minimize
from collections import Counter
# ---------- classes
def mk(S):
    c=Counter(w for s in S for w in s.w); top={w for w,_ in c.most_common(100)}; top40={w for w,_ in c.most_common(40)}
    u=units
    C=dict(f1=lambda w:u(w)[0],l1=lambda w:u(w)[-1],f2=lambda w:u(w)[:2],l2=lambda w:u(w)[-2:],fl=lambda w:u(w)[0]+u(w)[-1],
      ln=lambda w:str(min(len(w),9)),wd=lambda w:w if w in top else "~",w4=lambda w:w if w in top40 else "~",
      tl=lambda w:("t" if re.search("[ktpf]",w) else "-")+("c" if re.search("[cs]h",w) else "-")+("i" if "i" in w else "-")+("q" if w[0]=="q" else "-"),
      f2l2=lambda w:u(w)[:2]+"."+u(w)[-2:])
    return C
TEMPL=[("f1","f1"),("l1","f1"),("l2","f2"),("fl","fl"),("f2","f2"),("l2","l2"),("ln","ln"),("wd","wd"),("w4","f2"),("l2","w4"),("tl","tl"),("w4","fl"),("fl","w4"),("tl","fl"),("fl","tl")]
UN=["f1","l1","f2","l2","wd","ln","tl"]
DENSE=[lambda a,b:like(a,b),lambda a,b:float(a==b),lambda a,b:float(units(a)[0]==units(b)[0]),lambda a,b:float(units(a)[-1]==units(b)[-1]),lambda a,b:max(0,like(a,b)-.6),lambda a,b:float(units(a)[1:]==units(b)[1:]),lambda a,b:float(units(a)[:-1]==units(b)[:-1])]
def posb(k,n):   # k = 0-based place in full line, n = words in line : several buckets
    return [f"s{min(k,8)}",f"e{min(n-1-k,5)}",f"p{k%2}"]
class Model:
    def __init__(m,S,maxn,templ=TEMPL,un=UN,dense=DENSE,pos=True,minc=8,lexS=None):
        """S: stretches. builds index arrays."""
        m.C=mk(lexS or S); m.templ=templ; m.un=un if pos else []; m.dense=dense; m.minc=minc; m.ids=[{} for _ in templ]; m.uids=[{} for _ in m.un]
        m.off=None
        # vocab for tables fixed from lexS words with class count>=minc, others -> '_'
        W=[w for s in (lexS or S) for w in s.w]; m.voc={}
        for k,f in m.C.items():
            c=Counter(map(f,W)); m.voc[k]={x:i+1 for i,(x,v) in enumerate(c.most_common()) if v>=minc}
        o=0; m.sh=[]
        for A,B in templ:
            a,b=2*(len(m.voc[A])+1)+1,2*(len(m.voc[B])+1)+1; m.sh.append((o,a,b)); o+=a*b
        m.ush=[]; m.P={}
        for i in range(9): m.P[f"s{i}"]=i
        for i in range(6): m.P[f"e{i}"]=9+i
        for i in range(2): m.P[f"p{i}"]=15+i
        for A in m.un: a=len(m.voc[A])+1; m.ush.append((o,a)); o+=a*17
        m.do=o; o+=len(dense); m.np=o; m.cache={}
        m.groups=m.prep(S,maxn)
    def cid(m,k,w,edge):
        if w=="?": return 2*(len(m.voc[k])+1)
        i=m.voc[k].get(m.C[k](w),0); return i+(len(m.voc[k])+1 if edge else 0)
    def allid(m,w,edge):
        r=m.cache.get((w,edge))
        if r is None: r=m.cache[w,edge]=([m.cid(A,w,edge) for A,B in m.templ],[m.cid(B,w,edge) for A,B in m.templ],[0 if w=="?" else m.voc[A].get(m.C[A](w),0) for A in m.un])
        return r
    def prep(m,S,maxn):
        G=collections.defaultdict(list)
        for si,s in enumerate(S):
            n=len(s.w); k=math.ceil(n/maxn); cuts=[round(i*n/k) for i in range(k+1)]
            for a,b in zip(cuts,cuts[1:]):
                if b-a<2: continue
                G[b-a].append((s,a,b))
        out=[]
        for n,L in sorted(G.items()):
            bs=400 if n<=8 else 150 if n<=10 else 60
            for z in range(0,len(L),bs):
                Q=L[z:z+bs]; N=len(Q); g=St(); g.n=n; g.N=N; g.src=Q
                pid=np.zeros((N,n+2,n+2,len(m.templ)),np.int32); den=np.zeros((N,n+2,n+2,len(m.dense)),np.float32); uid=np.zeros((N,n,n,len(m.un)*3),np.int32)
                g.words=[]; 
                for q,(s,a,b) in enumerate(Q):
                    w=s.w[a:b]; l=s.w[a-1] if a else s.left; r=s.w[b] if b<len(s.w) else s.right; le=a==0 and s.pos==1; re_=b==len(s.w) and s.pos+len(s.w)==s.nline-1
                    X=[(x,False) for x in w]+[(l,le),(r,re_)]; g.words.append(w); I=[m.allid(*x) for x in X]
                    for i in range(n+2):
                        for j in range(n+2):
                            if i==j or i==n+1 or j==n: continue
                            pid[q,i,j]=[o+I[i][0][t]*B+I[j][1][t] for t,(o,A,B) in enumerate(m.sh)]
                            if X[i][0]!="?" and X[j][0]!="?" and not X[i][1] and not X[j][1]: den[q,i,j]=[f(X[i][0],X[j][0]) for f in m.dense]
                    for i in range(n):
                        for k_ in range(n):
                            pb=posb(s.pos+a+k_,s.nline); uid[q,i,k_]=[o+I[i][2][t]*17+m.P[p] for t,(o,A) in enumerate(m.ush) for p in pb]
                g.pid,g.den,g.uid=pid,den,uid; out.append(g)
        return out
    def obs(m,groups):
        """observed feature counts"""
        c=np.zeros(m.np)
        for g in groups:
            n=g.n; seq=[n]+list(range(n))+[n+1]
            for i,j in zip(seq,seq[1:]):
                if g.pid.shape[3]: np.add.at(c,g.pid[:,i,j].ravel(),1)
                c[m.do:]+=g.den[:,i,j].sum(0)
            for i in range(n):
                if g.uid.shape[3]: np.add.at(c,g.uid[:,i,i].ravel(),1)
        return c
    def W(m,g,th):
        w=th[g.pid].sum(-1)+(g.den@th[m.do:].astype(np.float32) if len(m.dense) else 0); u=th[g.uid].sum(-1) if g.uid.shape[3] else np.zeros((g.N,g.n,g.n)); return w,u
MASK={}
def masks(n):
    if n not in MASK:
        a=np.arange(1<<n); pc=np.array([bin(x).count("1") for x in a]); MASK[n]=(pc,[[a[(pc==k)&((a>>i)&1==1)] for i in range(n)] for k in range(n+1)])
    return MASK[n]
def forward(w,u):
    N,n=u.shape[:2]; pc,M=masks(n); F=np.zeros((N,1<<n,n)); ew=np.exp(w); eu=np.exp(u)
    for i in range(n): F[:,1<<i,i]=ew[:,n,i]*eu[:,i,0]
    for k in range(2,n+1):
        for a in range(n):
            I=M[k][a]; F[:,I,a]=np.matmul(F[:,I^(1<<a),:],ew[:,:n,a,None])[...,0]*eu[:,a,k-1][:,None]
    Z=(F[:,-1]*ew[:,:n,n+1]).sum(1); return F,Z,ew,eu
def backward(ew,eu):
    N,n=eu.shape[:2]; pc,M=masks(n); B=np.zeros((N,1<<n,n)); full=(1<<n)-1; B[:,full,:]=ew[:,:n,n+1]
    # B[S,a], a in S ; compute via T[S,b]=u(b,|S|)*B[S|b,b] for b not in S
    a_=np.arange(1<<n)
    for k in range(n-1,0,-1):
        I=a_[pc==k]; T=np.zeros((N,len(I),n))
        for b in range(n):
            ok=((I>>b)&1)==0; T[:,ok,b]=B[:,I[ok]|(1<<b),b]*eu[:,b,k][:,None]
        B[:,I,:]=np.matmul(T,ew[:,:n,:n].transpose(0,2,1))*((I[:,None]>>np.arange(n))&1)
    return B
def nll(th,m,groups,ob,lam,grad=True):
    L=0; g_=np.zeros(m.np)
    for g in groups:
        w,u=m.W(g,th); n=g.n; F,Z,ew,eu=forward(w,u); L+=np.log(Z).sum()
        if not grad: continue
        B=backward(ew,eu); N=g.N; P=np.zeros((N,n+2,n+2)); a_=np.arange(1<<n); pc,M=masks(n); U=np.zeros((N,n,n)); iz=1/Z
        for b in range(n):
            I=a_[((a_>>b)&1)==0][1:]; q=B[:,I|(1<<b),b]*eu[:,b,:][:,pc[I]]
            P[:,:n,b]=np.matmul(q[:,None,:],F[:,I,:])[:,0]*ew[:,:n,b]*iz[:,None]
            P[:,n,b]=F[:,1<<b,b]*B[:,1<<b,b]*iz; P[:,b,n+1]=F[:,-1,b]*ew[:,b,n+1]*iz
            for k in range(1,n+1): J=M[k][b]; U[:,b,k-1]=(F[:,J,b]*B[:,J,b]).sum(1)*iz
        for t in range(g.pid.shape[3]):
            o,A,B_=m.sh[t]; a0=0 if t==0 else o; g_[a0:o+A*B_]+=np.bincount(np.maximum(g.pid[...,t]-a0,0).ravel(),(P*(g.pid[...,t]>=a0)).ravel(),o+A*B_-a0)
        if g.uid.shape[3]:
            u0=m.ush[0][0]; g_[u0:m.do]+=np.bincount((g.uid-u0).ravel(),np.repeat(U.ravel(),g.uid.shape[3]),m.do-u0)
        if len(m.dense): g_[m.do:]+=np.einsum("nij,nijd->d",P,g.den)
    v=L-ob@th+.5*(lam*th*th).sum(); return (v,g_-ob+lam*th) if grad else v
def fit(m,groups,lam=5.,it=60,x0=None):
    ob=m.obs(groups); l=np.full(m.np,float(lam)); l[m.do:]=.5
    r=minimize(nll,np.zeros(m.np) if x0 is None else x0,(m,groups,ob,l),jac=True,method="L-BFGS-B",options=dict(maxiter=it)); return r.x
def sample(m,g,th,M,rng,scale=1.):
    w,u=m.W(g,th*scale); F,Z,ew,eu=forward(w,u); n,N=g.n,g.N; out=np.zeros((N,M,n),np.int64); S=np.full((N,M),(1<<n)-1); ix=np.arange(N)[:,None]
    p=np.repeat((F[:,-1]*ew[:,:n,n+1])[:,None],M,1)
    for k in range(n-1,-1,-1):
        c=p.cumsum(-1); r=rng.random((N,M,1))*c[...,-1:]; a=(c<r).sum(-1).clip(0,n-1); out[...,k]=a; S=S^(1<<a)
        if k: p=F[ix,S]*ew[:,:n,:n].transpose(0,2,1)[ix,a]
    return out
