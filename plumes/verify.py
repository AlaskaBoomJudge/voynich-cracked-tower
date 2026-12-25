"""Read the original photographs, test ink continuity and attach the locked judgments."""
from sample import root,work,write,frame,code
import csv, json,sys
from collections import Counter,defaultdict
import numpy as np
from PIL import Image
from scipy.ndimage import label, distance_transform_edt
from scipy.stats import fisher_exact
sys.path.insert(0,str(work/'span'))
from material import indices,rawbody

def table(file):
    with file.open(encoding='utf8',newline='') as f:return list(csv.DictReader(f))

def bridge(lum,s):
    # Pixel centers are in the native 98 x 85 viewport. Allow for a few pixels of pointing error.
    d=1-lum/np.percentile(lum,80)
    def snap(x,y):
        i,j=np.ogrid[:d.shape[0],:d.shape[1]]
        return np.unravel_index(np.where((j-x)**2+(i-y)**2<=16,d,-np.inf).argmax(),d.shape)
    a,b=[snap(int(s[p+'_x']),int(s[p+'_y'])) for p in ('plume','bar')]
    # At each threshold allow paths in all eight directions, anywhere in this viewport.
    peak=min(d[a],d[b])
    assert peak>0
    def components(t):
        z,n=label(d>=t,structure=np.ones((3,3)))
        return z,z[a],z[b]
    def separation(t):
        z,i,j=components(t)
        if min(i,j)==0:return None
        if i==j:return 0.
        return round(float(distance_transform_edt(z!=i)[z==j].min()),2)
    lo,hi=0.,peak
    for _ in range(18):
        t=(lo+hi)/2
        z,i,j=components(t)
        if i==j and i:lo=t
        else:hi=t
    data=dict(px=int(a[1]),py=int(a[0]),bx=int(b[1]),by=int(b[0]),plume=round(float(d[a]),5),
              bar=round(float(d[b]),5),link=round(float(lo),5),relative=round(float(lo/peak),5))
    for t in [10,15,20]:data['d'+str(t)]=separation(t/100)
    for t in [25,40]:data['rel'+str(t)]=separation(t*peak/100)
    return data

def review():
    t=frame()
    votes=''.join((root/'ratings.txt').read_text().split())
    assert len(t)==len(votes)==300
    seeds={int(v['id']):v for v in table(root/'seeds.csv')}
    pos=table(root/'viewports.csv')
    assert all(all(str(a[k])==s for k,s in b.items()) for a,b in zip(t,pos)) and len(t)==len(pos)
    lines=[r for r in table(work/'span/lines.csv') if r['selected']=='True']
    w,idx=indices('ZL',True)
    hands={a.page:a.hand for a in w}
    pages={r['page'] for r in t}
    assert all(hands[a.page]==a.hand for a in w if a.page in pages)
    src=rawbody('ZL')
    current=None;tests=[]
    for r,v in zip(t,votes):
        p,l,j=r['page'],r['locus'],r['j']
        r.update(hand=hands[p],mark=v,opening=r['text'][:2],following='',q='',eligibility='unreadable row',pair='')
        i=idx.get((p,l,j))
        if i is not None:
            assert w[i].text==r['text']
            r.update(eligibility='no ordinary join')
            if i+1<len(w) and w[i+1].before=='plain':
                nxt=w[i+1].text
                assert (w[i+1].page,w[i+1].locus)==(p,l)
                r.update(following=nxt,q=int(nxt.startswith('q')),eligibility='ordinary')
                for line in lines:
                    if (p,l)!=(line['page'],line['locus']):continue
                    for k in ('1','2'):
                        if (r['text'],nxt)==(line['word'+k],line['next'+k]):
                            r['pair']=line['pos'+k]
        r['row']=src.get((p,l),'')
        if r['id'] in seeds:
            if current!=p:
                current=p
                with Image.open(work/'data/raw/beinecke'/f'{p}.jpg') as im:
                    rgb=np.asarray(im.convert('RGB'))
            x,y=r['x']-12,r['y']-57
            box=rgb[y:y+85,x:x+98,:].astype(float)
            assert box.shape==(85,98,3)
            info=bridge(box@np.array([.299,.587,.114]),seeds[r['id']])
            tests.append({k:r[k] for k in ('id','page','locus','j','text','mark','following','q','hand')}|info)
    assert {r['id'] for r in tests if r['mark']=='D'}=={r['id'] for r in t if r['mark']=='D'}
    return t,tests

def continuations(t):
    labels=''.join((root/'following.txt').read_text().split())
    todo=sorted([a for a in t if a['q']!='' and a['mark'] in 'CDN'],
                key=lambda a:code('rightlet'+str(a['id'])+'secondary'))
    assert len(labels)==len(todo)==206 and set(labels)==set('QOX')
    for a in t:a.update(scan='',agree='',review_order='')
    for i,(a,l) in enumerate(zip(todo,labels),1):
        a.update(scan=l,agree=int(l==('Q' if a['q'] else 'O')) if l!='X' else '',review_order=i)
    write('continuations.csv',[{k:a[k] for k in ('review_order','id','page','locus','j','text','mark','following','q','scan','agree')} for a in todo])
    print('Following-word audit',Counter(a['agree'] for a in todo))
    for h in ['all','2','3']:
        for m,op in [('D','sh'),('C','sh'),('C','all'),('N','ch')]:
            z=[a for a in todo if a['mark']==m and op in ('all',a['opening']) and h in ('all',a['hand']) and a['scan']!='X']
            print(h,m,op,sum(a['scan']=='Q' for a in z),len(z))
    z=[[sum(a['mark']==m and a['opening']=='sh' and a['scan']==k for a in todo) for k in 'QO'] for m in 'DC']
    print('Scan follow-up',z,fisher_exact(z))

def summarize(t,tests):
    print(Counter((r['opening'],r['mark']) for r in t), Counter(r['eligibility'] for r in t))
    rates=[]
    for h in ['all','2','3']:
        for op in ['sh','ch']:
            for m in ['all','C','D','U','N','X']:
                z=[r for r in t if h in ('all',str(r['hand'])) and op==r['opening'] and m in ('all',r['mark'])]
                if not z:continue
                u=[r for r in z if r['q']!='']
                rates.append(dict(hand=h,opening=op,mark=m,n=len(z),eligible=len(u),q=sum(a['q'] for a in u),
                                  pages=len({a['page'] for a in z})))
    write('rates.csv',rates)
    for a in rates:print(*a.values())
    for m in ['D','C']:
        z=[r for r in tests if r['mark']==m]
        for k in ('link','relative','d10','d15','d20','rel25','rel40'):
            a=np.array([r[k] for r in z if r[k]!=None])
            print(m,k,len(a),'median',np.median(a),'positive',sum(a>0),'at least 4',sum(a>=4))
    print('Prior comparisons',[(r['id'],r['page'],r['locus'],r['mark'],r['text'],r['following']) for r in t if r['pair']])
    rows=[]
    for m in 'DC':
        z=[r for r in t if r['mark']==m and r['opening']=='sh' and r['q']!='']
        rows.append([sum(a['q']==k for a in z) for k in (1,0)])
    print('Gap vs contact, q vs other',rows,fisher_exact(rows))

if __name__=='__main__':
    t,b=review()
    continuations(t)
    write('review.csv',t);write('continuity.csv',b)
    (root/'catalog.js').write_text('const samples='+json.dumps(t,ensure_ascii=True,separators=(',',':'))+';\nconst tests='+json.dumps(b,separators=(',',':'))+';\n',encoding='utf8')
    summarize(t,b)
