"""Learn word boundary preferences off-sheet, then look across line breaks."""
from peel import *
def boundary(f):
    counts=Counter()
    for r in corpus.primary_lines():
        if fold[r.page]==f:continue
        for u,v in zip(r.tokens[1:-1],r.tokens[2:-1]):
            if ok(u) and ok(v):
                counts[u[-1],v[0]]+=1
    left=Counter();right=Counter()
    for (a,b),n in counts.items():left[a]+=n;right[b]+=n
    total=sum(left.values())
    return defaultdict(float,{(a,b):np.log2((counts[a,b]+2)/(n*m/total+2)) for a,n in left.items() for b,m in right.items()})
def run(draws=2999):
    models=[boundary(f) for f in [0,1]]
    names=policies+['first->second','second->third']
    vals=np.zeros((draws+1,len(names)))
    rng=np.random.default_rng(5)
    ct=0
    for p in ps:
        w=models[split(p)]
        # Use exactly the same transitions for each rule, without deleting
        # a line or joining around it. Match the small number of missing pairs.
        ij=[(r,s) for r,s in zip(p,p[1:]) if token(r,-1) and len(s.tokens)>=4 and all(token(s,j) for j in (0,1,2)) and strip(token(s),'one')]
        n=len(ij)
        if n<2:continue
        ct+=n
        m=np.zeros((n,n,len(names)))
        for i,(r,s) in enumerate(ij):
            for j,(_,t) in enumerate(ij):
                m[i,j]=[w[token(r,-1)[-1],strip(token(t),z)[0]] for z in policies]+[w[token(s,k)[-1],token(t,k+1)[0]] for k in (0,1)]
        order=np.tile(np.arange(n),(len(vals),1))
        rng.permuted(order[1:],axis=1,out=order[1:])
        vals+=m[np.arange(n),order].sum(axis=1)
    vals/=ct
    print(ct,'mean weight, excess over shuffles, null standard deviation, two-sided p')
    for k,label in enumerate(names+['four minus intact']):
        x=vals[:,k] if k<len(names) else vals[:,policies.index('four')]-vals[:,0]
        delta=x-x[1:].mean()
        print(label,*np.round([x[0],delta[0],delta[1:].std(),(abs(delta)>=abs(delta[0])).mean()],5))
if __name__=='__main__':run()
