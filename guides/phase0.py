import sys,os
for _v in("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"): os.environ[_v]="2"
import numpy as np,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from load import *; from labels import LAB
class Txt:
    def __init__(s,S,rng=None,mn=20,feat=600,dim=100,shuffle=False):
        W=[w for _,x in S for w in x]; s.sec=np.array([i for i,(_,x) in enumerate(S) for _ in x]); s.pos=np.array([j/max(1,len(x)-1) for _,x in S for j in range(len(x))]); s.idx=np.array([j for _,x in S for j in range(len(x))]); s.types,w=np.unique(W,return_inverse=True)
        if shuffle:
            for q in np.unique(s.sec): i=np.flatnonzero(s.sec==q); w[i]=w[rng.permutation(i)]
        c=np.bincount(w); s.T=np.flatnonzero(c>=mn); s.T=s.T[np.argsort(-c[s.T])]; s.c=c[s.T]; s.names=[s.types[t] for t in s.T]; n=len(w); K=len(s.T); ix=np.full(len(c),-1); ix[s.T]=np.arange(K); u=ix[w]
        F=np.argsort(-c)[:feat]; fi=np.full(len(c),-1); fi[F]=np.arange(len(F)); nF=len(F); M=np.zeros((K,4*nF))
        for d in(-3,-2,-1,1,2,3):
            a=np.arange(max(0,-d),min(n,n-d)); b=a+d; ok=(s.sec[a]==s.sec[b])&(u[a]>=0)&(fi[w[b]]>=0); a,b=a[ok],b[ok]; blk=(0 if d==-1 else 1) if abs(d)==1 else (2 if d<0 else 3); np.add.at(M,(u[a],blk*nF+fi[w[b]]),1)
        B=[]
        for k in range(4):
            X=M[:,k*nF:(k+1)*nF]; e=X.sum(1,keepdims=True)@X.sum(0,keepdims=True)/max(1,X.sum()); B.append(np.maximum(0,np.log((X+1e-9)/np.maximum(e,1e-9)))*(X>0)*np.minimum(1,X/2))
        U,S_,_=np.linalg.svd(np.hstack(B),full_matrices=False); E=U[:,:dim]*S_[:dim]**.5; E-=E.mean(0); s.E=E/np.linalg.norm(E,axis=1,keepdims=True)
        f=[]; ent=lambda x:-(x[x>0]/x.sum()*np.log2(x[x>0]/x.sum())).sum() if x.sum() else 0; N=len(S)
        lens=np.bincount(s.sec,minlength=N)/n
        for k in range(K):
            i=np.flatnonzero(u==k); ck=len(i); sc=np.bincount(s.sec[i],minlength=N); pr=1-(1-lens)**ck; g=np.diff(i)
            f.append([np.log(ck/n),np.log((sc>0).sum()/pr.sum()),np.log((g.std()+1)/(g.mean()+1)),s.pos[i].mean(),s.pos[i].std(),np.log((s.idx[i]==0).mean()+.001),np.log((s.idx[i]<4).mean()+.002),ent(M[k,:nF])/np.log2(ck+1),ent(M[k,nF:2*nF])/np.log2(ck+1),M[k,:nF].max()/ck,M[k,nF:2*nF].max()/ck,(g<=3).mean(),(g<=8).mean(),M[k,:nF].sum()/ck,M[k,nF:2*nF].sum()/ck])
        f=np.array(f); r=f.argsort(0).argsort(0)/(K-1)-.5; s.F=r
def ev(sim,A,B,rng,null=200):
    """sim: target x guide"""
    la=np.array([LAB.get(x,"-") for x in A.names]); lb=np.array([LAB.get(x,"-") for x in B.names]); cl="FBDPIV"; g=lb!="-"; t=la!="-"; S=sim[np.ix_(t,g)]; top=np.argsort(-S,1)[:,:7]; prior=np.array([(lb[g]==c).mean() for c in cl])
    def acc(lab):
        V=np.array([[(lab[r]==c).sum() for c in cl] for r in top],float)/prior**.7; p=np.array(list(cl))[V.argmax(1)]; return np.mean([(p[la[t]==c]==c).mean() for c in cl if (la[t]==c).any()]),{c:round(float((p[la[t]==c]==c).mean()),2) for c in cl if (la[t]==c).any()}
    a,per=acc(lb[g]); z=[acc(rng.permutation(lb[g]))[0] for _ in range(null)]; ib={x:i for i,x in enumerate(B.names)}; o=np.argsort(-sim,1); sh=[i for i,x in enumerate(A.names) if x in ib]; r=[int(np.flatnonzero(o[i]==ib[A.names[i]])[0]) for i in sh]
    return f"classes right {a:.2f} (shuffled labels {np.mean(z):.2f}, best of {null} {max(z):.2f}) {per} | true word nearest {np.mean(np.array(r)<1):.2f}, in nearest 10 {np.mean(np.array(r)<10):.2f} (guessing {10/len(B.names):.2f}), {len(sh)} shared, {int(t.sum())} labelled",a>=.45 and a>max(z)
def m1(A,B): return -((A.F[:,None]-B.F[None])**2).sum(-1)
def align(A,B,init,it=60,seedpairs=None,csls=10):
    """self-learning rotation from an initial similarity"""
    X,Y=A.E,B.E; d=min(X.shape[1],Y.shape[1]); X,Y=X[:,:d],Y[:,:d]; S=init; best=None
    for k in range(it):
        ra=np.sort(S,1)[:,-csls:].mean(1); rb=np.sort(S,0)[-csls:].mean(0); C=2*S-ra[:,None]-rb[None]; i=C.argmax(1); j=C.argmax(0); mut=np.flatnonzero(j[i]==np.arange(len(i))); p=(mut,i[mut])
        if seedpairs is not None and k==0: p=seedpairs
        U,_,V=np.linalg.svd(X[p[0]].T@Y[p[1]]); S=X@(U@V)@Y.T
        o=np.sort(S,1)[:,-1].mean()
        if best is None or o>best[0]: best=(o,S)
    return best[1]
def struct(A,B):
    """each word described by its sorted likeness to all others in its own language (as in vecmap), plus behaviour"""
    q=np.linspace(0,1,60); f=lambda T:np.quantile(np.sort(T.E@T.E.T,1)[:,:-1],q,axis=1).T; a,b=f(A),f(B); a=(a-a.mean(0))/a.std(0); b=(b-b.mean(0))/b.std(0); return -((a[:,None]-b[None])**2).mean(-1)*.5+m1(A,B)*2
def groups(A,rng,k=8,rep=20):
    la=np.array([LAB.get(x,"-") for x in A.names]); t=la!="-"; X=A.E; best=None
    for _ in range(rep):
        C=X[rng.choice(len(X),k,False)]
        for _ in range(40): g=(X@C.T).argmax(1); C=np.array([X[g==i].mean(0) if (g==i).any() else X[rng.integers(len(X))] for i in range(k)]); C/=np.linalg.norm(C,axis=1,keepdims=True)
        o=(X*C[g]).sum()
        if best is None or o>best[0]: best=(o,g)
    g=best[1]; mi=lambda l:sum(((g[t]==i)&(l==c)).mean()*np.log2(((g[t]==i)&(l==c)).mean()/((g[t]==i).mean()*(l==c).mean())) for i in range(k) for c in set(l) if ((g[t]==i)&(l==c)).any()); v=mi(la[t]); z=[mi(rng.permutation(la[t])) for _ in range(200)]; return v,np.mean(z),max(z),[[A.names[i] for i in np.flatnonzero(g==c)[:9]] for c in range(k)]
if __name__=="__main__":
    rng=np.random.default_rng(1); S=target(); A=Txt(S); C=Txt(S,rng,shuffle=True); odd=Txt([x for i,x in enumerate(S) if i%2],mn=12); even=Txt([x for i,x in enumerate(S) if i%2==0],mn=12)
    print("words mapped in target",len(A.names),"; labelled",sum(x in LAB for x in A.names),collections.Counter(LAB[x] for x in A.names if x in LAB))
    v=groups(A,rng); print(f"\nno guide: groups share {v[0]:.2f} bits with the labels (shuffled labels {v[1]:.2f}, best {v[2]:.2f})"); [print("   "," ".join(g)) for g in v[3]]; w=groups(C,rng); print(f"   target shuffled inside sections: {w[0]:.2f} (best chance {w[2]:.2f})")
    for name,X,Y in(("same book, odd against even sections",odd,even),("(a) guide Pliny 26-30",A,Txt(guide("same author"))),("(b) guide Celsus+Isidore",A,Txt(guide("other authors"),mn=25)),("control: shuffled target, guide Pliny 26-30",C,Txt(guide("same author")))):
        print("\n"+name); i=m1(X,Y); print("  M1 behaviour :",*ev(i,X,Y,rng)); s0=struct(X,Y); print("  M2 map       :",*ev(align(X,Y,s0),X,Y,rng)); ib={x:k for k,x in enumerate(Y.names)}; sh=[k for k,x in enumerate(X.names) if x in ib]; p=rng.choice(sh,min(30,len(sh)//2),False); print("  M3 30 known  :",*ev(align(X,Y,s0,seedpairs=(p,np.array([ib[X.names[k]] for k in p]))),X,Y,rng))
