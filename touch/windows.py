"""Index the two rows in scan coordinates. Extract raw unmodified pixels for review."""
from native import *
import numpy as np,random,sys
from collections import defaultdict
def read(f):
    with (base/(f+'.csv')).open(encoding='utf8',newline='') as h:return list(csv.DictReader(h))
def save(f,items):
    with (base/(f+'.csv')).open('w',encoding='utf8',newline='') as h:
        w=csv.DictWriter(h,fieldnames=items[0].keys());w.writeheader();w.writerows(items)
def scan(p):
    name=p+'.jpg'
    return (source if (source/name).exists() else cache)/name
W,H=174,148
def prepare():
    sites=[r for r in read('../room/sites') if r['main']==r['hit']=='1' and r['letter'] in 'kt']
    assert len(sites)==407
    pitch={a['id']:a for a in read('../room/pitch')}
    reg={a['id']:a for a in read('../fit/registered') if a['page']!='f115v'}
    words={r['id']:r['text'] for r in read('../descent/words')}
    geo={a['id']:a for a in read('../room/geometry')}
    info=records();by=defaultdict(list);v=[]
    # Initial shuffle was Random(1819), stable cached-first. Never reorder
    # manual visual ratings if more pages are cached in the future.
    order={s:i for i,s in enumerate((base/'cases.txt').read_text().split())}
    sites.sort(key=lambda a:order[a['id']])
    assert list(order)==[a['id'] for a in sites]
    for j,a in enumerate(sites,1):
        u=a['id'];p=a['page'];b=pitch[u];g=reg.get(u);m=info[p]
        s=m['width']/1400
        x=round((float(b['target'])+.5)*s-.5)-87
        y=round((float(b['above_row'])+.5)*s-.5)-115
        def rel(c,axis):return round((float(g[c])+.5)*s-.5-axis,2) if g else ''
        r=dict(case=j,**{f:a[f] for f in 'id page hand sheet line j text letter pre upper kind dx other blocked tight'.split()},
            x=x,y=y,scale=round(s,6),scan=m['id'],upper_word=words.get(a['upper'],''),pitch=b['above'],neighbors=geo[u]['nearby2'],
            projected_x=round(87+float(a['dx'])*float(b['s'])*s,1),stem=rel('stem',x),oval=rel('ox',x),base_y=rel('oy',y),
            quality=min(float(g['oscore']),float(g['pscore'])) if g else '')
        v.append(r);by[p].append(r)
    save('windows',v)
    partial='--start' in sys.argv
    z=np.zeros((407,H,W,3),np.uint8)
    n=0
    for p,li in by.items():
        if partial and li[0]['case']>120:continue
        with Image.open(scan(p)) as f:
            assert f.size==(info[p]['width'],info[p]['height'])
            ar=np.asarray(f.convert('RGB'))
        for r in li:
            x=r['x'];y=r['y']
            assert min(x,y)>=0
            z[r['case']-1]=ar[y:y+H,x:x+W];n+=1
    z[:n].tofile(base/('preview.rgb' if partial else 'review.rgb'))
    print(n,'of',len(v),'native windows',len(by),'faces')
if __name__=='__main__':prepare()
