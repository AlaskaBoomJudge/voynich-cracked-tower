"""Explicit event streams. Never bridge paragraph boundaries."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'vocabulary'))
from lexicon import *
from itertools import groupby
folder=Path(__file__).resolve().parent
HEADS=('k','t','ch','sh')
ENDS=tuple('edy eey aiin ol ey eedy y ar ain al or eol'.split())
@lru_cache(None)
def parse(w):
    n=norm(w);h=start(n)
    return w[:cut(w)] or '-',h,n[len(h):]
def tags(x):
    w=x.w;p,h,s=parse(w)
    if h in HEADS:
        yield 'wide',h
        if s in ENDS:
            yield 'head',h
            yield 'ending',s
            yield 'cell',h+s
            yield 'class','KT' if h in HEADS[:2] else 'CS'
            yield 'kt' if h in HEADS[:2] else 'bench',h
    if h in ('k','t','p','f'):yield 'tall',p
    if p!='-':yield 'prefix',p
    if h=='a':yield 'd',p
    if w.startswith(('qo','o')):
        yield 'q',w[0]
        if x.i==0 and not x.r.para_start:yield 'margin',w[0]
    yield 'terminal',end(w)
    yield 'length',str(len(units(w)))

def build(merge=False,byline=False):
    result=defaultdict(lambda:defaultdict(list))
    for para in allparas():
        paragraph=para[0].page+'.'+para[0].locus
        for r in para:
            ident=r.page+'.'+r.locus if byline else paragraph
            t=words(r,merge)
            for i,w in enumerate(t):
                if not ok(w):continue
                x=Event(r,i,t)
                for k,a in tags(x):result[k][ident].append((a,x))
    return result

def seq(groups,half=None):
    return [[a for a,x in g] for g in groups.values() if half is None or g[0][1].half==half]
def where(x):return x.r.page+'.'+x.r.locus+'#'+str(x.i+1)
primary=('head','ending','cell','class','kt','bench','wide','tall','prefix','d','q','margin')
if __name__=='__main__':
    streams=build()
    refs={(r.page,r.locus):r for p in allparas() for r in p}
    packed=defaultdict(dict)
    for name,groups in streams.items():
        for pid,g in groups.items():
            for a,x in g:packed[pid,x.r.page,x.r.locus,x.i+1][name]=a
    with (folder/'streams.csv').open('w',encoding='utf8',newline='') as f:
        wr=csv.writer(f);wr.writerow(['paragraph','page','locus','position','half','hand','source','remainder',*primary,'terminal','length'])
        for (pid,page,loc,i),features in packed.items():
            r=refs[page,loc];w=r.tokens[i-1]
            wr.writerow([pid,page,loc,i,fold[page],r.hand,w,norm(w),*[features.get(k,'') for k in primary+('terminal','length')]])
    print('number of events',len(packed))
    for k in primary:print(k,Counter(a for g in streams[k].values() for a,x in g).most_common(12))
