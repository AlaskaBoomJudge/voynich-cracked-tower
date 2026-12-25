"""Can one-off remainders be cut into two independently common remainders?"""
from lexicon import *
from functools import lru_cache

def test(xs,reps=100,save=True):
    refs=byhalf(xs,3);total=refs[0]+refs[1]
    single=[x for x in xs if total[norm(x.w)]==1]
    ts=[units(norm(x.w)) for x in single]
    @lru_cache(None)
    def split(h,t):
        c=refs[1-h]
        opts=[]
        for i in range(2,len(t)-1):
            a,b=''.join(t[:i]),''.join(t[i:])
            if c[a] and c[b]:opts.append((min(c[a],c[b]),c[a]*c[b],a,b))
        return max(opts,default=(0,0,'',''))
    real=[split(x.half,t) for x,t in zip(single,ts)]
    if save:
        with (dest/'singletons.csv').open('w',newline='',encoding='utf8') as f:
            wr=csv.writer(f);wr.writerow(['page','locus','word_no','original','remainder','units','left','right','left_other_half','right_other_half','both_at_least_3'])
            for x,t,(n,_,a,b) in zip(single,ts,real):
                c=refs[1-x.half];wr.writerow([x.r.page,x.r.locus,x.i+1,x.w,norm(x.w),len(t),a,b,c[a],c[b],int(n>=3)])
    # Shuffle the next unit independently after each current unit, at fixed position,
    # word length and sheet half. Preserves ALL position-specific adjacent-pair counts.
    buckets=defaultdict(list)
    for x,t in zip(single,ts):
        for i in range(1,len(t)):buckets[x.half,len(t),i,t[i-1]].append(t[i])
    def draws(rng):
        pool={k:v.copy() for k,v in buckets.items()}
        for v in pool.values():rng.shuffle(v)
        for x,t in zip(single,ts):
            s=[t[0]]
            for i in range(1,len(t)):s.append(pool[x.half,len(t),i,s[-1]].pop())
            yield tuple(s)
    def metrics(z):
        vals=[(split(x.half,t)[0],refs[1-x.half][''.join(t)]>0,t!=u) for x,t,u in zip(single,z,ts)]
        n,seen,diff=np.array(vals).T
        return [*(sum(n>=k) for k in (1,3,5,10)),100*np.mean(n[seen==0]>=3),sum(seen),sum(diff)]
    print('n',len(single),'eligible 4+ units',sum(len(t)>=4 for t in ts))
    print('both parts attested 1/3/5/10, % 3+ given whole absent on opposite half, seen wholes, changed')
    print('real',np.round(metrics(ts),3))
    rng=random.Random(34)
    simulations=[metrics(list(draws(rng))) for _ in range(reps)]
    print('synthetic 5/50/95',np.round(np.percentile(simulations,[5,50,95],axis=0),3))
    print('splittable by length, n and both >=3',[(k,sum(len(t)==k for t in ts),sum(len(t)==k and n>=3 for t,(n,*_) in zip(ts,real))) for k in sorted(set(map(len,ts)))])
if __name__=='__main__':
    test(sample())
    print('joined')
    test(sample(True),50,False)
