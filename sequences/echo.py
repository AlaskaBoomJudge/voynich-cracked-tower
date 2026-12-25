"""Retention of one component as other components vary. Rates in percentage points."""
from tracks import *
from itertools import product
def report(rows):
    # Each observation has an observed event and its conditional chance expectation.
    acc=defaultdict(lambda:np.zeros(3))
    for x,a,b in rows:acc[x.sheet]+=np.array([1,a,b])
    if not acc:return
    f=np.stack(list(acc.values()))
    n,obs,ex=f.sum(0)
    rng=np.random.default_rng(132)
    scores=rng.multinomial(len(f),np.ones(len(f))/len(f),4000)
    z=scores@f
    ci=np.percentile((z[:,1]-z[:,2])/z[:,0]*100,[2.5,97.5])
    print('%5d %5.2f vs %5.2f delta %+.2f [%+.2f, %+.2f]'%(n,100*obs/n,100*ex/n,100*(obs-ex)/n,*ci))
def test_grid(streams):
    # Shuffle complete grid words among grid slots of each paragraph.
    groups=streams['head']
    totals=defaultdict(list)
    for g in groups.values():
        n=len(g)
        if n<2:continue
        forms=[parse(x.w)[1:] for _,x in g]
        ident=lambda a,b:(a[0]==b[0],a[1]==b[1])
        chance=Counter(ident(a,b) for i,a in enumerate(forms) for j,b in enumerate(forms) if i!=j)
        for i,((_,x),(_,y)) in enumerate(zip(g,g[1:])):
            if x.r.locus!=y.r.locus or y.i!=x.i+1:continue
            a,b=forms[i:i+2]
            for code in product((False,True),repeat=2):
                totals[code].append((x,ident(a,b)==code,chance[code]/n/(n-1)))
    print('same start? same ending? real vs intact word permutation in grid positions')
    for key,pairs in totals.items():
        print(key,end=' ');report(pairs)
    print('Literal consecutive runs, robust examples with no uncertain internal space')
    for name in ('head','ending','cell','prefix'):
        groups=streams[name]
        runs=[]
        for g in groups.values():
            curr=[]
            for a,x in g:
                if curr and (curr[-1][0]!=a or curr[-1][1].r.locus!=x.r.locus or curr[-1][1].i+1!=x.i):
                    runs.append(curr);curr=[]
                curr.append((a,x))
            runs.append(curr)
        print(name,'3+ runs',sum(len(r)>=3 for r in runs))
        seen=set()
        for run in sorted(runs,key=len,reverse=True):
            a,x=run[0]
            if a in seen or any(y.r.joins[y.i]==',' for _,y in run[:-1]):continue
            seen.add(a)
            print(a,where(x),' '.join(y.w for _,y in run))
            if len(seen)==3:break

def track(streams,scope,group):
    # Consecutive uses of the same two alternatives. Use actual token distances.
    print(scope,group)
    pairs=defaultdict(list);actual=[]
    for g in streams[scope].values():
        z=[(a,x) for a,x in g if a in group]
        if len(z)<2:continue
        n=len(z);p=sum(k*(k-1) for k in Counter(a for a,x in z).values())/n/(n-1)
        for (a,x),(b,y) in zip(z,z[1:]):
            jump=y.i-x.i if x.r.locus==y.r.locus else None
            label='across' if not jump else 'adjacent' if jump==1 else 'skip1-3' if jump<5 else 'skip4+'
            pairs[label].append((x,a==b,p))
            if jump==1:
                if parse(x.w)[2]!=parse(y.w)[2]:pairs['different ending*'].append((x,a==b,p))
                actual.append((a,x,b,y))
    print('actual vs paragraph count baseline, positions of the two alternatives fixed')
    for label in ['adjacent','skip1-3','skip4+','across','different ending*']:
        print(label,end=' ');report(pairs[label])
    print('*unadjusted paragraph baseline; also use matched checks below')
    print('adjacent 2x2',Counter((a,b) for a,x,b,y in actual))
    # Reassign right choices between paired observations in a covariate stratum.
    # This descriptive comparison allows overlapping pairs. No permutation p-value.
    for k in ['paragraph','paragraph+before','hand+before+after','page+before+after','different endings (hand+before+after)']:
        sets=defaultdict(list)
        for a,x,b,y in actual:
            before=end(x.w);after=parse(y.w)[2]
            if k.startswith('different') and after==parse(x.w)[2]:continue
            context=(y.r.hand,parse(y.w)[0],before,after)
            key={'paragraph':(x.r.page,nextid[x.r.page,x.r.locus]),'paragraph+before':(x.r.page,nextid[x.r.page,x.r.locus],before),
                 'page+before+after':(y.r.page,)+context}.get(k,context)
            sets[key].append((a,x,b,y))
        results=[]
        for z in sets.values():
            c=Counter(b for a,x,b,y in z)
            if len(c)<2 or len({a for a,x,b,y in z})<2:continue
            for a,x,b,y in z:results.append((x,a==b,c[a]/len(z)))
        # Hand strata span sheets. Compute actual and expected rates only.
        if results:
            print('matched',k,len(results),np.round(np.array([np.mean([a for _,a,b in results]),np.mean([b for _,a,b in results])])*100,2))
    print('adjacent by sheet half')
    for j in (0,1):report([z for z in pairs['adjacent'] if z[0].half==j])

nextid={(r.page,r.locus):i for i,p in enumerate(allparas()) for r in p}
if __name__=='__main__':
    for merged in (False,True):
        print('joined',merged)
        streams=build(merge=merged)
        test_grid(streams)
        for scope in ['wide','head']:
            for g in [HEADS[:2],HEADS[2:]]:track(streams,scope,g)
