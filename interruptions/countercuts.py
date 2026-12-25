"""Leave every word on its actual line. Exchange gap indices within groups of equal size."""
from orient import *
def atcut(a,b):
    w=sign(cue(a)-cue(b));size=sign(len(a)-len(b));fallback=w or size
    return np.array([w>0,w<0,w==0,.5+.5*w,fallback>0,fallback<0,fallback==0,.5+.5*fallback])
def null(gs,key,seed=660):
    grouped=defaultdict(list)
    for r,a,b,_,_ in gs:
        if not all(map(ok,a+b)):continue
        grouped[key(r),len(a+b)].append((a+b,len(a)))
    n=0;actual=0;expect=0;sims=np.zeros(4999);sims2=np.zeros(4999)
    rng=np.random.default_rng(seed)
    for g in grouped.values():
        if len(set(k for t,k in g))<2:continue
        n+=len(g)
        A=np.array([[atcut(t[:k],t[k:]) for u,k in g] for t,z in g])
        actual+=np.trace(A,axis1=0,axis2=1);expect+=A.mean(1).sum(0)
        idx=np.arange(len(g));p=rng.permuted(np.tile(idx,(len(sims),1)),axis=1)
        sims+=A[idx,p,3].sum(1);sims2+=A[idx,p,7].sum(1)
    print('rows',n,'true',actual.round(2),'expected',expect.round(2))
    print('rule, hybrid randomized scores incl half-ties 95% and p>=',*[(np.quantile(z,[.025,.975]).tolist(),(1+sum(z>=actual[k]))/(1+len(z))) for z,k in [(sims,3),(sims2,7)]])
def run(code='ZL',join=False):
    later=[g for g in samples(code,join) if not g[3]]
    c=Counter((sign(cue(a)-cue(b)),sign(len(a)-len(b))) for r,a,b,i,d in later)
    print(code,join,len(later),'rule, size',sorted(c.items()))
    print('correct, incorrect, tie, incl half-ties. rule then rule+longer')
    print('all',sum(atcut(a,b) for r,a,b,i,d in later))
    for k in ['hand','page']:
        print('same',k,'same word count')
        null(later,lambda r:getattr(r,k))
if __name__=='__main__':
    for code in sources:run(code)
    run(join=True)
