"""hidden K-state chain over word classes (first2.last2), lines as sequences, words drawn from the page's own words of that class. Held-out by leaf vs first-order class chain; gap profile."""
import os; os.environ["OPENBLAS_NUM_THREADS"]="1"
from lib import *
from ev import gapsum,simof,GAPS
from collections import Counter
S=stretches(); u=units; f=lambda w:u(w)[:2]+"."+u(w)[-2:]
cnt=Counter(f(w) for s in S for w in s.w); voc={c:i+1 for i,(c,n) in enumerate(cnt.most_common()) if n>=10}; V=len(voc)+1; X=[np.array([voc.get(f(w),0) for w in s.w]) for s in S]; R=np.random.default_rng(0)
def pad(Q): L=max(map(len,Q)); A=np.full((len(Q),L),-1); [A.__setitem__((i,slice(0,len(q))),q) for i,q in enumerate(Q)]; return A
def fb(A,pi,T,E):
    N,L=A.shape; m=A>=0; e=np.where(m[...,None],E.T[np.maximum(A,0)],1.); a=np.zeros((N,L,len(pi))); c=np.ones((N,L)); a[:,0]=pi*e[:,0]; c[:,0]=a[:,0].sum(1); a[:,0]/=c[:,:1]
    for t in range(1,L): z=(a[:,t-1]@T)*e[:,t]; z=np.where(m[:,t,None],z,a[:,t-1]); s=np.where(m[:,t],z.sum(1),1); c[:,t]=s; a[:,t]=z/s[:,None]
    b=np.ones_like(a)
    for t in range(L-2,-1,-1): z=(e[:,t+1]*b[:,t+1])@T.T/c[:,t+1,None]; b[:,t]=np.where(m[:,t+1,None],z,1.)
    return a,b,c,e,m
def em(Q,K,it=60,alt=False):
    A=pad(Q); g=np.bincount(np.concatenate(Q),minlength=V)+.5; E=R.dirichlet(np.ones(V)*.5,K)*.5+.5*g/g.sum(); T=R.dirichlet(np.ones(K),K); pi=np.ones(K)/K
    if alt: T=np.full((K,K),.2/(K-1)) ; T[0,1]=T[1,0]=.8; T[0,0]=T[1,1]=.2; 
    for _ in range(it):
        a,b,c,e,m=fb(A,pi,T,E); ga=a*b; ga/=ga.sum(-1,keepdims=True); pi=ga[:,0].sum(0)+1; pi/=pi.sum()
        xi=np.einsum("nti,nt,ntj->ij",a[:,:-1],m[:,1:]/c[:,1:],e[:,1:]*b[:,1:])*T+1; T=xi/xi.sum(1,keepdims=True)
        E=np.stack([np.bincount(A[m],ga[...,k][m],V) for k in range(K)])+20*g/g.sum(); E/=E.sum(1,keepdims=True)
    return pi,T,E,np.log(c).sum()
def ll(Q,p): return np.log(fb(pad(Q),*p[:3])[2]).sum()
lf=np.array([s.leaf%5 for s in S]); kk=2; tr=[x for x,l in zip(X,lf) if l!=kk]; te=[x for x,l in zip(X,lf) if l==kk]; nte=sum(map(len,te))
g=np.bincount(np.concatenate(tr),minlength=V)+.5; g/=g.sum(); J=np.zeros((V,V)); [np.add.at(J,(x[:-1],x[1:]),1) for x in tr]
uni=sum(np.log(g[x]).sum() for x in te)
for lam in (100,300): P=(J+lam*g)/(J.sum(1,keepdims=True)+lam); print(f"first-order class chain, pull {lam}: held-out nats/word over plain frequencies {(sum(np.log(g[x[0]])+np.log(P[x[:-1],x[1:]]).sum() for x in te)-uni)/nte:.4f}")
bypc=collections.defaultdict(list); byc=collections.defaultdict(list)
for s,x in zip(S,X):
    for w,c in zip(s.w,x): bypc[s.page,c].append(w); byc[c].append(w)
def simu(p,reps=8):
    pi,T,E=p[:3]; K=len(pi); tot=np.zeros((reps,6,2))
    pagep={}
    for s in S:   # page-tilted emission: state emission x page/book frequency of class
        if s.page not in pagep:
            c=np.bincount([voc.get(f(w),0) for q in S if q.page==s.page for w in q.w],minlength=V)+3*G; e=E*(c/c.sum())/G; pagep[s.page]=(e/e.sum(1,keepdims=True)).cumsum(1)
    for r in range(reps):
        for s in S:
            z=R.choice(K,p=pi); ws=[]
            for i in range(len(s.w)):
                c=min(int((pagep[s.page][z]<R.random()).sum()),V-1); B=bypc.get((s.page,c)) or byc[c]; ws.append(B[R.integers(len(B))]); z=R.choice(K,p=T[z])
            n=len(ws); M=[[like(a,b) for b in ws] for a in ws]; mu=sum(M[i][j] for i in range(n) for j in range(i))/(n*(n-1)/2)
            for g_ in range(1,7):
                if n>g_: tot[r,g_-1]+=(sum(M[i][i+g_]-mu for i in range(n-g_)),n-g_)
    v=100*tot[...,0]/tot[...,1]; return "  ".join(f"{i+1}: {v[:,i].mean():+.2f}±{v[:,i].std():.2f}" for i in range(6))
G=np.bincount(np.concatenate(X),minlength=V)+.5; G/=G.sum()
for K,alt in ((2,True),(2,False),(3,False),(4,False),(6,False),(8,False)):
    b=max((em(tr,K,60,alt) for _ in range(1 if alt else 3)),key=lambda p:p[3]); full=max((em(X,K,60,alt) for _ in range(1 if alt else 3)),key=lambda p:p[3])
    print(f"hidden {K} states{' (started alternating)' if alt else ''}: held-out {(ll(te,b)-uni)/nte:.4f} nats/word; T={np.round(full[1],2).tolist() if K<4 else ''}\n     gaps {simu(full,4)}",flush=True)
