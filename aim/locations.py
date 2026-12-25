"""Measure the distant ends of the two signs and collect independent donors."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from collections import defaultdict,Counter
from pathlib import Path
import sys, csv, re, random
here=Path(__file__).resolve().parent
work=here.parent
sys.path[:0]=[str(work/'fit'),str(work/'descent')]
from align import apply
from measure import fit,image
from heads import detect
from PIL import Image
from scipy import ndimage as nd
import numpy as np
def read(f):
    with (here/(f+'.csv')).open(encoding='utf8',newline='') as file:return list(csv.DictReader(file))
def save(f,rows):
    with (here/(f+'.csv')).open('w',encoding='utf8',newline='') as file:
        w=csv.DictWriter(file,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def by(rows,f):
    out=defaultdict(list)
    for a in rows:out[a[f]].append(a)
    return out
def index(f):return {a['id']:a for a in read(f)}
def scan(p):
    for folder in ['data/raw/beinecke','touch/native']:
        file=work/folder/(p+'.jpg')
        if file.exists():return file
    raise FileNotFoundError(p)
def tone(z):
    y=z@np.array([.299,.587,.114])
    return (np.percentile(y,85)-y)/max(40,np.percentile(y,85)-np.percentile(y,2))
def inputs():
    v=read('../touch/readings')
    fix={a['page']:a for a in read('../fit/gaps')+read('../room/page_fix')}
    boxes={a['id']:apply(a,fix.get(a['page'])) for a in read('../descent/boxes')}
    return v, boxes,index('../descent/words'),index('../room/sites')
def head(img,b,kind,word):
    s=float(b['width']);q=kind=='q'
    x=float(b['left'])+.13*s if q else float(b['right'])-.065*s
    y=float(b['center'])+(.11 if re.search('[tkpf]',word) else -.08)*float(b['height'])
    u=detect(img,kind,x,y,s,float(b['height']))
    if not u:return
    return dict(ux=u[4],uy=u[5],uscore=round(u[1],4),size=u[2],upred=round(x,3),ypred=round(y,3))
def stem(g):
    if not g:return
    return dict(bx=float(g['stem']),by=float(g['oy']),lscore=min(float(g['pscore']),float(g['oscore'])),
                width=float(g['feet']),lx=float(g['ox']),lean=float(g['lean']),span=float(g['span']))
def collect():
    v,b,w,site=inputs()
    pitch=index('../room/pitch')
    reg=index('../fit/registered')
    targets=by(v,'page');live={a[k] for a in v for k in ['upper','id']}
    rng=random.Random(80971)
    pool=defaultdict(list)
    for i,a in b.items():
        p=a['page'];h=w[i]['hand'];word=w[i]['text']
        if p not in targets or h not in ('2','3') or i in live:continue
        if word.startswith('q'):pool[p,'q'].append(i)
        if word.endswith('y'):pool[p,'y'].append(i)
        if i in site and site[i]['text']==word and site[i]['main']=='1' and site[i]['letter'] in ('k','t') and (not site[i]['dx'] or abs(float(site[i]['dx']))>.32):
            pool[p,site[i]['letter']].append(i)
    donor=[];anchors=[]
    for p,li in targets.items():
        ink=image(p)
        z=np.array(Image.open(work/'data/raw/beinecke_half'/(p+'.jpg')).convert('L'),dtype='f')
        raw=np.maximum(nd.uniform_filter(z,31)-z-3,0.)
        def lower(i):
            t=reg.get(i) if p!='f115v' else None
            return stem(t if t else fit(ink,b[i],w[i]['text']))
        for a in li:
            i=a['id'];u=a['upper']
            if i not in b or w[i]['text']!=a['text']:continue
            t=lower(i)
            params=head(raw,b[u],a['kind'],a['upper_word'])
            if not t or not params:continue
            temp={k:a[k] for k in 'case id page hand sheet kind letter pre text upper upper_word pitch status zone agree other firm visual classified strong path'.split()}
            r=site[i];pr=pitch[i]
            anchors.append(dict(**temp,**t,**params,target=pr['target'],s=pr['s'],prior=r['prior'],dx=a['dx'],
                                x0=a['x'],y0=a['y'],scale=a['scale']))
        for k in 'qtky':
            ids=pool[p,k];rng.shuffle(ids)
            n=0
            for i in ids[:28]:
                a=w[i]
                if k in 'qy':
                    o=head(raw,b[i],k,a['text'])
                    if not o or o['uscore']<.63:continue
                    x=o['ux'];y=o['uy'];q=o['uscore']
                else:
                    o=lower(i)
                    if not o or o['lscore']<.60:continue
                    x=o['bx'];y=o['by'];q=o['lscore']
                if x<32 or x>z.shape[1]-32 or y<45 or y>z.shape[0]-45:continue
                n+=1
                donor.append(dict(id=i,page=p,hand=a['hand'],sheet=a['sheet'],text=a['text'],sign=k,x=x,y=y,score=q,n=n))
                if n==5:break
    save('anchors',sorted(anchors,key=lambda a:int(a['case'])))
    rng.shuffle(donor)
    donor.sort(key=lambda a:(a['hand'],a['sign'],a['n']))
    picked=[]
    for h in '23':
        for k in 'qykt':
            sel=[a for a in donor if a['hand']==h and a['sign']==k]
            print(h,k,len(sel))
            for a in sel[:50]:picked.append(dict(num=len(picked)+1,**a))
    save('donor_pool',donor);save('donors',picked)
    print('Anchors',len(anchors),Counter(a['hand'] for a in anchors))
    print('Not measured',[a['case'] for a in v if not any(r['case']==a['case'] for r in anchors)])
def photos():
    donors=read('donors')
    out=np.zeros((len(donors),96,100,3),'uint8')
    for p,g in by(donors,'page').items():
        with Image.open(scan(p)) as im:
            a=np.array(im.convert('RGB'));s=im.width/1400
        for b in g:
            x=float(b['x']);y=float(b['y']);r=24 if b['sign'] in 'qy' else 74
            sy,sx=np.mgrid[0:96,0:100]
            for c in range(3):out[int(b['num'])-1,:,:,c]=nd.map_coordinates(a[:,:,c],[((sy-r)/2+y+.5)*s-.5,((sx-50)/2+x+.5)*s-.5],order=1)
    out.tofile(here/'donors.rgb')
if __name__=='__main__':
    collect();photos()
