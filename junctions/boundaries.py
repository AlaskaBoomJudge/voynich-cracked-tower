"""Transitions at literal word boundaries in ZL3b. All paths relative to this project."""
import sys
from pathlib import Path
dest=Path(__file__).resolve().parent
sys.path.insert(0,str(dest.parent/'pair'))
from common import *
from functools import lru_cache
from itertools import product

def links(xs,strict=False):
    for v in xs:
        for i,(a,b) in enumerate(zip(v.t,v.t[1:-1])):
            if not (ok(a) and ok(b)):continue
            if strict and (',' in v.r.joins[max(0,i-1):i+2] or min(len(units(a)),len(units(b)))<2):continue
            yield v,i+1,a,b

def counts(d,block='para'):
    # Expected counts under exchange of right words only within the chosen block.
    obs=Counter();blocks=defaultdict(list);expect=Counter()
    for v,j,a,b in d:
        x,y=end(a),start(b);obs[x,y]+=1
        key=(v.pid,j) if block=='para' else (v.r.page,j) if block=='page' else (v.pid,v.pos)
        blocks[key].append((x,y))
    for g in blocks.values():
        left,right=map(Counter,zip(*g))
        for x,n in left.items():
            for y,m in right.items():expect[x,y]+=n*m/len(g)
    return obs,expect

def table(xs,name,save=False,strict=False):
    d=list(links(xs,strict))
    print(name,len(xs),len(d))
    sets=[counts(d)]+[counts([r for r in d if r[0].half==k]) for k in (0,1)]+[counts(d,k) for k in ('page','line')]
    c,e=sets[0]
    if save:
        with (dest/'transitions.csv').open('w',newline='',encoding='utf8') as f:
            wr=csv.writer(f)
            wr.writerow(['ending','start','row_total','p_start']+[t+'_'+u for t in ('paragraph','half0','half1','page','line') for u in ('observed','expected')])
            for x in sorted({x for x,y in c}):
                s=sum(n for (z,y),n in c.items() if z==x)
                for y in sorted({y for x,y in c}):
                    wr.writerow([x,y,s,round(c[x,y]/s,7)]+[v for h,g in sets for v in (h[x,y],round(g[x,y],3))])
    print('obs/expected (paragraph, half 0, half 1, page, same line)')
    for key in [('y','a'),('r','a'),('s','a'),('n','k'),('n','l'),('r','k'),('r','l'),('o','l'),('l','k'),('y','q'),('n','ch'),('r','q')]:
        print(*key,*['%d/%.1f'%(h[key],g[key]) for h,g in sets])
    print('smallest observed / expected among edges with >=40 expected, each half >=10 expected')
    eligible=[k for k,n in e.items() if n>=40 and min(g[k] for h,g in sets[1:3])>=10]
    print(len(eligible),sorted((round(c[k]/e[k],3),k) for k in eligible)[:8])
    print('largest expectation for any observed zero',max([(round(n,2),k) for k,n in e.items() if not c[k]],default=None))
    if save:
        with (dest/'edges.csv').open('w',newline='',encoding='utf8') as f:
            wr=csv.writer(f);wr.writerow(['page','locus','hand','test_half','left_position','left','right','ending','start','separator'])
            for v,j,a,b in d:wr.writerow([v.r.page,v.r.locus,v.r.hand,v.half,j,a,b,end(a),start(b),v.r.joins[j-1]])

if __name__=='__main__':
    table(rows(),'main',True)
    table(rows(merge=True),'joined')
    table(rows(),'exclude one-unit words and uncertain adjacent boundaries',strict=True)
    table(rows(group='short',minimum=4,clean=3),'short')
