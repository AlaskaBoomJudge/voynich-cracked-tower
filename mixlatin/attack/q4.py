"""Question 4 (scattered real words) and the 'hold together at a distance' measure used in question 2.
far: do the same word pairs, in the same order, come back at distances LAGS on two separate halves of the sheets more than after shuffles? No choice of a hidden set is needed. K commonest words, no repeats, no near-spellings."""
from lib import *; import json
def far(t,lags=(2,3,4,5,6),n=40,seed=1,mode="both",decay=1.0,tok=None,near=0):
    """tok: if given (the truth), only these words are read, the rest skipped, and lags are counted in that reading"""
    r=np.random.default_rng(seed); K=t.K; H=np.array(splits(t,3)); code=(H*(2**np.arange(3))[:,None]).sum(0); ix=np.arange(len(t.ty)) if tok is None else np.flatnonzero(tok); P=[]
    for g in lags: i=np.flatnonzero(t.pg[ix[g:]]==t.pg[ix[:-g]]); P.append((ix[i],ix[i+g],np.full(len(i),decay**(g-1))))
    a,b,w=(np.concatenate([p[q] for p in P]) for q in range(3)); cc=code[t.sh[a]]; m=(t.D>near)*1.
    def cnt(ty): x,y=ty[a],ty[b]; q=(x>=0)&(y>=0)&(x<K)&(y<K); return np.bincount(cc[q]*K*K+x[q]*K+y[q],w[q],minlength=8*K*K).reshape(8,K,K)
    def sh():
        if tok is None: return t.shuf(r)
        # shuffle only among the real words, same page and block of lines
        k=t.pg[ix]*1000+t.li[ix]//5%1000; o0=np.argsort(k,kind="stable"); y=t.ty.copy(); q=np.empty(len(ix),int); q[o0]=np.lexsort((r.random(len(ix)),k)); y[ix]=t.ty[ix][q]; return y
    f=np.maximum(np.bincount(t.ty[ix][(t.ty[ix]>=0)&(t.ty[ix]<K)],minlength=K),.5); E0=np.sqrt(np.outer(f,f)/len(ix)*len(lags)/2+.5); E=sum(cnt(sh()) for _ in range(30))/30; half=[([c for c in range(8) if (c>>q&1)==0],[c for c in range(8) if (c>>q&1)]) for q in range(3)]
    def sco(C):
        s=0; Z=(C-E)
        for A,B in half:
            X,Y=Z[A].sum(0)/E0*m,Z[B].sum(0)/E0*m
            if mode=="order": X,Y=X-X.T,Y-Y.T
            s+=(np.clip(X,-6,6)*np.clip(Y,-6,6)).sum()
        return s
    s0=sco(cnt(t.ty)); S=np.array([sco(cnt(sh())) for _ in range(n)]); return float((s0-S.mean())/S.std())
def allm(L):
    t=Text(L,K=300); o={"far 2-6":far(t),"far 2-6 order only":far(t,mode="order"),"far 1-6":far(t,(1,2,3,4,5,6)),"far 3-8":far(t,(3,4,5,6,7,8)),"far 2-6, no 1-sign neighbors":far(t,near=1)}
    if "real" in L[0]:
        tok=np.array([b for x in L for b in x["real"]]); o["truth known"]=far(t,(1,),tok=tok)
        if tok.any(): q=(t.ty>=0)&(t.ty<300); k=np.bincount(t.ty[q],tok[q],300)/np.bincount(t.ty[q],minlength=300); g=np.zeros(len(tok),bool); g[q]=k[t.ty[q]]>.5; o["word types known"]=far(t,(1,),tok=g) if g.sum()>300 else 0.; o["types"]=int((k>.5).sum())
    return o
def job(n):
    n=tuple(n); L=mx.base(n[0]) if n[0] in("ZL","IT") else mx.make(n,"kept"); return dict(n=n,o=allm(L))
if __name__=="__main__":
    from multiprocessing import Pool
    J=[("ZL",),("IT",)]+[("null",w,i) for i in range(40,64) for w in("jackdaw","kestrel")]+[("case",f,h,s,"one",i) for i in range(40,52) for s in(.1,.25,.5) for f in("writers","shuffled") for h in("own","voy")]+[("case","none",h,1,"all",i) for h in("own","voy") for i in range(40,46)]+[("null","shuffled",i) for i in range(40,50)]
    with Pool(int(sys.argv[1])) as P, open("mixlatin/attack/q4.jsonl","w") as g:
        for o in P.imap_unordered(job,J): g.write(json.dumps(o)+"\n"); g.flush()
