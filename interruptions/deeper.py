"""Is there a width signal deeper than the two glyphs touching an ordinary space?"""
from spacing import *
from functools import lru_cache
@lru_cache(None)
def masks(a,b):
    L,R=units(a),units(b)
    if len(L)<2 or len(R)<2:return ()
    return ((L[-1],R[0]),(L[0],R[0]),(L[-1],R[-1]),(L[0],R[-1]),
            (L[-2],R[1]),(L[-2:],R[:2]),(a,b))
names='contact firsts lasts outer inner twobytwo whole'.split()
def tables(code,join):
    total=defaultdict(Counter)
    for e in edges(code,join):
        if e.tag=='plain':
            for j,k in enumerate(masks(e.a,e.b)):total[1-e.half,j][k]+=1
    lookup={}
    for (h,j),c in total.items():
        a,b=Counter(),Counter()
        for (u,v),n in c.items():a[u]+=n;b[v]+=n
        lookup[h,j]=c,a,b,c.total()
    def metric(h,j,uv):
        c,a,b,N=lookup[h,j];u,v=uv
        # Symmetric smoothed observed/expected score for sparse pairs.
        return math.log2((c[uv]+3)/(a[u]*b[v]/N+3))
    return metric
def fit(xs,f,controls):
    idx={};cols=[];row=[];res=[]
    for i,t in enumerate(xs):
        for k in controls:
            val=t[k] if k in t else (t['u'],t['v']) if k=='contact' else (t['page'],t['locus']) if k=='line' else (min(4,t['pos']),min(4,t['n']-t['pos']))
            cols.append(idx.setdefault((k,val),len(idx)));row.append(i)
        res.append([t['distance']]+[f(t['half'],j,uv) for j,uv in enumerate(masks(t['a'],t['b']))])
    X=csr_matrix((np.ones(len(cols)),(row,cols)),shape=(len(xs),len(idx)))
    Z=np.array(res)
    def residual(z):
        sol=lsmr(X,z,atol=1e-9,btol=1e-9,maxiter=4500)
        assert sol[1] in (1,2),sol[1]
        return z-X@sol[0]
    y=residual(Z[:,0])
    by=defaultdict(list)
    for i,t in enumerate(xs):by[meta[t['page']]['sheet']].append(i)
    print('controls',controls,len(xs),len(by),'metric, residual corr, gap change per SD of residual, approx 95%')
    for j,name in enumerate(names):
        if name in controls:continue
        x=residual(Z[:,j+1]);x/=np.sqrt(np.mean(x**2))
        delta=y@x/len(x);S=x*(y-delta*x)
        se=np.linalg.norm([S[g].sum() for g in by.values()])/len(x)
        print('%11s  %+.4f %+.5f [%+.5f,%+.5f]'%(name,np.corrcoef(x,y)[0,1],delta,delta-1.96*se,delta+1.96*se))
def run(code,join):
    print(code,join)
    metric=tables(code,join)
    ds=[t for t in dataset(code,join) if not t['marked'] and 0<=t['distance']<.5 and masks(t['a'],t['b'])]
    lengths={loc(r):len(r.words(not join)) for r in records(code)}
    for t in ds:t.update(half=fold[t['page']],u=end(t['a']),v=start(t['b']),n=lengths[t['page'],t['locus']])
    if code=='ZL' and not join:fit(ds,metric,['line','position','a','b'])
    fit(ds,metric,['line','position','a','b','contact'])
if __name__=='__main__':
    for c,j in [('ZL',False),('IT',False),('RF',False),('ZL',True)]:run(c,j)
