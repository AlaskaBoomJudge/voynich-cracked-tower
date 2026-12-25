"""Join last study's eligible lower positions to every aligned upper word edge.
Keep native Yale coordinates apart from the readings for independent measurement."""
from pathlib import Path
import sys, csv, json, gzip, re, math, hashlib
from collections import defaultdict, Counter
import numpy as np
base=Path(__file__).resolve().parent
topdir=base.parent
sys.path.insert(0,str(topdir/'crossings'))
from overhead import matches, mapped, coords, readcsv, scans, indices
from PIL import Image
def write(name,rows):
    with (base/name).open('w',encoding='utf8',newline='') as f:
        it=iter(rows);first=next(it)
        w=csv.DictWriter(f,fieldnames=list(first));w.writeheader();w.writerow(first);w.writerows(it)
def read(name):return readcsv(base/name)
def tag(p,l,j):return f'{p}.{l}.{j}'
def sortcode(t):return hashlib.sha256(str(t).encode()).hexdigest()
def start(w):
    if w.startswith(('ch','sh')):return w[:2]
    if re.match('^c?[kptf]',w):return 'tall'
    return w[0]
def scale():
    return {p:float(np.median([b[3] for b in v])) for p,v in coords.items()}
def tables(data):
    reg=mapped(); widths=scale()
    boxes=[];lab=[]
    for (p,l),row in data.items():
        t=reg.get(p);s=widths[p]
        def imx(x):return round(t['x0']+x*t['sx'],3) if t else ''
        def imy(y):return round(t['y0']+y*t['sy'],3) if t else ''
        for j,a in row.items():
            w=a['text'];left=a['x'];right=a['x']+a['w'];y=a['y']+.5*a['h']
            k=tag(p,l,j)
            lab.append(dict(id=k,page=p,line=l,j=j,hand=a['hand'],sheet=''.join(a['sheet']),role=a['role'],text=w,opening=start(w),
                            ending=w[-1],s=s,x=left,x2=right,y=y,h=a['h'],nextq=a['q']))
            if not t:continue
            boxes.append(dict(id=k,page=p,line=l,j=j,left=imx(left),right=imx(right),center=imy(y),height=round(t['sy']*a['h'],3),
                      width=round(t['sx']*s,3),score=t['score']))
    return lab, boxes
def links(data):
    widths=scale();reg=mapped()
    frame=readcsv(topdir/'crossings/contexts.csv')
    out=[]
    for a in frame:
        p=a['page'];l=int(a['line']);j=int(a['j']);s=widths[p]
        b=data[p,l][j-1];c=data[p,l].get(j);above=data[p,l-1]
        assert b['text']==a['prev']
        x=b['x']+b['w']+.28*s
        actual=c['x']+.18*s if c else None
        qy=set()
        for i,u in above.items():
            left=u['x'];right=left+u['w']
            covered=left-.1*s-1.e-8<=x<=right+.1*s+1e-8
            for side in ('start','end'):
                ch=start(u['text']) if side=='start' else u['text'][-1]
                anchor=left+.10*s if side=='start' else right-.12*s
                d=(anchor-x)/s;d2=None if actual is None else (anchor-actual)/s
                if abs(d)>.8 and (d2 is None or abs(d2)>.8):continue
                close=int(covered and abs(d)<=.12000001)
                if close and ((ch=='q' and side=='start') or (ch=='y' and side=='end')):qy.add(ch)
                out.append(dict(id=tag(p,l,j),upper=tag(p,l-1,i),prev=tag(p,l,j-1),page=p,side=side,letter=ch,near=close,
                                dist=round(d,5),actual=round(d2,5) if d2 is not None else '',projected=round(reg[p]['x0']+reg[p]['sx']*x,3) if p in reg else '',
                                double=int(a['upper_q'])+int(a['upper_y'])))
        assert len(qy)==int(a['upper_q'])+int(a['upper_y'])
    return out
if __name__=='__main__':
    data=matches()
    lab,boxes=tables(data)
    edges=links(data);by={a['id']:a for a in boxes}
    write('words.csv',lab);write('boxes.csv',boxes);write('links.csv',edges)
    print(len(lab),len(boxes),len(edges))
    print(Counter((r['side'],r['letter']) for r in edges if r['near'] and r['upper'] in by))
    print(Counter((r['side'],r['letter']) for r in edges if r['near'] and r['double']<2))
    for h in '12345':
        ids={a['id'] for a in lab if a['hand']==h}
        print(h,Counter((r['side'],r['letter']) for r in edges if r['near'] and r['upper'] in by and r['upper'] in ids and (r['side'],r['letter']) in [('start','q'),('end','y'),('end','l'),('start','y')] ))
