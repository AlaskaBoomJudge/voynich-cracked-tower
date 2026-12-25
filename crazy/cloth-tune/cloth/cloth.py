import sys,os,re,random
from collections import Counter
import numpy as np
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
import load
D=6;BL=6;DM=D+BL-1
def grids(P):
    """four versions: list per page of rows; a row is a list of cells, None = blank"""
    out=[]
    for kind in("signs","signs+space","runs","words"):
        G=[]
        for p in P:
            rows=[]
            for w,t,c in zip(p["lines"],p["top"],p["cut"]):
                r=[]
                for j,x in enumerate(w):
                    bad=t or j==0 or j>=c or j==len(w)-1
                    y=re.sub(r"(e|i)\1+",lambda m:m[0][0],x) if kind=="runs" else x
                    cs=[x] if kind=="words" else list(y)+([" "] if kind=="signs+space" else [])
                    r+=[None if bad or "?" in q else q for q in cs]
                rows.append(r)
            G.append(rows)
        out.append((kind,G))
    return out
def field(G,U):
    """K[line,d-1,u+U] = summed weighted agreement between a line and the one d below, slid by u"""
    c=Counter(x for g in G for r in g for x in r if x is not None);n=sum(c.values())
    if n==0: raise ValueError("empty")
    lim=0.005*n if len(c)<60 else 3
    keep=[a for a in c if c[a]>=lim];code={a:i+1 for i,a in enumerate(keep)}
    p=np.zeros(len(keep)+2);
    for a in c: p[code.get(a,len(keep)+1)]+=c[a]/n
    w=np.minimum(1/np.maximum(p,1e-9),1/ (0.01 if len(c)<60 else 0.002));w[0]=0;w[-1]=0
    rows=[r for g in G for r in g];pg=np.array([i for i,g in enumerate(G) for r in g])
    W=max(map(len,rows))+2*U;X=np.zeros((len(rows)+DM,W),np.int16)
    for i,r in enumerate(rows): X[i,U:U+len(r)]=[0 if a is None else code.get(a,len(keep)+1) for a in r]
    pg=np.concatenate([pg,-np.ones(DM,int)]);N=len(rows);K=np.zeros((N,DM,2*U+1),np.float32)
    base=float((w*p*p).sum())
    for d in range(1,DM+1):
        ok=pg[:N]==pg[d:N+d]
        for u in range(-U,U+1):
            A=X[:N,max(0,-u):W-max(0,u)];B=X[d:N+d,max(0,u):W-max(0,-u)]
            K[:,d-1,u+U]=((A==B)*w[A]-base*((A>0)&(B>0))).sum(1)*ok
    return K,pg[:N]
def stats(M,S):
    """M[d,s] wide by 4 either side -> single cells and slants"""
    q=np.cumsum(np.concatenate([np.zeros((D,1)),M],1),1);T=M[:,4:-4]-((q[:,9:]-q[:,:-9])-M[:,4:-4])/8
    c=T.shape[1]//2;o=[T[:,c-S:c+S+1].ravel()]
    o.append(np.array([sum(T[d-1,c+k*d] for d in range(1,D+1)) for k in range(-3,4)]))
    return np.concatenate(o)
def names(S): return [f"{d} down {s:+d}" for d in range(1,D+1) for s in range(-S,S+1)]+[f"slant {k:+d}" for k in range(-3,4)]
def run(P,B=1000,seed=1,detail=False):
    r=np.random.default_rng(seed);OBS=[];SL=[];SW=[];NM=[];per=[]
    sheets=[p["sheet"] for p in P]
    for kind,G in grids(P):
        S,J=(3,2) if kind=="words" else (8,4);R=3*D+4;U=R+2*J;C=U
        K,pg=field(G,U);N=len(K);u=np.arange(-R,R+1)
        ob=stats(K[:,:D,C-R:C+R+1].sum(0),S);OBS.append(ob);NM+=[kind+": "+x for x in names(S)]
        if detail:
            sh=np.array([sheets[i] for i in pg]);per.append(np.array([stats(K[sh==x][:,:D,C-R:C+R+1].sum(0),S) for x in sorted(set(sheets))]))
        a=np.zeros((B,len(ob)));b=np.zeros((B,len(ob)))
        first=np.r_[True,pg[1:]!=pg[:-1]];st=np.maximum.accumulate(np.where(first,np.arange(N),0));pos=np.arange(N)-st
        rr=np.random.default_rng(seed+7)      # same slides and swaps in every grid
        for t in range(B):
            dl=rr.integers(-4,5,N+D);
            if J==2: dl=np.clip(np.round(dl/2),-2,2).astype(int)
            M=np.zeros((D,2*R+1))
            for d in range(D):
                g=dl[d+1:N+d+1]-dl[:N]
                for v in range(-2*J,2*J+1): M[d]+=K[g==v,d,C-R+v:C+R+1+v].sum(0)
            a[t]=stats(M,S)
            bl=st*1000+(pos+rr.integers(0,BL))//BL
            perm=np.lexsort((rr.random(N),bl))       # perm[i] = line now standing at place i
            M=np.zeros((D,2*R+1))
            for d in range(D):
                x=perm[:N-d-1];y=perm[d+1:];ok=pg[x]==pg[y];x=x[ok];y=y[ok];f=x<y;e=y-x
                g1=f&(e<=DM);g2=~f&(-e<=DM)
                M[d]+=K[x[g1],e[g1]-1,C-R:C+R+1].sum(0)+K[y[g2],-e[g2]-1,C-R:C+R+1].sum(0)[::-1]
            b[t]=stats(M,S)
        SL.append(a);SW.append(b)
    ob=np.concatenate(OBS);res=[];zz=[]
    for X in(SL,SW):
        X=np.concatenate(X,1);m,s=X.mean(0),X.std(0)+1e-9;z=(ob-m)/s;mx=((X-m)/s).max(1);zz.append(z);res.append((mx,z))
    z=np.minimum(*zz);i=int(z.argmax())            # score: largest excess that beats both chances
    ps=[(1+(mx>=z[i]).sum())/(B+1) for mx,_ in res]
    o=dict(z=float(z[i]),p=max(ps),where=NM[i])
    if detail:
        pp=np.concatenate(per,1)-np.concatenate(SL,1).mean(0)/len(set(sheets));o["sheets"]=float((pp[:,i]>0).mean())
        o["top"]=[(NM[j],round(float(z[j]),2)) for j in np.argsort(-z)[:5]]
        o["slants"]={NM[j]:round(float(z[j]),2) for j in range(len(z)) if "slant" in NM[j] and ("signs:" in NM[j] or "words" in NM[j])}
    return o
def plant(P,share,d,k,r):
    """each sign cell, with chance share, is the cell d rows up and k*d steps to the left (word lengths stay)"""
    Q=[]
    for p in P:
        L=[]
        for w in p["lines"]:
            s=list("".join(w));i=len(L)
            if i>=d:
                up="".join(L[i-d])
                for c in range(len(s)):
                    if 0<=c-int(k*d)<len(up) and r.random()<share: s[c]=up[c-int(k*d)]
            o=[];q=0
            for x in w: o.append("".join(s[q:q+len(x)]));q+=len(x)
            L.append(o)
        Q.append({**p,"lines":L})
    return Q
def tile(P,share,r,h=5,wd=11):
    Q=[]
    for p in P:
        al=[c for l in p["lines"] for x in l for c in x];T=[[r.choice(al) for _ in range(wd)] for _ in range(h)];L=[]
        for i,w in enumerate(p["lines"]):
            q=0;o=[]
            for x in w: o.append("".join(T[i%h][(q+c)%wd] if r.random()<share else ch for c,ch in enumerate(x)));q+=len(x)
            L.append(o)
        Q.append({**p,"lines":L})
    return Q
