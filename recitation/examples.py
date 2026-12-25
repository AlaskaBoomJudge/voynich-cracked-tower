"""Export actual forward / reverse counts. One vote per shared pair, not per repeated contact."""
from test_order import *
from collections import defaultdict
def underlying(hand,clean=False):
    t=defaultdict(list)
    for r,gs,first in rows(hand):
        j=0
        for s in gs:
            for i,(a,b) in enumerate(zip(s,s[1:])):
                if clean and (i==0 or i+2==len(s) or min(len(units(core(a))),len(units(core(b))))<2):continue
                if core(a)!=core(b):
                    t[core(a),core(b)].append(f'{r.page}.{r.locus}#{j+i+1} {a} {b}')
            j+=len(s)
    return t
def run(clean):
    ds={h:underlying(h,clean) for h in '123'}
    pairs={tuple(sorted(k)) for d in ds.values() for k in d}
    rowsout=[]
    for a,b in sorted(pairs):
        f,r=ds['2'][a,b],ds['2'][b,a]
        if len(r)>len(f):a,b=b,a
        rec=dict(a=a,b=b)
        for h,t in ds.items():
            rec['f'+h]=len(t[a,b]);rec['r'+h]=len(t[b,a]);rec['sample'+h]=' / '.join((t[a,b]+t[b,a])[:2])
        if sum(rec['f'+h]+rec['r'+h]>0 for h in ds)>=2:rowsout.append(rec)
    rowsout.sort(key=lambda r:r['r2']-r['f2'])
    print('inner long only',clean,'rows',len(rowsout))
    for a,b in itertools.combinations('123',2):
        shared=[r for r in rowsout if all(r['f'+h]+r['r'+h]>0 for h in [a,b])]
        z=Counter(np.sign((r['f'+a]-r['r'+a])*(r['f'+b]-r['r'+b])) for r in shared)
        print(a,b,len(shared),z[1],z[-1],z[0],(z[1]+z[0]*.5)/len(shared))
    if not clean:
        with (base/'shared_pairs.csv').open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(rowsout[0]));w.writeheader();w.writerows(rowsout)
if __name__=='__main__':
    run(False);run(True)
