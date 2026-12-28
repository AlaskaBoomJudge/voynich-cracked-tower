"""Question 1: is the bunching of common words just repeats, near-spellings, spelling likeness or page habits? Same measures on ZL, IT2a and all no-message texts."""
from lib import *; import json,re
def spell(t):
    """how each of the K commonest words is spelled, as numbers, common words weighted"""
    T=t.T[:t.K]; al=[c for c,_ in Counter("".join(T)).most_common(20)]; e=[x for x,k in Counter(w[-2:] for w in T).most_common(12)]; s=[x for x,k in Counter(w[:2] for w in T).most_common(12)]
    X=np.array([[1,len(w),len(w)**2]+[w.count(a) for a in al]+[w[0]==a for a in al]+[w[-1]==a for a in al]+[w[-2:]==x for x in e]+[w[:2]==x for x in s] for w in T],float); return X
def resid(t,lags=(1,2,3),n=60,seed=1):
    """as 'no repeats', but everything spelling explains is taken out of the learned direction before scoring; as a yardstick the same number of directions is taken out with the spellings dealt to other words of like frequency"""
    r=np.random.default_rng(seed); K=t.K; X=spell(t); w=np.sqrt(np.bincount(t.ty[(t.ty>=0)&(t.ty<K)],minlength=K)+1.); m=(t.D>0)*1.; H=np.array(splits(t)); code=(H*(2**np.arange(3))[:,None]).sum(0)
    a=np.concatenate([np.flatnonzero(t.pg[g:]==t.pg[:-g]) for g in lags]); b=np.concatenate([np.flatnonzero(t.pg[g:]==t.pg[:-g])+g for g in lags]); cc=code[t.sh[a]]
    def cnt(ty): x,y=ty[a],ty[b]; q=(x>=0)&(y>=0)&(x<K)&(y<K); return np.bincount(cc[q]*K*K+x[q]*K+y[q],minlength=8*K*K).reshape(8,K,K).astype(np.float32)*m
    R=cnt(t.ty); E=sum(cnt(t.shuf(r)) for _ in range(20))/20; half=[[c for c in range(8) if (c>>q&1)==s] for q in range(3) for s in(0,1)]; dealt=np.lexsort((r.random(K),np.arange(K)//10)); dealt=np.concatenate([r.permutation(np.arange(i,min(K,i+10))) for i in range(0,K,10)]); U={};r2=[]
    for nm,Y in (("clean",X),("yardstick",X[dealt]),("nothing out",X[:,:1])):
        Q,sv,_=np.linalg.svd(Y*w[:,None],full_matrices=False); Q=Q[:,sv>1e-6*sv[0]]; P=np.eye(K)-Q@Q.T; U[nm]=[]
        for h in half:
            M=(R-E)[h].sum(0); M=(M+M.T)/w/w[:,None]; U[nm].append(np.linalg.eigh(P@M@P)[1][:,-1]/w)
            if nm!="nothing out": u0=np.linalg.eigh(M)[1][:,-1]; r2.append((nm,float(((Q.T@u0)**2).sum())))
    sco=lambda C:np.array([[u@(C[half[i^1]].sum(0)@u) for i,u in enumerate(U[k])] for k in U]); o=np.array([sco(R)]+[sco(cnt(t.shuf(r))) for _ in range(n)]); Z=((o-o[1:].mean(0))/o[1:].std(0)).sum(-1); z=(Z[0]-Z[1:].mean(0))/Z[1:].std(0)
    return dict(zip(U,z.tolist())),{k:float(np.mean([v for n_,v in r2 if n_==k])) for k in("clean","yardstick")}
def battery(L,seed=1):
    t=Text(L); m=M4(t); o={}; core=~t.top&~t.last&(t.j>1); B=bunch(t,m,seed=seed,n=60); o.update({"next 3, "+k:v for k,v in B["z"].items()}); o["kinds"]=B["kinds"]; m2={k:m[k] for k in("all","no 1-sign neighbors")}
    for nm,kw in (("core words only",dict(keep=core)),("next word only",dict(lags=(1,))),("2 and 3 on",dict(lags=(2,3))),("4 to 6 on",dict(lags=(4,5,6)))): o.update({f"{nm}, {k}":v for k,v in bunch(t,m2,seed=seed,n=60,**kw)["z"].items()})
    for nm,l in(("next 3",(1,2,3)),("2 and 3 on",(2,3))): z,q=resid(t,l,seed=seed); o.update({f"spelling out, {nm}, {k}":v for k,v in z.items()}); o.update({f"share spelling explains, {nm}, {k}":v for k,v in q.items()})
    for l in((1,2,3),(1,),(2,3)): z=theirs(L,l,seed,60); o[f"THEIRS lags {l}, common words, run"]=z[1]; o[f"THEIRS lags {l}, spelling, run"]=z[3]
    o["THEIRS common words, line"]=z[0]; return o
def job(a):
    k,i=a; L=mx.base(k) if k in("ZL","IT") else mx.make(("null",k,i),"kept"); return dict(k=k,i=i,o=battery(L,i if k in("ZL","IT") else 1))
if __name__=="__main__":
    from multiprocessing import Pool
    J=[(k,s) for k in("ZL","IT") for s in range(1,9)]+[("jackdaw",i) for i in range(64)]+[("kestrel",i) for i in range(64)]+[("shuffled",i) for i in range(10)]
    import os; F="mixlatin/attack/q1.jsonl"; done={(r["k"],r["i"]) for r in map(json.loads,open(F))} if os.path.exists(F) else set(); J=[j for j in J if j not in done]
    with Pool(4) as P, open(F,"a") as g:
        for o in P.imap_unordered(job,J): g.write(json.dumps(o)+"\n"); g.flush()
