"""Sign finder: a left-to-right chain model per sign, taught on single words, then given whole lines with NO spaces marked.
The blank between any two signs is optional and treated alike everywhere, so the finder does not know where spaces were read."""
from lib import *
NS=dict(e=4,i=3,o=6,a=6,y=6,n=6,d=7,l=7,r=6,s=6,q=6,m=9,k=11,t=12,p=14,f=13,C=9,S=9,T=16,K=16,P=18,F=17,g=8); DEF=6
DC=2; RB=4; R0,R1=UP-34,UP+26
def feat(G):
    g=np.asarray(G,np.float32); c=g[UP-10:UP+10]; hi=np.percentile(c,92); g=np.clip(g/max(hi,.08),0,1.2)[R0:R1]
    h=g.reshape((R1-R0)//RB,RB,-1).mean(1); n=h.shape[1]//DC*DC; h=h[:,:n].reshape(h.shape[0],-1,DC).mean(2)
    d=np.zeros_like(h); d[:,1:-1]=(h[:,2:]-h[:,:-2]); return np.concatenate([h,d]).T   # columns x features
class M:
    def __init__(s,signs):
        s.off={"_":0}; k=1
        for c in signs: s.off[c]=k; k+=NS.get(c,DEF)
        s.K=k; s.stay=np.log(.5); s.go=np.log(.5)
    def chain(s,w):
        ids=[0];kind=[-1];first=[0]
        for i,c in enumerate(w):
            n=NS.get(c,DEF); o=s.off.get(c,s.off["o"]); ids+=list(range(o,o+n))+[0]; kind+=[i]*n+[-1]; first+=[1]+[0]*(n-1)+[0]
        return np.array(ids),np.array(kind),np.array(first)
    def ll(s,X):
        return -.5*(((X[:,None]-s.mu[None])**2/s.v[None]).sum(2)+np.log(s.v).sum(1)[None])/2.5
    def vit(s,X,w,edge=None):
        L=s.ll(X); ids,kind,first=s.chain(w); E=L[:,ids]
        if edge is not None: E[:,0]=np.maximum(E[:,0],edge); E[:,-1]=np.maximum(E[:,-1],edge)
        T,N=E.shape; D=np.full(N,-1e9); D[0]=E[0,0]; D[1]=E[0,1]; B=np.zeros((T,N),np.int8); fi=first>0
        for t in range(1,T):
            a=D; b=np.r_[-1e9,D[:-1]]; c=np.where(fi,np.r_[-1e9,-1e9,D[:-2]],-1e9); q=np.stack([a,b,c]); k=q.argmax(0); D=q[k,np.arange(N)]+E[t]; B[t]=k
        j=N-1 if D[-1]>=D[-2] else N-2; sc=D[j]; P=np.zeros(T,int)
        for t in range(T-1,-1,-1): P[t]=j; j-=int(B[t,j])
        return ids[P],kind[P],sc
    def fitstats(s,data,paths):
        A=np.zeros((s.K,data[0].shape[1]));B=A.copy();n=np.zeros(s.K)
        for X,p in zip(data,paths): np.add.at(A,p,X); np.add.at(B,p,X*X); np.add.at(n,p,1)
        m0=A.sum(0)/n.sum(); v0=B.sum(0)/n.sum()-m0**2; c=5
        s.mu=(A+c*m0)/(n+c)[:,None]; s.v=np.maximum((B+c*(v0+m0**2))/(n+c)[:,None]-s.mu**2,.12*v0); s.n=n
def flat(s,X,w):
    ids,kind,_=s.chain(w); keep=(kind>=0); q=ids[keep]; T=len(X); e=2; p=np.zeros(T,int); p[e:T-e]=q[np.minimum((np.arange(T-2*e)*len(q)/(T-2*e)).astype(int),len(q)-1)]; return p
