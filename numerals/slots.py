"""Slot-and-digit systems: K slots in fixed order, each with its own digit forms (0-4 signs). Fitted by EM with a cost per form."""
import sys,numpy as np
from collections import Counter,defaultdict
MAXF=4
class Slots:
    def __init__(s,words): s.words=list(words)
    @staticmethod
    def group(words,ids,grow=True):
        G=defaultdict(list)
        for i,w in enumerate(words): G[len(w)].append(i)
        out=[]
        for n,ix in G.items():
            A=np.full((len(ix),n+1,n+1),-1,int)
            for r,i in enumerate(ix):
                w=words[i]
                for a in range(n+1):
                    for b in range(a,min(n,a+MAXF)+1):
                        f=w[a:b]
                        if f not in ids:
                            if not grow: continue
                            ids[f]=len(ids)
                        A[r,a,b]=ids[f]
            out.append((np.array(ix),A))
        return out
    def tables(s,A,P): # P has extra last column 0 for id -1
        return P[:,A]
    def fit(s,K,rng,cost=2.0,iters=45):
        ids={"":0}; G=s.group(s.words,ids); F=len(ids); s.ids=ids
        sig=Counter(c for w in s.words for c in w); tot=sum(sig.values())+len(s.words); s.lq={c:np.log(n/tot) for c,n in sig.items()}; s.lend=np.log(len(s.words)/tot)
        W=np.zeros((K,F+1))
        for ix,A in G:
            n=A.shape[1]-1
            for a in range(n+1):
                for b in range(a,min(n,a+MAXF)+1):
                    mid=(a+b)/2/max(n,1); q=np.exp(-((np.arange(K)+.5)/K-mid)**2/.08)*np.exp(-.5*(b-a))
                    f=A[:,a,b]; 
                    for k in range(K): W[k]+=np.bincount(f,minlength=F+1)*q[k]
        W[:,:F]*=np.exp(rng.normal(0,1.0,(K,F))); W[:,F]=0; W[:,0]=W.sum(1)*rng.uniform(.2,.8,K)
        P=W/W.sum(1,keepdims=True); esc=.02
        g=[np.array([np.exp(s.lend+sum(s.lq[c] for c in s.words[i])) for i in ix]) for ix,_ in G]
        for it in range(iters):
            C=np.zeros((K,F+1)); LL=0
            for (ix,A),gg in zip(G,g):
                T=P[:,A]; m,n1,_=A.shape
                f=[np.zeros((m,n1))]; f[0][:,0]=1
                for k in range(K): f.append(np.einsum("ma,mab->mb",f[-1],T[k]))
                b=[None]*(K+1); b[K]=np.zeros((m,n1)); b[K][:,-1]=1
                for k in range(K-1,-1,-1): b[k]=np.einsum("mab,mb->ma",T[k],b[k+1])
                z=f[K][:,-1]; t=(1-esc)*z+esc*gg; LL+=np.log(t).sum(); r=(1-esc)/t
                for k in range(K):
                    e=f[k][:,:,None]*T[k]*b[k+1][:,None,:]*r[:,None,None]; C[k]+=np.bincount(np.where(A<0,F,A).ravel(),e.ravel(),F+1)
            c=cost*min(1,it/15); C=np.maximum(0,C-c); C[:,F]=0; z=C.sum(1,keepdims=True); C[:,0]+=(z[:,0]==0); P=C/C.sum(1,keepdims=True)
        s.P=P; s.K=K; s.LL=LL; name={v:k for k,v in ids.items()}; s.name=name
        s.forms=[{name[i]:P[k,i] for i in np.nonzero(P[k])[0]} for k in range(K)]
        L=np.log(max(3,len(sig))); s.obj=LL-sum((len(f)+1)*L+.5*np.log(len(s.words)) for d in s.forms for f in d)
        s.esc=esc; return s
    def best(s,rng,Ks=(2,3,4,5,6,7),starts=4,cost=2.0):
        B=None
        for K in Ks:
            for _ in range(starts):
                x=Slots(s.words).fit(K,rng,cost)
                if B is None or x.obj>B.obj: B=x
        return B
    def prob(s,w):
        n=len(w); f={0:1.0}
        for d in s.forms:
            g=defaultdict(float)
            for a,p in f.items():
                for L in range(0,min(MAXF,n-a)+1):
                    q=d.get(w[a:a+L]); 
                    if q: g[a+L]+=p*q
            f=g
        return f.get(n,0.0)
    def parses(s,w):
        n=len(w); f={0:1}
        for d in s.forms:
            g=defaultdict(int)
            for a,p in f.items():
                for L in range(0,min(MAXF,n-a)+1):
                    if w[a:a+L] in d: g[a+L]+=p
            f=g
        return f.get(n,0)
    def viterbi(s,w):
        n=len(w); f={0:(0.0,())}
        for d in s.forms:
            g={}
            for a,(p,t) in f.items():
                for L in range(0,min(MAXF,n-a)+1):
                    q=d.get(w[a:a+L])
                    if q:
                        v=p+np.log(q)
                        if a+L not in g or v>g[a+L][0]: g[a+L]=(v,t+(w[a:a+L],))
            f=g
        return f[n][1] if n in f else None
    def capacity(s,rng,n=1500):
        prod=float(np.prod([len(d) for d in s.forms])); L=[list(d) for d in s.forms]; v=0
        for _ in range(n): v+=1/s.parses("".join(l[rng.integers(len(l))] for l in L))
        return prod*v/n
    def bits(s,w):
        g=np.exp(s.lend+sum(s.lq.get(c,np.log(1e-4)) for c in w)); return -np.log2((1-s.esc)*s.prob(w)+s.esc*g)
class Chain:
    """two-sign letter chain, interpolated"""
    def __init__(s,words):
        s.c=[Counter(),Counter(),Counter()]; s.n=[Counter(),Counter(),Counter()]; s.A={c for w in words for c in w}|{"$"}
        for w in words:
            t="^^"+w+"$"
            for i in range(2,len(t)):
                for o in(0,1,2): h=t[i-o:i]; s.c[o][h+t[i]]+=1; s.n[o][h]+=1
    def p(s,h,x):
        p=1/(len(s.A)+3)
        for o in(0,1,2): q=h[2-o:]; n=s.n[o][q]; p=(s.c[o][q+x]+3*p)/(n+3)
        return p
    def bits(s,w): t="^^"+w+"$"; return -sum(np.log2(s.p(t[i-2:i],t[i])) for i in range(2,len(t)))
    def make(s,rng):
        while 1:
            t="^^"
            while 1:
                h=t[-2:]; o=[x for x in s.A if s.c[2][h+x]]; q=np.array([s.c[2][h+x] for x in o],float); x=o[rng.choice(len(o),p=q/q.sum())]
                if x=="$": break
                t+=x
            if 1<len(t)-1<18: return t[2:]
def mi(a,b):
    a=np.unique(a,return_inverse=True)[1]; b=np.unique(b,return_inverse=True)[1]; H=np.bincount(a*(b.max()+1)+b).astype(float); N=H.sum()
    h=lambda c:-(c[c>0]/N*np.log2(c[c>0]/N)).sum(); return h(np.bincount(a).astype(float))+h(np.bincount(b).astype(float))-h(H)
