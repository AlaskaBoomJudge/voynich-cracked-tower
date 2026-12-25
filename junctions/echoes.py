"""Compare actual continuation to the same type of word in another line of the paragraph."""
from boundaries import *
from simulate import head

def test(xs,position=False):
    ds=list(links(xs))
    groups=defaultdict(list)
    for v,j,a,b in ds:
        key=(v.pid,end(a),a.startswith('sh'),head(b),j if position else None)
        groups[key].append((v,j,b))
    data=defaultdict(list)
    for group in groups.values():
        for v,j,b in group:
            pool=[t for u,k,t in group if v.pos!=u.pos]
            if not pool:continue
            for lag in range(1,min(6,j)+1):
                a=v.t[j-lag]
                if not ok(a):continue
                data[lag].append((v.sheet,a==b,sum(a==t for t in pool)/len(pool),a!=b and within_one_edit(a,b),
                                  sum(a!=t and within_one_edit(a,t) for t in pool)/len(pool)))
    print('match position',position,'lag, n, exact actual/control, edit actual/control, paired 95% intervals on differences (pp)')
    for lag,sub in sorted(data.items()):
        weights=defaultdict(lambda:np.zeros(5))
        for sh,*vals in sub:weights[sh]+=np.array([1,*vals])
        f=np.array(list(weights.values()))
        draws=np.random.default_rng(432).multinomial(len(f),np.ones(len(f))/len(f),5000)@f
        print(lag,len(sub),np.round(100*f[:,1:].sum(0)/len(sub),3),
              *[np.round(np.percentile(100*(draws[:,i]-draws[:,i+1])/draws[:,0],[2.5,97.5]),3) for i in (1,3)])
if __name__=='__main__':
    for merge in (False,True):
        print('joined',merge)
        for pos in (False,True):test(rows(merge=merge),pos)
