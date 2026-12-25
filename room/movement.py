"""Check how the room measures behave for the remaining k and t words."""
from position import *
def estimate(z,keys,metric):
    blocks=defaultdict(lambda:np.zeros(6));ng=n=n0=n1=0
    for g in group(z,keys).values():
        v=np.array([[a['leftward_tail'],a['rightward_tail'],a[metric]] for a in g])
        if len(g)<2 or len(np.unique(v[:,0]-v[:,1]))==1:continue
        n0+=sum(v[:,0]);n1+=sum(v[:,1]);n+=len(g);ng+=1
        v-=v.mean(0);blocks[g[0]['sheet']]+=(v[:,:2].T@v).ravel()
    # The two coefficients are in scan pixels.
    a=sum(blocks.values()) if blocks else np.zeros(6)
    def calc(v):
        a,b,y,c,d,w=np.moveaxis(v,-1,0);den=a*d-b*c
        return ratio((d+c)*y-(b+a)*w,den)
    t=dict(groups=ng,n=n,seen_left=int(n0),seen_right=int(n1),sheets=len(blocks),pixels=digit(calc(a)),lo='',hi='')
    if len(blocks)>2:
        draws=calc(weights(len(blocks))@np.array(list(blocks.values())))
        if np.mean(np.isfinite(draws))>.95:t['lo'],t['hi']=bounds(draws)
    return t,blocks,calc
def comparison(u,v,calc):
    p=sorted(set(u)|set(v));zero=np.zeros(6)
    arr=np.array([np.r_[u.get(k,zero),v.get(k,zero)] for k in p])
    def delta(a):return calc(a[...,:6])-calc(a[...,6:])
    d=dict(sheets=len(p),added='',lo='',hi='')
    if not u or not v:return d
    d['added']=digit(delta(arr.sum(0)))
    if len(p)>=3:
        a=delta(weights(len(p))@arr)
        if np.mean(np.isfinite(a))>=.95:d['lo'],d['hi']=bounds(a)
    return d
def run():
    r=testsites();pool={a['id']:a for a in r};w=[];out=[];diff=[];info=[]
    for a in read('aligned_sites',work/'fit'):
        if a['page']=='f115v':continue
        if a['id'] not in pool or int(a['a_n'])>1 or a['a_dx']!='' and float(a['a_dx'])==0:continue
        b=pool[a['id']];assert a['text']==b['text']
        if float(a['quality'])<.65:continue
        s=float(a['s'])
        w.append(dict(b,location=float(a['location'])*s/100,span=float(a['span'])*s/100,gap=float(a['gap'])*s/100,
                       offset=(float(a['location'])-(48 if b['pre']=='o' else 68))*s/100,
                       leftward_tail=float(bool(a['a_n']=='1' and float(a['a_dx'])<0)),
                       rightward_tail=float(bool(a['a_n']=='1' and float(a['a_dx'])>0))))
    for h in ['all','2','3']:
        for field in ['tight','packed','short_above','h10','h15','h25','h30']:
            for keys in ['page text','page pre letter role']:
                for m in ['location','gap','span']:
                    tags=dict(hand=h,match=keys,condition=field,metric=m)
                    vec=[]
                    for level in (1,0):
                        z=[a for a in w if a[field]==level and h in ('all',a['hand'])]
                        res,b,calc=estimate(z,keys,m);vec.append(b)
                        out.append(dict(**tags,level=level,**res))
                    diff.append(dict(**tags,**comparison(*vec,calc)))
            for level in [1,0]:
                v=[a for a in w if a[field]==level and h in ('all',a['hand']) and not a['leftward_tail']+a['rightward_tail']]
                g=np.array([a['gap'] for a in v]);x=np.array([a['offset'] for a in v])
                info.append(dict(hand=h,condition=field,level=level,n=len(g),gap=tidy(np.median(g)),gap_iqr=tidy(np.subtract(*np.quantile(g,[.75,.25]))),
                                  offset=tidy(np.median(x)),offset_iqr=tidy(np.subtract(*np.quantile(x,[.75,.25])))))
    save('movement',out);save('movement_difference',diff);save('calibration',info)
    val=[]
    for h in ('all','1','2','3','5'):
        for l in ['l','k','t']:
            z=[a for a in r if h in ('all',a['hand']) and a['letter']==l and a['width']!='' and a['slot']!='']
            errors=np.array([float(a['width'])-float(a['expected']) for a in z])
            if len(errors):val.append(dict(hand=h,letter=l,n=len(z),median=tidy(np.median(errors)),mae=tidy(np.mean(abs(errors))),medae=tidy(np.median(abs(errors)))))
    save('width_error',val)
if __name__=='__main__':run()
