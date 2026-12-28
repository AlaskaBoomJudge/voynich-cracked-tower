"""Look for a sharper blind measure of scattered real words. Built ONLY on build texts (books and numbers of the build part); scored afterward on kept ones."""
from lib import *; import json
def stats_(t,lags=(2,3,4,5,6),decay=.75,n=60,seed=1,near=0):
    r=np.random.default_rng(seed); K=t.K; H=np.array(splits(t,3)); code=(H*(2**np.arange(3))[:,None]).sum(0); P=[]
    for g in lags: i=np.flatnonzero(t.pg[g:]==t.pg[:-g]); P.append((i,i+g,np.full(len(i),decay**(g-1))))
    a,b,w=(np.concatenate([p[q] for p in P]) for q in range(3)); cc=code[t.sh[a]]; m=(t.D>near)*1.
    def cnt(ty): x,y=ty[a],ty[b]; q=(x>=0)&(y>=0)&(x<K)&(y<K); return np.bincount(cc[q]*K*K+x[q]*K+y[q],w[q],minlength=8*K*K).reshape(8,K,K)
    f=np.bincount(t.ty[(t.ty>=0)&(t.ty<K)],minlength=K); Ex=[cnt(t.shuf(r)) for _ in range(40)]; E=sum(Ex)/40; half=[([c for c in range(8) if (c>>q&1)==0],[c for c in range(8) if (c>>q&1)]) for q in range(3)]; w2=sum(decay**(2*(g-1)) for g in lags); V=np.sqrt(np.outer(f,f)/len(t.ty)*w2/2+.25)
    def sco(C):
        o=np.zeros(6); D=C-E
        for A,B in half:
            X,Y=D[A].sum(0)/V*m,D[B].sum(0)/V*m; q=np.clip(X,-6,6)*np.clip(Y,-6,6); s=q.sum(1)+q.sum(0); T=np.sort(s)[::-1]
            pos=np.minimum(X,Y); G=np.clip(pos,0,8); Gs=np.where(pos>1.5,G,0); e=np.linalg.eigvalsh((q+q.T)/2)[-1]
            Xs=np.where(X>0,np.sqrt(np.maximum(X,0)),0)
            o+=[q.sum(),T[:30].sum(),T[:80].sum(),(Gs**2).sum(),(np.where(pos>2.5,G,0)**2).sum(),e]
        return o
    s0=sco(cnt(t.ty)); S=np.array([sco(cnt(t.shuf(r))) for _ in range(n)]); return ((s0-S.mean(0))/(S.std(0)+1e-9)).tolist()
NM=["sum","top 30 words","top 80 words","pairs over 1.5","pairs over 2.5","top pattern"]; LG=[("lags 2-6",(2,3,4,5,6)),("lags 1-6",(1,2,3,4,5,6)),("lags 2-10",tuple(range(2,11)))]
def job(a):
    n,part=a
    if n[0] in("ZL","IT"): L=mx.base(n[0])
    elif n[0]=="fresh":
        from q2 import plant; _,F,k,sh,c,i=n; L=plant(mx.base("ZL") if F=="ZL" else mx.jackdaw(i) if i%2 else mx.kestrel(i),k,sh,"one",c,i)
    else: L=mx.make(tuple(n),part)
    t=Text(L,K=300); o={}
    for nm,l in (LG if part=="build" else LG[2:]):
        for k,v in zip(NM,stats_(t,l,seed=n[1] if n[0] in("ZL","IT") else 1)): o[f"{nm}, {k}"]=v
    return dict(n=n,part=part,o=o)
if __name__=="__main__":
    from multiprocessing import Pool
    if sys.argv[1]=="dev": J=[(("null",w,i),"build") for w in("jackdaw","kestrel") for i in range(20)]+[(("case",f,h,.25,"one",i),"build") for i in range(8) for f in("writers","shuffled") for h in("own","voy")]
    else: J=[((f,s),"") for f in("ZL","IT") for s in range(1,6)]+[(("null",w,i),"kept") for w in("jackdaw","kestrel") for i in range(40,64)]+[(("null","shuffled",i),"kept") for i in range(40,60)]+[(("case",f,h,s,"one",i),"kept") for i in range(40,52) for s in(.25,.5,.1) for f in("writers","shuffled") for h in("own","voy")]+[(("fresh",F,k,s,c,i),"kept") for i in(40,41) for c in("u1","ucap20","u4") for s in(.25,.5) for F in("ZL","writers") for k in range(3) if not(k==0 and s==.5)]
    with Pool(4) as P, open(f"mixlatin/attack/q4{sys.argv[1]}.jsonl","w") as g:
        for o in P.imap_unordered(job,J): g.write(json.dumps(o)+"\n"); g.flush()
