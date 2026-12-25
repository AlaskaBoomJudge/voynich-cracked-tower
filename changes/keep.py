"""Predict whether a nonempty reduced remainder continues, using only earlier text and known layout."""
from moves import *
from scipy.optimize import minimize
from scipy.special import expit
from scipy.sparse import csr_matrix
def sample(ws):
    samples=[]
    for seg in groups(ws):
        if seg[0].hand not in '123':continue
        v=[units(core(w.text)) for w in seg];tail=[x[1:] for x in v]
        for i,w in enumerate(seg[:-1]):
            if not tail[i]:continue
            head,rest=v[i][0],tail[i]
            prev=i>0 and tail[i-1]==rest
            earlier=rest in tail[:max(0,i-1)]
            labels=[('hand',w.hand),('role',w.role),('opening',head),('raw_end',end(w.text)),('length',len(rest)),
                    ('pos',min(w.j,5)),('to_end',min(len(seg)-i-1,4)),('rest',rest),('specific',w.hand,rest),
                    ('form',core(w.text)),('surface',w.text)]
            samples.append((w,labels,prev,earlier,tail[i+1]==rest,prev and v[i-1]!=v[i]))
    return samples
def test(ex,k):
    train_set=np.array([w.half!=k for w,*_ in ex]);y=np.array([q[4] for q in ex],float)
    freq=Counter(t for q,live in zip(ex,train_set) if live for t in q[1])
    table={t:i for i,t in enumerate(t for t,v in freq.items() if v>=8)}
    alt=np.array([[r[2],r[3]] for r in ex],float)
    indptr=[0];indices=[]
    for _,labels,*_ in ex:
        indices.extend(table[t] for t in labels if t in table);indptr.append(len(indices))
    X=csr_matrix((np.ones(len(indices)),indices,indptr),shape=(len(ex),len(table)))
    A=X[train_set];Y=y[train_set];ps=[];effects=[]
    for m in [0,1,2]:
        prev=alt[train_set,:m]
        def fit(a):
            z=a[0]+A@a[1:1+A.shape[1]]+prev@a[1+A.shape[1]:];d=expit(z)-Y
            return np.sum(np.logaddexp(0,z)-Y*z)+np.dot(a[1:],a[1:]),np.r_[d.sum(),A.T@d,prev.T@d]+2*np.r_[0,a[1:]]
        res=minimize(fit,np.r_[-3.,np.zeros(A.shape[1]+m)],method='L-BFGS-B',jac=True,options={'ftol':1e-11,'maxiter':600})
        assert res.success
        a=res.x;effects.append(a[1+A.shape[1]:].round(3).tolist())
        ps.append(a[0]+X@a[1:1+X.shape[1]]+alt[:,:m]@a[1+X.shape[1]:])
    print('held out',k,'repeat weights',effects[1:])
    return np.stack(ps,axis=1)
def run(ws,save=False):
    ex=sample(ws);n=len(ex);y=np.array([q[4] for q in ex],float)
    z=np.zeros((n,3));sheet=encode([q[0].sheet for q in ex]);m=sheet.max()+1
    for k in (0,1):
        mask=np.array([q[0].half==k for q in ex]);z[mask]=test(ex,k)[mask]
    prob=expit(z);loss=(np.logaddexp(0,z)-y[:,None]*z)/np.log(2)
    rng=np.random.default_rng(738);w=rng.multinomial(m,[1/m]*m,size=4999)
    print('scores per 1000',np.round(1000*loss.mean(0),3))
    for a,b in [(0,1),(1,2),(0,2)]:
        s=np.bincount(sheet,weights=loss[:,a]-loss[:,b]);d=np.bincount(sheet)
        print(a,b,'bits gained per 1000',round(1000*float(s.sum()/d.sum()),3),np.percentile(1000*(w@s)/(w@d),[2.5,97.5]).round(3))
    for name,mask in [('all',[True]*n),('prev',[q[2] for q in ex]),('changed head',[q[5] for q in ex]),('earlier only',[q[3] and not q[2] for q in ex])]:
        print(name,int(y[mask].sum()),len(y[mask]),round(float(y[mask].mean()*100),2),'predicted rates',np.round(100*prob[mask].mean(0),2))
    if save:
        with (out/'continuation.csv').open('w',newline='') as f:
            wr=csv.writer(f);wr.writerow('current hand half current_form repeated_last repeated_earlier keep baseline last both'.split())
            for q,p in zip(ex,prob):
                t=q[0];wr.writerow([t.where(),t.hand,t.half,t.text,*map(int,q[2:5]),*np.round(p,6)])
if __name__=='__main__':
    for c,j in [('ZL',False),('IT',False),('RF',False),('ZL',True)]:
        print(c,j);run(stream(c,j),c=='ZL' and not j)
