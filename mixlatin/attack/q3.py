"""Question 3: why does test 2 differ between ZL and IT2a?
a) their search, 8 seeds a reading, 20 shuffles: score, and does it pick the same 'real' words again (other seed, other reading)?
b) plain: NO hidden subset. All 300 commonest words count as real; learn next-word weights on half, score on the other half. If this scores as high as the searched subset, the subset adds nothing.
c) subset picked at random, half of the words"""
from lib import *; import json
def plain(L,seed=1,n=60,R=None,skip=False,K=300):
    """own code. next-word log ratios (seen next to each other against 3 and 5 on), all words read, nothing skipped"""
    d=mx.prep(L); r=np.random.default_rng(seed); ty,pg,sh=d["ty"],d["pg"],d["sh"]; gr=mx.groups(L); o=np.argsort(gr,kind="stable"); lsets=[mx.perm(gr,o,r) for _ in range(n)]; Z=0
    def pr(t):
        i=np.flatnonzero((t>=0)&(t<K)); 
        if R is not None: i=i[R[t[i]]]
        return [(i[:-g][q],i[g:][q]) for g in(1,3,5) for q in [(pg[i[g:]]==pg[i[:-g]])&(i[g:]-i[:-g]<=25*g)]]
    def tab(t,tr): # tr: sheets
        A=pr(t); f=lambda p:np.bincount((t[p[0]]*K+t[p[1]])[tr[sh[p[0]]]],minlength=K*K).astype(float); return f(A[0]),f(A[1])+f(A[2])
    T0=[None]+lsets; H=[(h==s) for h in d["H"] for s in(0,1)]; tabs=[[tab(ty if p is None else ty[p],h) for h in H] for p in T0]
    for q in range(6):
        a,b=tabs[0][q]; s=a.sum()/b.sum(); w=np.where((a==0)&(b==0),0,np.log((a+1)/(b*s+1))); a1,b1=tabs[0][q^1]; sc=a1.sum()/b1.sum(); v=np.array([w@x[q^1][0]-sc*(w@x[q^1][1]) for x in tabs]); Z=Z+(v-v[1:].mean())/v[1:].std()
    return float((Z[0]-Z[1:].mean())/Z[1:].std())
def job(a):
    k,i=a
    if k in("ZL","IT"):
        L=mx.base(k); d=mx.prep(L); d["L"]=L; z,_,t,R=mx.test2(d,40,2,i); r=np.random.default_rng(i); o=dict(their=z[0],skipped=z[1],R=R.tolist(),T=d["T"][:300],plain=plain(L,i),half=plain(L,i,R=r.random(300)<.5))
    else: L=mx.make(("null",k,i),"kept"); o=dict(plain=plain(L,i))
    return dict(k=k,i=i,o=o)
if __name__=="__main__":
    from multiprocessing import Pool
    J=[(k,s) for s in range(1,9) for k in("ZL","IT")]+[(w,i) for i in range(0,64,2) for w in("jackdaw","kestrel")]
    with Pool(4) as P, open("mixlatin/attack/q3.jsonl","w") as g:
        for o in P.imap_unordered(job,J): g.write(json.dumps(o)+"\n"); g.flush()
