"""Maintain paragraph position and hand while breaking the actual pairing."""
from peel import *
from switch import examples
from wheel import labels,code
def check():
    pairs=list(examples(ps))
    # Restrict to disjoint adjacent pairs for each randomization. Require
    # both o/qo slots and shuffle only the lower q choice, preserving position.
    for h in ['all','1']:
        for parity in [None,0,1]:
            lists=defaultdict(list)
            for p,x,y,i,j in pairs:
                if (h!='all' and group(p)[2]!=h) or (parity!=None and i%2!=parity):continue
                lists[group(p),i].append((x,y))
            rng=np.random.default_rng(934)
            diff=np.zeros(10000)
            for values in lists.values():
                u,v=np.array(values).T
                v=np.tile(v,(len(diff),1))
                rng.permuted(v[1:],axis=1,out=v[1:])
                diff+=(v!=u).sum(axis=1)
            print(h,parity,'observed',diff[0],'total',sum(len(v) for v in lists.values()),'matched mean',diff[1:].mean(),'upper p',(diff>=diff[0]).mean())
    # Does the high third-line q count follow mechanically from the previous
    # line opening? Use later positions to predict it, matching within group.
    training=defaultdict(list)
    query=defaultdict(list)
    for p in ps:
        for i,(r,s) in enumerate(zip(p,p[1:])):
            a,b=token(r),token(s)
            if not a or not b:continue
            dest=query if i==0 else training
            dest[group(p),labels[code(units(a)[0])]].append((int(b.startswith('q')),b.startswith(('o','qo'))))
    for sub in [False,True]:
        results=[]
        for k,s in query.items():
            valid=lambda v:[x for x,y in v if not sub or y]
            base=valid(training[k])
            if len(base)>=5:
                results.extend((x,np.mean(base)) for x in valid(s))
        print('Limit lower to o/qo?',sub,len(results),'line 3 q actual, expected from later with same upper and metadata',np.sum(results,axis=0))
if __name__=='__main__':check()
