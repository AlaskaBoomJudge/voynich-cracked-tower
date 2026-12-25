from ev import *; import multiprocessing as mp, pickle, time, sys
def fold(a):
    nm,k,lam,sc,ins,kw,M=a; S=stretches(nm); tr=[s for s in S if ins or s.leaf%5!=k]; te=[s for s in S if s.leaf%5==k]
    m=Model(tr,8,**kw); th=fit(m,m.groups,lam,80) if lam else np.zeros(m.np); ge=m.prep(te,12); rng=np.random.default_rng(k)
    return {s:[(g.words,[x.page for x,_,_ in g.src],sample(m,g,th,M,rng,s).astype(np.int8)) for g in ge] for s in sc},[th[m.do:]]
def go(P,nm,lam,sc=(1.,),ins=False,kw={},M=100):
    R=P.map(fold,[(nm,k,lam,sc,ins,kw,M) for k in range(5)],1); return {s:[g for r in R for g in r[0][s]] for s in sc},[r[1][0] for r in R]
if __name__=="__main__":
    P=mp.Pool(5); t=time.time(); D={}
    D["ZL uniform order"]=go(P,"ZL",0)[0][1.]
    r,th=go(P,"ZL",25,(1.,1.3,1.6)); print("dense weights",np.round(th,2).tolist())
    for s in r: D[f"ZL crossfit lam25 x{s}"]=r[s]
    pickle.dump(D,open("d1.pkl","wb"))
    for k,v in D.items(): report(k,[(w,p,q.astype(int)) for w,p,q in v])
    print(time.time()-t)
    for k,v in D.items(): print(k); infos([(w,p,q.astype(int)) for w,p,q in v])
    print(time.time()-t)
