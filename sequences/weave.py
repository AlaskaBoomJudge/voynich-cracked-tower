"""Dissect the two-step return and check whether two interleaved series explain it."""
from tracks import *
from pulse import trails
def series_test(groups,reps,half=None,seed=448):
    rng=np.random.default_rng(seed)
    # Each array stores counts for three events from one family and for a
    # return with one event from the opposite family between.
    out=np.zeros((3,reps+1,4,2))
    for g in groups.values():
        if len(g)<3 or (half is not None and g[0][1].half!=half):continue
        a=np.array([HEADS.index(h) for h,x in g])
        whole=trails(a,rng,reps)
        by_family=np.zeros_like(whole);independent=np.zeros_like(whole)
        for k in (0,1):
            use=a//2==k;observed=a[use]
            if not len(observed):continue
            by_family[:,use]=trails(observed,rng,reps)
            independent[:,use]=observed
            independent[1:,use]=rng.permuted(independent[1:,use],axis=1)
        for i,t in enumerate([whole,independent,by_family]):
            assert np.array_equal(t[0],a)
            x,y,z=t[:,:-2],t[:,1:-1],t[:,2:]
            for k in (0,1):
                both=(x//2==k)&(z//2==k)
                for j in (0,1):
                    mask=both&(y//2==j)
                    out[i,:,k*2+j,0]+=mask.sum(1)
                    out[i,:,k*2+j,1]+=(mask&(x==z)).sum(1)
    print('half',half,'labels KT=K, ch/sh=C, observed windows, observed repeats, expected repeats, extra, % observed and expected')
    for j,name in enumerate(('four choices adjacent transitions fixed','family slots fixed only','family slots + each family transitions fixed')):
        z=out[j];print(name)
        for k,code in enumerate(['KKK','KCK','CKC','CCC']):
            n,r=z[0,k];u,v=z[1:,k].mean(0)
            print('%s %d %d %.1f %+.1f %.2f %.2f'%(code,n,r,v,r-v,100*r/n,100*v/u))
        obs=z[:,[1,2],1].sum(1)
        total=z[:,:,1].sum(1)
        for label,counts in [('alternating',obs),('all',total)]:
            print(label,'count, expected, central 95%, >=observed',int(counts[0]),round(counts[1:].mean(),2),np.round(np.percentile(counts[1:],[2.5,97.5])),np.mean(counts>=counts[0]))
def literal(groups):
    for keep in ['same line','literal triples','all three different remainders','different endings']:
        sets=defaultdict(list)
        for pid,g in groups.items():
            for (a,x),(b,y),(c,z) in zip(g,g[1:],g[2:]):
                if x.r.locus!=z.r.locus:continue
                if keep=='literal triples' and z.i!=x.i+2:continue
                if keep=='all three different remainders' and len(set(norm(v.w) for v in (x,y,z)))<3:continue
                if keep=='different endings' and parse(x.w)[2]==parse(z.w)[2]:continue
                if (a in HEADS[:2])==(b in HEADS[:2]) or (a in HEADS[:2])!=(c in HEADS[:2]):continue
                sets['KT' if a in HEADS[:2] else 'CS'].append((a,c))
        for key,pairs in sets.items():
            print(keep,key,len(pairs),Counter(pairs))
def clock_terminal(groups,lag=9,reps=399):
    # Permute final glyphs by position class in the paragraph.
    rng=np.random.default_rng(86)
    score=np.zeros((reps+1,4));count=np.zeros(4)
    for g in groups.values():
        if len(g)<=lag:continue
        vocab={v:i for i,v in enumerate(dict.fromkeys(t for t,x in g))}
        seq0=np.array([vocab[t] for t,x in g])
        m=np.tile(seq0,(reps+1,1))
        blocks=defaultdict(list)
        for i,(v,x) in enumerate(g):blocks[x.pos].append(i)
        for ix in blocks.values():m[1:,ix]=rng.permuted(m[1:,ix],axis=1)
        flags=[0 if x.r.locus==y.r.locus else 1 if x.pos==y.pos and x.pos!='body' else 2 if x.pos==y.pos=='body' else 3 for (a,x),(b,y) in zip(g,g[lag:])]
        eq=m[:,lag:]==m[:,:-lag]
        for k in set(flags):
            score[:,k]+=eq[:,np.array(flags)==k].sum(1);count[k]+=flags.count(k)
    print('lag',lag,'within, same non-body slot across lines, both body across, other across')
    print('n',count,'actual, position-controlled',np.round(100*score[0]/count,2),np.round(100*np.mean(score[1:],axis=0)/count,2))
    rate=score.sum(1)/count.sum()*100
    print('overall actual, mean, 95%',rate[0],rate[1:].mean(),np.percentile(rate[1:],[2.5,97.5]))
if __name__=='__main__':
    for merge in (False,True):
        streams=build(merge)
        print('joined',merge)
        literal(streams['wide'])
        series_test(streams['wide'],499)
        if not merge:
            for h in (0,1):series_test(streams['wide'],199,h)
        clock_terminal(streams['terminal'])
