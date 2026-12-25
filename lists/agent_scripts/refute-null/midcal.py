import os; os.environ['OPENBLAS_NUM_THREADS']='2'
from lib import *
from pboot import pseudo
import random
def go(S,nm):
    S=[s for s in S if s.lang in 'AB']
    o,_=bootpages(linegap(S),50); print(nm,'within-line 2-apart excess',round(o[1],2))
    V,ix,K=simmat([w for s in S for w in s.w]); K=K.astype(np.float64); pages=sorted({s.page for s in S}); pi={p:i for i,p in enumerate(pages)}
    cls={"whole word":lambda w:w,"first2+last2":lambda w:units(w)[:2]+"."+units(w)[-2:]}
    for cn,f in cls.items():
        occ=collections.defaultdict(list)
        for s in S:
            n=len(s.w)
            for i in range(1,n-1):
                far=[ix[s.w[j]] for j in range(n) if abs(j-i)>=3]
                if far: occ[f(s.w[i]),s.lang].append((s.leaf,pi[s.page],ix[s.w[i-1]],ix[s.w[i+1]],far))
        num=np.zeros((len(pages),4))
        for k,O in occ.items():
            if len({o[0] for o in O})<2: continue
            lf=np.array([o[0] for o in O]); pg=np.array([o[1] for o in O]); a=np.array([o[2] for o in O]); b=np.array([o[3] for o in O]); N=len(O)
            idx=np.concatenate([o[4] for o in O]); own=np.repeat(np.arange(N),[len(o[4]) for o in O]); 
            Q=np.zeros((N,len(idx))); Q[own,np.arange(len(idx))]=1/np.bincount(own)[own]
            LR=K[np.ix_(a,b)]; LR=(LR+LR.T)/2; Kf=K[np.ix_(idx,idx)]; FF=Q@Kf@Q.T
            LF=((K[np.ix_(a,idx)]+K[np.ix_(b,idx)])/2)@Q.T; LF=(LF+LF.T)/2
            M=lf[:,None]!=lf[None]; c=M.sum(1); g=c>0; c=np.maximum(c,1)
            for z,X in ((0,LR),(1,FF),(2,LF)): np.add.at(num[:,z],pg[g],((X*M).sum(1)/c)[g])
            np.add.at(num[:,3],pg[g],1)
        W=np.random.default_rng(0).multinomial(len(pages),[1/len(pages)]*len(pages),size=500); B=W@num; e=lambda x:100*(x[...,0]-x[...,1])/x[...,3]; e2=lambda x:100*(x[...,0]+x[...,1]-2*x[...,2])/x[...,3]; t=num.sum(0)
        print(f"{nm} middle = {cn}: cases {int(t[3])}; made by the middle word, topic removed: LR-FF {fmt(e(t),e(B))}   LR+FF-2LF {fmt(e2(t),e2(B))}",flush=True)
if __name__=='__main__':
    r=random.Random(1)
    for k in range(3):
        S=stretches()
        for s in S: r.shuffle(s.w)
        go(S,f'shuffled {k}')
    for k in (20,21,22): go(pseudo(k),f'first-order pseudo-book {k}')
