"""Repetitions, length controls, and consistency checks after running the other scripts."""
from common import *
from itertools import combinations
from rules import family,branch

def check(xs,full):
    groups=defaultdict(list);openings=defaultdict(list)
    for v in xs:
        groups[v.pid].append(v);openings[tuple(v.t[:2])].append(v)
    print('distinct pairs',len(openings),'frequency histogram',Counter(map(len,openings.values())))
    d=[(v,u) for z in openings.values() for v,u in combinations(z,2)]
    print('same opening comparisons, same third, same fourth',len(d),sum(v.t[2]==u.t[2] for v,u in d),sum(v.t[3]==u.t[3] for v,u in d))
    for v in openings['daiin','shey']:print(v.r.page,v.r.locus,*v.t[:5])
    pairs=[(v,u,1/(len(z)-1)) for z in groups.values() for v,u in combinations(z,2)]
    for j in (0,1,2,3):
        for mode in ('glyph','eva'):
            def width(v):return sum(len(units(w)) if mode=='glyph' else len(w) for w in v.t[j:j+2])
            a,b,w=np.array([(width(v)-width(u),len(v.t)-len(u.t),p) for v,u,p in pairs]).T
            print(j+1,j+2,mode,'shorter pair predicts longer line %.4f'%np.average(.5-.5*np.sign(a*b),weights=w))
    if not full:return
    assert not {v.sheet for v in xs if v.half} & {v.sheet for v in xs if not v.half}
    with (folder/'swaps.csv').open(encoding='utf8') as f:swaps=list(csv.DictReader(f))
    assert len(swaps)==len(pairs)
    for mode in ('glyph','eva'):
        def width(v):return sum(len(units(w)) if mode=='glyph' else len(w) for w in v.t[:2])
        ys=[];wt=[]
        for (v,u,p),r in zip(pairs,swaps):
            assert (v.pid,v.r.locus,u.r.locus)==(r['paragraph'],r['locus_A'],r['locus_B'])
            if width(v)==width(u):ys.append(float(r['12>length.joint']));wt.append(p)
        print('same width',mode,len(ys),np.average(ys,weights=wt))
    with (folder/'forecasts.csv').open(encoding='utf8') as f:fore=list(csv.DictReader(f))
    for r in fore:
        t=r['task'];w=r['w'+r['target_position']]
        assert t!='mask' or family(w)
        assert int(r['actual'])==(B(w) if t=='ch/sh' else w.startswith('q'))
        assert 0<=float(r['p_left'])<=1
    print('forecasts checked',len(fore))
    for v in xs:
        if (v.r.page,v.r.locus) in [('f80v','18'),('f80v','40'),('f76r','53'),('f83r','25'),('f83r','26')]:print(v.r.page,v.r.locus,*v.t[:3],v.r.joins[:2])
if __name__=='__main__':
    check(rows(),True)
    print('joined')
    check(rows(merge=True),False)
