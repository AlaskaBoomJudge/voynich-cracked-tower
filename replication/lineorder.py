"""Exact conditional choice model for the order of k/t or ch/sh inside a line.
Enumerate every order with the observed count of each member at fixed family slots.
"""
from readers import *
from scipy.optimize import minimize
@lru_cache(None)
def orders(n,m):
    return np.array([[float(j in comb) for j in range(n)] for comb in itertools.combinations(range(n),m)])
names=('first','second','final','fraction','post_gap','gap_start','after_y','prefixed','adjacent','spaced')
def lineset(code,H,join=False,mode='later'):
    body=rawbody(code)
    for p in paragraphs(records(code)):
        for r in p if mode=='all' else p[1:]:
            ss=segments(body[loc(r)],join)
            ts=sum(ss,[]);prev=set(np.cumsum(list(map(len,ss)))[:-1])
            if mode=='nogap' and prev:continue
            if mode=='gap' and not prev:continue
            rows=[(i,parse(v)) for i,v in enumerate(ts) if ok(v) and parse(v)[1] in H]
            if mode=='inside':rows=[row for row in rows if 0<row[0]<len(ts)-1]
            if mode=='different' and len(set(z[2] for i,z in rows))<len(rows):continue
            n=len(rows)
            if n<2:continue
            z=[int(a[1]==H[1]) for i,a in rows];m=sum(z)
            if m==0 or m==n:continue
            A=orders(n,m);idx=int(np.argmax((A==z).all(1)))
            assert np.array_equal(A[idx],z)
            X=np.array([[i==0,i==1,i==len(ts)-1,i/(len(ts)-1),i>=min(prev,default=len(ts)),i in prev,
                         i>0 and end(ts[i-1])=='y',a[0]!='-'] for i,a in rows],float)
            pos=np.array([i for i,a in rows]);adj=np.diff(pos)==1
            # Sequences crossing a drawing have their own restart context.
            unbroken=np.array([not any(i<x<=j for x in prev) for i,j in zip(pos,pos[1:])])
            S=(A[:,1:]==A[:,:-1]).astype(float)
            V=np.column_stack([A@X,S@(unbroken&adj),S@(unbroken&~adj)])
            yield fold[r.page],meta[r.page]['sheet'],V-V[idx],r,rows
def fit(data,k):
    x=np.vstack([v[:,:k] for v in data])
    idx=np.cumsum([0]+[len(v) for v in data])
    def obj(w):
        exp=np.exp(x@w);Z=np.add.reduceat(exp,idx[:-1]);p=exp/np.repeat(Z,np.diff(idx))
        return np.log(Z).sum()+w@w,x.T@p+2*w
    opt=minimize(obj,np.zeros(k),jac=True,method='L-BFGS-B',options={'ftol':1e-11})
    assert opt.success
    return opt.x
def evalset(code,H,mode='later',join=False):
    ds=list(lineset(code,H,join,mode))
    scores=defaultdict(list);weights=[]
    for h in (0,1):
        train=[x for half,_,x,_,_ in ds if half!=h]
        coeff=[fit(train,k) for k in (8,10)];weights.append(coeff[-1])
        for half,s,x,r,rows in ds:
            if half!=h:continue
            loss=[math.log2(len(x))]+[math.log2(np.exp(x[:,:len(w)]@w).sum()) for w in coeff]
            scores[s].append(loss)
    y=np.array([np.sum(a,0) for a in scores.values()])
    n=np.array([len(a) for a in scores.values()])
    rng=np.random.default_rng(876)
    ix=rng.integers(0,len(n),(5000,len(n)));boot=y[ix].sum(1)/n[ix].sum(1)[:,None]
    print(code,H,mode,'join',join,len(ds),'mixed lines, mean bits per line uniform, context, +repeat',np.round(y.sum(0)/n.sum(),5))
    for j in (0,1):
        d=boot[:,j]-boot[:,j+1]
        print(('context','repeat')[j],'gain %.4f 95%% %.4f %.4f'%((y[:,j]-y[:,j+1]).sum()/n.sum(),*np.quantile(d,[.025,.975])))
    print('coefficients',np.round(np.mean(weights,0),3))
if __name__=='__main__':
    print(names)
    for H in (HEADS[:2],HEADS[2:]):
        for mode in ('later','all','nogap','inside','different','gap'):evalset('ZL',H,mode)
        evalset('ZL',H,join=True)
        for code in ('IT','RF'):evalset(code,H)
