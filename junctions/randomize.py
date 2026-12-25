"""Randomize prefix flags within local spelling contexts while retaining repeated targets."""
from boundaries import *
from switches import cases,extra
from itertools import product
def simulate(ds,p,name,seed=344,reps=5000):
    pool=cases(ds,p)
    obs=[];pairs=[];meta=[]
    for key,groups in pool.items():
        ids=[[],[]]
        for side,group in enumerate(groups):
            for v,j,a,b in group:
                ids[side].append(len(obs));obs.append(int(b.startswith(p)))
                meta.append((v.r.hand,key[-1],end(a),v.r.section,j==len(v.t)-1,v.r.page))
        pairs.extend(product(*ids))
    i,j=np.array(pairs).T
    flags=np.array(obs,dtype=np.int8)
    print(name,p,'n',len(obs),'pairs',len(i),'forward',sum(flags[j]>flags[i]),'reverse',sum(flags[j]<flags[i]))
    rng=np.random.default_rng(seed)
    for level in (2,3,5,6):
        buckets=defaultdict(list)
        for k,r in enumerate(meta):buckets[r[:level]].append(k)
        counts=np.zeros((reps,2),int)
        for step in range(0,reps,500):
            sample=np.tile(flags,(500,1))
            for ix in buckets.values():
                if len(ix)>1 and 0<sum(obs[k] for k in ix)<len(ix):
                    sample[:,ix]=rng.permuted(sample[:,ix],axis=1)
            diff=sample[:,j]-sample[:,i]
            counts[step:step+500,0]=(diff>0).sum(axis=1)
            counts[step:step+500,1]=(diff<0).sum(axis=1)
        print('level',level,'mean forward/reverse',counts.mean(0).round(2),'5-95% ranges',np.percentile(counts,[5,95],axis=0).astype(int).tolist(),'fraction zero reversals',np.mean(counts[:,1]==0))
if __name__=='__main__':
    xs=rows();rest=list(extra(xs));base=list(links(xs))
    final=[(v,len(v.t)-1,v.t[-2],v.t[-1]) for v in xs+rest if len(v.t)>=2 and all(map(ok,v.t[-2:]))]
    for p in 'dq':
        simulate(base,p,'main')
        simulate(base+list(links(rest))+final,p,'all')
