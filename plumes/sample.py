"""An inspection frame using only existing word alignments. No scan pixels are written."""
from pathlib import Path
import sys,json,csv
from collections import Counter,defaultdict
import numpy as np
root=Path(__file__).resolve().parent
work=root.parent
ink=work/'results/ink'
def read(p):return json.loads(p.read_text(encoding='utf8'))
def write(fn,rows):
    with (root/fn).open('w',encoding='utf8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def code(s):
    x=318731
    for ch in s:x=(x*31+ord(ch))%2147483647
    return x
def frame():
    allrows=read(ink/'aligned.json')
    info={p:read(ink/(p+'.json')) for p in sorted({r['folio'] for r in allrows})}
    lst=[]
    for r in allrows:
        p=r['folio'];s=info[p]
        for a in r['words']:
            if not a['text'].startswith(('ch','sh')) or a['fit']>.25:continue
            tag='.'.join(map(str,(p,r['locus'],a['index'])))
            x=a['x0'];y=a['y']+int(np.floor(.5+s['shear']*(x+30-s['size'][0]/2)))
            lst.append(dict(tag=tag,page=p,locus=r['locus'],j=a['index']+1,text=a['text'],x=x,y=y,width=a['x1']-x,pitch=s['pitch'],fit=a['fit']))
    assert len(set(t['tag'] for t in lst))==len(lst)
    a=[t for t in lst if t['text'].startswith('sh')]
    b=sorted([t for t in lst if t['text'].startswith('ch')],key=lambda t:code(t['tag']+'control'))[:103]
    assert len(a)==197 and len(b)==103
    return [dict(id=i+1,**r) for i,r in enumerate(sorted(a+b,key=lambda r:(r['page'],code(r['tag']+'mask'))))]
if __name__=='__main__':
    t=frame()
    write('viewports.csv',[{k:r[k] for k in ('id','page','x','y','pitch')} for r in t])
    print('Native source positions',len(t),'on',len({r['page'] for r in t}),'pages')
