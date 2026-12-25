"""Compact habit model that can be run forward line by line (for simulated books)."""
from base import *
FV="CSoqadylkrstpmTKPFfg"; FI={c:i for i,c in enumerate(FV)}
class Book:
    def __init__(s,P,mn=12):
        s.P=P; rows=[];s.pg=[]
        for pi,(n,L) in enumerate(P):
            for i,l in enumerate(L): rows.append((pi,i,l))
        s.n=len(rows); s.page=np.array([r[0] for r in rows]); s.li=np.array([r[1] for r in rows]); s.read=np.array([r[2]["s"] is not None for r in rows]); s.S=np.array([ST.index(r[2]["s"]) if r[2]["s"] else 0 for r in rows])
        s.H=np.array([int(META[P[r[0]][0]]["H"])-1 for r in rows]); s.f0=np.array([FI.get(r[2]["w"][0][0],len(FV)) for r in rows]); s.r1=np.array([FI.get(r[2]["r"][0],len(FV)) if s.read[i] else 0 for i,r in enumerate(rows)])
        s.top=np.array([r[2]["top"] for r in rows]); s.g=np.array([str(sheet(P[p][0])) for p in s.page]); s.sh=np.unique(s.g)
        D=[]
        for (pi,i,l) in rows:
            r=l["r"]; n=P[pi][0]; me=META[n]; L=P[pi][1]
            if l["s"] is None: D.append({}); continue
            k=0
            while not L[i-k]["top"] and i-k>0: k+=1
            d={"1"+r[0]:1,"2"+r[:2]:1,"w"+r:1,f"n{min(len(r),9)}":1,"l"+r[-1]:1,"H"+me["H"]:1,"I"+me.get("I","?"):1,"L"+me.get("L","?"):1,"H"+me["H"]+r[0]:1,f"k{min(k,5)}":1,f"m{min(i//3,7)}":1}
            if l["end"]: d["end"]=1
            for c in set(r[1:]): d["c"+c]=1
            x=l["w"][1:]; d["sg"]=sum(map(len,x))/30; d[f"N{min(len(x),12)}"]=1
            if x: d["sf"+x[0][0]]=1; d["sw"+x[0]]=1
            if i: a=L[i-1]; d["al"+a["w"][-1][-1]]=1; d["same"]=float(a["r"][:1]==r[0])
            D.append(d)
        s.X,_=mat(D,mn); s.at={}
        for j in range(s.li.max()+1): s.at[j]=np.flatnonzero(s.li==j)
        s.nf=len(FV)+1; s.up=np.where(s.li>0,np.arange(s.n)-1,-1); s.up2=np.where(s.li>1,np.arange(s.n)-2,-1)
        s.rc=np.array([{"C":0,"S":1,"o":2,"a":3,"k":4,"t":4}.get(FV[x] if x<len(FV) else "?",5) for x in s.r1])
    def first(s,S): # first sign written, given states
        a=np.array([0]+[FI[c] for c in A]); return np.where(s.read&(S>0),a[S],np.where(s.read,s.r1,s.f0))
    def dyn(s,S,i,cnt):
        """features that depend on earlier states, rows i; cnt = running counts per page (pages x 7)"""
        n=len(i); f=s.first_; u=s.up[i]; v=s.up2[i]; o=[]
        def oh(x,k,ok): Z=np.zeros((n,k)); Z[np.arange(n)[ok],x[ok]]=1; return Z
        fu=np.where(u>=0,f[u],0); o.append(oh(fu,s.nf,u>=0)); o.append(oh(np.where(s.top[u],7,S[u]),8,u>=0)); fv=np.where(v>=0,f[v],0); o.append(oh(fv,s.nf,v>=0))
        c=cnt[s.page[i]]; o.append(2*c/(c.sum(1,keepdims=True)+3)); o.append(1/(1+c.sum(1,keepdims=True)))
        o.append(oh(s.H[i]*s.nf+fu,3*s.nf,u>=0)); o.append(oh(s.rc[i]*s.nf+fu,6*s.nf,u>=0)); return np.hstack(o)
    def full(s,S):
        s.first_=s.first(S); cnt=np.zeros((len(s.P),7)); C=np.zeros((s.n,7)); oh=np.eye(7)[S]*s.read[:,None]
        c=np.cumsum(oh,0)-oh; st=np.zeros(len(s.P),int); st[s.page[::-1]]=np.arange(s.n)[::-1]; C=c-c[st[s.page]]
        class Q:  # let dyn index by row
            pass
        i=np.arange(s.n); pg=s.page; s.page=i; D=s.dyn(S,i,C); s.page=pg; return np.hstack([s.X,D])
    def simulate(s,th,rng,extra=None,hook=None):
        S=np.zeros(s.n,int); cnt=np.zeros((len(s.P),7)); s.first_=s.first(S)
        B=th.reshape(-1,7); PR=np.zeros((s.n,7))
        for j in sorted(s.at):
            i=s.at[j]; i=i[s.read[i]]
            if len(i)==0: continue
            Z=np.hstack([s.X[i],s.dyn(S,i,cnt)])@B[:-1]+B[-1]
            if extra is not None: Z=Z+extra[i]
            p=np.exp(Z-Z.max(1,keepdims=True)); p/=p.sum(1,keepdims=True); PR[i]=p
            x=(p.cumsum(1)>rng.random((len(i),1))).argmax(1)
            if hook is not None: x=hook(i,x,p)
            S[i]=x; s.first_[i]=np.where(x>0,np.array([0]+[FI[c] for c in A])[x],s.r1[i]); cnt[s.page[i],x]+=1
        return S,PR
    def fitall(s,S,lam=8.):
        X=s.full(S)[s.read]; return fit(X,S[s.read],np.ones(s.read.sum()),7,lam)
    def crossp(s,S,lam=8.,seed=0,nf=5):
        X=s.full(S); f=dict(zip(s.sh,np.random.default_rng(seed).permutation(len(s.sh))%nf)); f=np.array([f[x] for x in s.g]); P=np.zeros((s.n,7)); th=None
        for k in range(nf):
            a=(f!=k)&s.read; b=f==k; th=fit(X[a],S[a],np.ones(a.sum()),7,lam,th,it=60); P[b]=prob(th,X[b],7)
        return P
if __name__=="__main__":
    import time
    for src in ("ZL","IT"):
        B=Book(build(src)); print(src,B.X.shape,B.full(B.S).shape); rd=B.read; add=rd&(B.S>0)
        for lam in (3,8,20,50):
            t=time.time(); P=B.crossp(B.S,lam); L=-np.log2(P[np.arange(B.n),B.S]); W=P[:,1:]/P[:,1:].sum(1,keepdims=True); w=-np.log2(W[np.arange(B.n),np.maximum(B.S-1,0)]); q=np.bincount(B.S[rd])/rd.sum(); e=-(P*np.log2(P)).sum(1)
            print(" ridge",lam,"bits per line %.3f (shares only %.3f; model's own expectation %.3f), which-sign bits per added sign %.3f  %.1fs"%(L[rd].mean(),-(q*np.log2(q)).sum(),e[rd].mean(),w[add].mean(),time.time()-t))
        th=B.fitall(B.S); r=np.random.default_rng(0)
        for _ in range(3): t=time.time(); S,PR=B.simulate(th,r); t1=time.time()-t; P=B.crossp(S); print("  simulated: held-out bits per line %.3f"%-np.log2(P[np.arange(B.n),S])[rd].mean(),"states",np.bincount(S[rd]),"real",np.bincount(B.S[rd]),"%.2fs + %.1fs"%(t1,time.time()-t-t1))
