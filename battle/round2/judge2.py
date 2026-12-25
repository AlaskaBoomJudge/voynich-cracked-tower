"""Judge 2 on all contestants. judge2.py main [rare] -> judge2_main.pkl (judge2_rare.pkl), judge2.py deals"""
from store import *; from detective import *; import time
LAM=.3
_m={}
def F_(t,rare,par): c=chunks_(t,150,rare,par); return np.array([x for x,_ in c]),[feats(l) for _,l in c]
def real(r,rare,par=True):
    k=(r,rare,par)
    if k not in _m: _m[k]=F_(halves(*ROUNDS[r])[1],rare,par)
    return _m[k]
# ---------- second detective: boosted two-way splits
def boost(X,y,w,V,seed,rounds=60,rate=.3):
    g=np.random.default_rng(seed); f=np.zeros(len(y)); o=np.zeros(len(V)); t=np.where(y>0,1.,0.); Q=np.quantile(X,(.1,.3,.5,.7,.9),axis=0)
    for _ in range(rounds):
        p=1/(1+np.exp(-f)); G=w*(t-p); H=w*p*(1-p)+1e-9; j=g.choice(X.shape[1],min(400,X.shape[1]),replace=False); L=X[:,j][None]>Q[:,j][:,None]; gl=np.einsum("i,kij->kj",G,L); hl=np.einsum("i,kij->kj",H,L); GG,HH=G.sum(),H.sum(); s=gl**2/(hl+1)+(GG-gl)**2/(HH-hl+1); a,b=np.unravel_index(s.argmax(),s.shape); q=Q[a,j[b]]; hi=rate*gl[a,b]/(hl[a,b]+1); lo=rate*(GG-gl[a,b])/(HH-hl[a,b]+1); f+=np.where(X[:,j[b]]>q,hi,lo); o+=np.where(V[:,j[b]]>q,hi,lo)
    return o
def loso_boost(Xr,gr,Xf,gf,seed):
    o=[]
    for s in sorted(set(gr)&set(gf)):
        i=gr!=s; j=gf!=s; X=np.r_[Xr[i],Xf[j]]; y=np.r_[np.ones(i.sum()),-np.ones(j.sum())]; w=np.r_[np.ones(i.sum()),np.full(j.sum(),i.sum()/j.sum())]; ok=(X>X.min(0)).sum(0)>=3; v=boost(X[:,ok],y,w,np.r_[Xr[~i],Xf[~j]][:,ok],seed); k=(~i).sum(); o.append((s,auc(v[:k],v[k:]),k*(~j).sum()))
    return o
def job(a):
    """one contestant, one match: per text the plain exam; the hard version; second detective; one family at a time"""
    i,r,rare,texts,par=a; gr,Fr=real(r,rare,par); X=texts if texts is not None else get(i,r); n=len(X); Y=[F_(t,rare,par) for t in X]; o=dict(plain=[],fam=defaultdict(list),boost=[])
    for k,(gf,Ff) in enumerate(Y):
        S=Space(Fr+Ff); A,C=S(Fr),S(Ff); o["plain"].append(loso(A,gr,C,gf,S.fam,LAM))
        if k<10 and not rare: [o["fam"][f].append(total(loso(A,gr,C,gf,S.fam,LAM,keep=S.fam==f))) for f in range(7)]
        if k<8 and not rare: o["boost"].append(loso_boost(A,gr,C,gf,k))
    if n>=20 and not rare:
        S=Space(Fr+sum((f for _,f in Y),[])); o["hard"]=loso(S(Fr),gr,S(sum((f for _,f in Y),[])),np.concatenate([g for g,_ in Y]),S.fam,LAM,tf=np.concatenate([[k]*len(g) for k,(g,_) in enumerate(Y)]))
    # what gives the program away: per feature, gap real minus fake in units of the spread between chunks, average of 10 texts
    G=defaultdict(list); R_={k:[f.get(k,0) for f in Fr] for k in set().union(*Fr)}
    for g,Ff in Y[:10]:
        for k in set(R_)|set().union(*Ff):
            a_=np.array(R_.get(k,[0]*len(Fr)),float); b=np.array([f.get(k,0) for f in Ff],float); G[k].append((a_.mean(),b.mean(),math.sqrt((a_.var()+b.var())/2)))
    o["gaps"]={k:tuple(np.mean(v,axis=0))+(len(v),) for k,v in G.items()} if not rare else None
    o["fam"]=dict(o["fam"]); return i,r,o
def deal(a):
    """both real halves in one hat: sheets dealt at random into two camps"""
    g,seed,rare=a; s=sheets(g); i=list(range(len(s))); random.Random(seed).shuffle(i); k=len(s)//2; A=[s[j] for j in sorted(i[:k])]; C=[s[j] for j in sorted(i[k:])]; (ga,Fa),(gc,Fc)=F_(A,rare,True),F_(C,rare,True); S=Space(Fa+Fc); return g,total(loso(S(Fa),ga,S(Fc),gc,S.fam,LAM)),total(loso_boost(S(Fa),ga,S(Fc),gc,seed))
if __name__=="__main__":
    t0=time.time(); rare="rare" in sys.argv; I=["REAL"]+RANKED+([] if rare else SIDES+CHEAT)
    with ProcessPoolExecutor(3) as p:
        if "deals" in sys.argv:
            D=defaultdict(list)
            for g,a,b in p.map(deal,[("home",s,False) for s in range(60)]+[("stars",s,False) for s in range(60)]): D[g].append((a,b))
            for g in D: x=np.array(D[g]); print("random deals of real sheets,",g,"right answers: detective %.3f (spread %.3f), second detective %.3f (%.3f)"%(x[:,0].mean(),x[:,0].std(),x[:,1].mean(),x[:,1].std()))
            pickle.dump(dict(D),open(R2/"judge2_deals.pkl","wb")); sys.exit()
        O={}
        for i,r,o in p.map(job,[(i,r,rare,None,True) for i in I for r in ROUNDS]):
            O[i,r]=o; print(i,r,"plain %.3f"%np.mean([total(x) for x in o["plain"]]),"" if rare else "hard %.3f second %.3f | "%(total(o["hard"]) if "hard" in o else np.nan,np.mean([total(x) for x in o["boost"]]))+" ".join("%.2f"%np.mean(o["fam"][f]) for f in range(7)),round(time.time()-t0),flush=True)
    pickle.dump(O,open(R2/("judge2_rare.pkl" if rare else "judge2_main.pkl"),"wb"))
