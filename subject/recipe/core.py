"""Three ways to guess, from ONE word, which of two sections it comes from. All fitted on some sheets and scored on a sheet left out.
 recipe: only spelling traits (beginnings, ends, letters, letter pairs, length), the same strength for every word that has the trait
 words : a private number for each whole word, no spelling
 both  : the two together
Gains are bits per word (0 = guessing blind, 1 = certain). Statistics:
 ALL = gain of both;  WORD = both - recipe (whole words beyond the recipe);  REC = both - words (recipe beyond whole words)
 CARRY = recipe learnt ONLY from the less common words, used to foretell the rates of the common words among themselves."""
import re,numpy as np
from collections import Counter
def join(w): return w.replace("cth","T").replace("ckh","K").replace("cph","P").replace("cfh","F").replace("ch","C").replace("sh","S")
def traits(w):
    f={"^"+w[0],"$"+w[-1],"^^"+w[:2],"$$"+w[-2:],"n%d"%min(len(w),9)}
    f|={"~"+a for a in w}; f|={"~"+w[i:i+2] for i in range(len(w)-1)}; return f
def prepare(U,minshare=.015):
    """U: list of word lists (one a sheet) -> count matrix sheets x words, trait matrix"""
    C=Counter(w for u in U for w in u); V=[w for w,_ in C.most_common()]; ix={w:i for i,w in enumerate(V)}; X=np.zeros((len(U),len(V)))
    for i,u in enumerate(U):
        for w in u: X[i,ix[w]]+=1
    n=X.sum(0); T=[traits(w) for w in V]; c=Counter()
    for t,k in zip(T,n):
        for a in t: c[a]+=k
    N=n.sum(); keep=sorted(a for a,k in c.items() if minshare*N<=k<=(1-minshare)*N); j={a:i for i,a in enumerate(keep)}
    F=np.zeros((len(V),len(keep)))
    for i,t in enumerate(T):
        for a in t:
            if a in j: F[i,j[a]]=1
    return X,F-(n@F)/N,V,keep
SU,SF,TOP=1.0,.15,.35
class Model:
    """ridge guesser, one Newton step from 'no difference' (section effects are small), so that thousands of dealings can be scored at once"""
    def __init__(s,X,F,su=None,sf=None):
        s.X=X; s.F=F; s.n=X.sum(1); tot=X.sum(0); k=np.searchsorted(np.cumsum(tot)/tot.sum(),TOP)+1; s.com=np.arange(len(tot))<k
        s.q=1/(su or SU)**2; L=np.eye(F.shape[1])/(sf or SF)**2; s.D=D=tot/4; s.B=s.lin(D,L); s.R2=s.lin(np.where(s.com,0,D),L); e=D/(D+s.q); s.S=np.linalg.inv((F*(D*(1-e))[:,None]).T@F+L)
        s.XI=X/np.maximum(s.n,1)[:,None]; c=X*s.com; s.XC=c/np.maximum(c.sum(1),1)[:,None]; s.tot=tot
    def lin(s,D,L): return np.linalg.inv((s.F*D[:,None]).T@s.F+L)
    def __call__(s,Y,full=False):
        """Y dealings x sheets of 0/1 -> dealings x 4 statistics"""
        Y=np.atleast_2d(Y).astype(float); m=len(s.n); P,Q=Y.shape; F,D,q=s.F,s.D,s.q; N=s.n.sum(); out=[]
        for Yb in np.array_split(Y,max(1,P//25)):
            p=len(Yb); I=1-np.eye(m); a=(Yb[:,None,:]*I); b=((1-Yb)[:,None,:]*I); a=a/(a@s.n)[:,:,None]; b=b/(b@s.n)[:,:,None]
            g=((a-b).reshape(p*m,m)@s.X).T*N/4   # words x (dealing,left-out sheet)
            r=F@(s.B@(F.T@g)); w=g/(D+q)[:,None]; t=F@(s.S@(F.T@(g*(q/(D+q))[:,None]))); bo=t+(g-D[:,None]*t)/(D+q)[:,None]
            gc=np.where(s.com[:,None],0,g); e=F@(s.R2@(F.T@gc)); base=(s.tot*s.com)[:,None]; z=lambda x:np.log((base*np.exp(x)).sum(0)); e=e-(z(e/2)-z(-e/2))
            sg=np.where(Yb.reshape(-1)>0,1,-1); W=np.tile(s.XI,(p,1)).T; WC=np.tile(s.XC,(p,1)).T
            ll=lambda e,W:(1-(W*np.logaddexp(0,-sg*e)).sum(0)/np.log(2)).reshape(p,m)
            R=np.stack([ll(r,W),ll(w,W),ll(bo,W),ll(e,WC)],2); M=((R*Yb[:,:,None]).sum(1)/Yb.sum(1)[:,None]+(R*(1-Yb)[:,:,None]).sum(1)/(1-Yb).sum(1)[:,None])/2
            out.append(np.stack([M[:,2],M[:,2]-M[:,0],M[:,2]-M[:,1],M[:,3]],1))
        return np.concatenate(out)
def cap(u,c,rng): return u if len(u)<=c else [u[i] for i in np.sort(rng.permutation(len(u))[:c])]
def dealings(y,K,rng):
    seen={tuple(y)}; half=y.sum()*2==len(y); o=[]
    if half: seen.add(tuple(1-y))
    for _ in range(40*K):
        q=rng.permutation(y)
        if tuple(q) in seen: continue
        seen.add(tuple(q)); o.append(q)
        if half: seen.add(tuple(1-q))
        if len(o)==K: break
    return np.array(o)
def run(U,y,c,rng,K=200,draws=3,**k):
    """capped sheets; chance = whole sheets dealt anew to the two sections. returns stats, z against chance, one-sided p"""
    y=np.array(y); Y=np.vstack([y,dealings(y,K,rng)]); S=np.mean([Model(*prepare([cap(u,c,rng) for u in U])[:2],**k)(Y) for _ in range(draws)],0)
    ob,N=S[0],S[1:]; return ob,(ob-N.mean(0))/N.std(0),((N>=ob-1e-12).sum(0)+1)/(len(N)+1)
