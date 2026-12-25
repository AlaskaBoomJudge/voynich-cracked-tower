"""Exact alignment of existing page coordinates to the transition study. No new material."""
from pathlib import Path
import csv,sys,json,itertools,math
from dataclasses import dataclass
from collections import Counter,defaultdict
from functools import lru_cache
import numpy as np
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'restrictions'))
from atlas import stream,units,core,groups,sets,encode
from moves import meta,rawbody,records,segments,loc
sys.path.insert(0,str(root.parent/'interruptions'))
from coordinates import get,mapping
sys.path.insert(0,str(root.parent/'restrictions'))
sys.path.insert(0,str(root))
readings=[('ZL',False),('ZL',True),('IT',False),('RF',False)]
def name(c,j):return c+('_join' if j else '')
def save(path,header,rows):
    with (root/path).open('w',newline='',encoding='utf8') as f:
        wr=csv.writer(f);wr.writerow(header.split())
        for row in rows:wr.writerow(row)
@dataclass(frozen=True)
class Box:
    width:float
    gap:float
    run:int
    past:int
    x:int
    w:int
    scale:float
    @property
    def paired(self):
        return np.isfinite(self.gap)
def ixword(a):return a.page,a.locus,a.j
def nunit(x):return len(units(x))
@lru_cache(None)
def indices(c='ZL',join=False):
    w=stream(c,join)
    idx={ixword(a):i for i,a in enumerate(w)}
    assert len(idx)==len(w)
    return w,idx
@lru_cache(None)
def boxes(c='ZL',join=False):
    w,idx=indices(c,join)
    source=get();out={}
    for p,rs in itertools.groupby(records(c),key=lambda a:a.page):
        if p not in source:continue
        rows=list(rs);bs=source[p]
        scale=float(np.median([q[3] for q in bs]))
        if scale<=0:continue
        toks=[s for a in rows for s in a.words(not join)]
        mp=mapping(toks,bs);offset=0
        for row in rows:
            ts=row.words(not join);m=offset;offset+=len(ts)
            if row.kind!='P' or row.subkind not in ('0','1'):continue
            for k,x in enumerate(ts[:-1]):
                i=idx.get((p,row.locus,k+1))
                if i is None or w[i+1].before!='plain':continue
                assert (w[i].text,w[i+1].text)==(x,ts[k+1])
                j,run=mp.get(m+k,(-1,0))
                if j<0:continue
                t,X,Y,W,H=bs[j]
                if min(W,H)<=0:continue
                assert t==x
                past=0
                while past<min(k,3) and mp.get(m+k-past-1,(-2,0))[0]==j-past-1:past+=1
                gap=np.nan
                if mp.get(m+k+1,(-2,0))[0]==j+1:
                    u,A,B,C,D=bs[j+1]
                    if A>X and min(C,D)>0 and abs(B+D/2-Y-H/2)<=1.5*scale:
                        assert ts[k+1]==u
                        gap=(A-X-W)/scale
                assert i not in out
                out[i]=Box(W/scale,gap,run,past,X,W,scale)
    return out
@lru_cache(None)
def pixel():
    w,idx=indices('ZL',True)
    rr=json.loads((root.parent/'results/ink/aligned.json').read_text())
    sizes=defaultdict(list);raw=rawbody('ZL')
    for r in rr:sizes[r['folio']].extend(v['x1']-v['x0'] for v in r['words'])
    out={}
    for r in rr:
        p,l=r['folio'],r['locus']
        if '<->' in raw[p,l]:continue
        scale=float(np.median(sizes[p]))
        for a,b in zip(r['words'],r['words'][1:]):
            if a['index']+1!=b['index'] or max(a['fit'],b['fit'])>.25:continue
            i=idx.get((p,l,b['index']))
            if i is None:continue
            assert (w[i].text,w[i+1].text)==(a['text'],b['text'])
            assert w[i+1].before=='plain'
            size=a['x1']-a['x0']
            out[i]=Box(size/scale,(b['x0']-a['x1'])/scale,0,0,a['x0'],size,scale)
    return out
def samples(c='ZL',j=False,mode='pair'):
    w=stream(c,j)
    if mode=='text':return w,{i:None for i in sets(w)[0]}
    if mode=='image':
        assert c=='ZL' and j
        return w,pixel()
    d=boxes(c,j)
    if mode=='pair':d={i:b for i,b in d.items() if b.paired}
    elif mode=='left':d={i:b for i,b in d.items() if b.past>=2}
    elif mode=='strict':d={i:b for i,b in d.items() if b.paired and b.run>=4 and -.1<=b.gap<.5}
    elif mode!='any':raise ValueError(mode)
    return w,d
def count(c,j,mode):
    w,d=samples(c,j,mode)
    for h in ['all',*'12345']:
        z=[i for i in d if h=='all' or w[i].hand==h]
        a=[i for i in z if w[i].text[-1] in 'slr']
        q=[i for i in a if w[i+1].text.startswith('q')]
        sh=[i for i in z if w[i].text.startswith(('sh','ch'))]
        yield [name(c,j),mode,h,len(z),len({w[i].page for i in z}),len({w[i].sheet for i in z}),len(a),len(q),len(sh)]
if __name__=='__main__':
    rows=[]
    for c,j in readings:
        for mode in ['text','any','left','pair','strict']+(['image'] if c=='ZL' and j else []):
            z=list(count(c,j,mode));rows+=z;print(*z[0])
    save('coverage.csv','reading sample hand joins pages sheets slr q_after_slr ch_or_sh',rows)
