import sys,itertools; sys.path.insert(0,"."); sys.dont_write_bytecode=True
import numpy as np
from collections import Counter
from four import groups,voy
R=np.random.default_rng(11)
def pairs(P): return [(x[-1],y[0]) for q in P for l in q for x,y in zip(l[0],l[0][1:])]
def tab(p,mn=40):
    ca=Counter(a for a,_ in p);cb=Counter(b for _,b in p);A=[x for x,c in ca.most_common() if c>mn];B=[x for x,c in cb.most_common() if c>mn];c=Counter(p)
    return np.array([[c[(x,y)] for y in B] for x in A],float),A,B
def mi(T): T=T/T.sum();q=T.sum(1,keepdims=True)*T.sum(0,keepdims=True);i=T>0;return (T[i]*np.log2(T[i]/q[i])).sum()
H=lambda x:-(np.where(x>0,x*np.log2(np.where(x>0,x,1)),0))
_S={}
def splits(n):
    if n not in _S: _S[n]=((np.arange(1,2**(n-1))[:,None]>>np.arange(n))&1).astype(float)
    return _S[n]
def cut(T,S):
    X=S@T; c=T.sum(0); o=np.argsort(X/c,axis=1); x=np.cumsum(np.take_along_axis(X,o,1),1)[:,:-1]; y=np.cumsum(c[o],1)[:,:-1]; pa=X.sum(1)[:,None]
    m=H(pa)+H(1-pa)+H(y)+H(1-y)-H(np.clip(x,0,1))-H(np.clip(y-x,0,1))-H(np.clip(pa-x,0,1))-H(np.clip(1-pa-y+x,0,1)); j=m.argmax(1); b=np.zeros((len(S),T.shape[1])); np.put_along_axis(b,o,(np.arange(T.shape[1])[None]<=j[:,None]).astype(float),1); return m.max(1),b
def alt(T,n=24):
    "large tables: 24 random starts, best cut on one side then the other until nothing changes"
    T=T/T.sum(); S=(R.random((n,T.shape[0]))<.5).astype(float); S[:,0]=1; S[:,1]=0; S[:n//2]=R.permuted(S[:n//2],axis=1); last=-1
    for _ in range(12):
        v,b=cut(T,S); w,S=cut(T.T,b)
        if w.max()<=last+1e-12: break
        last=w.max()
    i=w.argmax(); return w[i],S[i],b[i]
def best(T):
    if min(T.shape)>9: return alt(T)
    "exact best 2x2: every split of the shorter side; for each, the best split of the other side is a cut in sorted order"
    if T.shape[0]>T.shape[1]: v,a,b=best(T.T); return v,b,a
    T=T/T.sum(); S=splits(T.shape[0]); X=S@T; c=T.sum(0); o=np.argsort(X/np.maximum(c,1e-12),axis=1); x=np.cumsum(np.take_along_axis(X,o,1),1)[:,:-1]; y=np.cumsum(c[o],1)[:,:-1]; pa=X.sum(1)[:,None]
    m=H(pa)+H(1-pa)+H(y)+H(1-y)-H(np.clip(x,0,1))-H(np.clip(y-x,0,1))-H(np.clip(pa-x,0,1))-H(np.clip(1-pa-y+x,0,1))
    i,j=np.unravel_index(m.argmax(),m.shape); b=np.zeros(T.shape[1]);b[o[i,:j+1]]=1; return m[i,j],S[i],b
def share(T):
    T=T[T.sum(1)>0][:,T.sum(0)>0]; return best(T)[0]/mi(T)
def exp(T): return T.sum(1,keepdims=True)*T.sum(0,keepdims=True)/T.sum()
def ipf(Q,r,c,n=60):
    for _ in range(n): Q=Q*(r/Q.sum(1))[:,None]; Q=Q*(c/Q.sum(0))
    return Q
def null(T,K,keep):
    E=exp(T);r=np.clip(T/E,.02,8);o=[]
    for _ in range(K):
        Q=E*R.permutation(r.ravel()).reshape(r.shape)
        if keep: Q=ipf(Q,T.sum(1),T.sum(0))
        o.append(share(R.poisson(Q).astype(float)))
    return np.array(o)
def test(T,K=200):
    s=share(T);a=null(T,K,False);b=null(T,K,True);return s,a.mean(),(1+(a>=s).sum())/(K+1),b.mean(),(1+(b>=s).sum())/(K+1)
VO=[("ZL","zl/ZL3b-n.txt"),("IT","../../replication/IT2a-n.txt")]
