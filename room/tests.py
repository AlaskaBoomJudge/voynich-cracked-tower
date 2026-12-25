"""Binary contrasts with physical-sheet uncertainty, risk differences and matched odds."""
from assemble import *
import functools
from scipy.stats import hypergeom
def testsites(name='sites',sample='main'):
    z=read(name)
    ph={a['id']:a for a in read('pitch')} if name=='sites' else {}
    rows=[]
    for a in z:
        if sample=='main' and a['main']!='1' or sample=='full' and a['full']!='1' or sample=='added' and a['main']=='1':continue
        for k in ['hit','blocked','y','right','left','free','other','center','b4','b6','b10','plus','minus','control','controlblock','plusblock','minusblock','close','tightbelow','packed','tight']:
            if a[k]!='':a[k]=int(a[k])
        a['loss']=float(a['loss']);a['restyes']=int(a['rest']!='')
        q=ph.get(a['id'],{})
        for k in ['above','below','above_left','above_right','above_model']:
            v=q.get(k,'');a[k]=float(v) if v!='' else ''
            a['short_'+k]=int(float(v)<32) if v!='' else ''
        for cut in [28,30,34,36]:
            a['v'+str(cut)]=int(a['above']<cut) if a['above']!='' else ''
        for cut in [10,15,25,30]:
            a['h'+str(cut)]=int(float(a['room'])<cut/100) if a['room']!='' else ''
        a['dxband']=int(abs(float(a['dx']))//.04) if a['dx']!='' else ''
        a['slotband']=int(float(a['slot'])/.20) if a['slot']!='' else ''
        a['paper']=a['page']
        rows.append(a)
    return rows
def ratio(t,b):
    return np.divide(t,b,out=np.full_like(t,np.nan,dtype=float),where=b>1.e-10)
def score(c):
    return 100*ratio(c[...,0],c[...,1]),ratio(c[...,2],c[...,3])
def bounds(v):
    v=v[np.isfinite(v)]
    return [tidy(t) for t in np.quantile(v,[.025,.975])] if len(v)>0 else ['','']
def digit(v):return tidy(v) if np.isfinite(v) else ''
@functools.lru_cache(None)
def weights(n):
    return np.random.default_rng(225).multinomial(n,[1/n]*n,size=6000)
def effect(g,x='hit',keys='page pre role',y='y'):
    blocks=defaultdict(lambda:np.zeros(4));ng=n=varied=used=total=0
    for a in group(g,keys).values():
        m=len(a)
        if m<2:continue
        b=sum(r[x] for r in a)
        if not b or b==m:continue
        k=sum(r[y] for r in a);d=sum(r[x]*r[y] for r in a)
        assert len({r['sheet'] for r in a})==1
        sh=a[0]['sheet'];ng+=1;n+=m
        blocks[sh]+=[d-b*k/m,b*(m-b)/m,d*(m-k-b+d)/m,(k-d)*(b-d)/m]
        if k and k<m:varied+=1;used+=m;total+=d
    counts=[sum(r[x]==q and r[y] for r in g) for q in [1,0]]
    hit=sum(a[x] for a in g)
    out=dict(yes1=counts[0],n1=hit,yes0=counts[1],n0=len(g)-hit,groups=ng,n=n,sheets=len(blocks),vary=varied,informative=used,
             points='',lo='',hi='',or_mh='',orlo='',orhi='',positive_sheets='',negative_sheets='',or_valid='')
    if len(blocks):
        u=np.array(list(blocks.values()))
        d,o=score(u.sum(0))
        out.update(points=digit(d),or_mh=digit(o),positive_sheets=int(sum(u[:,0]>1e-7)),negative_sheets=int(sum(u[:,0]<-1.e-7)))
        if len(u)>=3:
            q,w=score(weights(len(u))@u)
            out['lo'],out['hi']=bounds(q);out['or_valid']=tidy(np.mean(np.isfinite(w)))
            if out['or_valid']>=.95:out['orlo'],out['orhi']=bounds(w)
    return out,blocks
def difference(t,r):
    out=dict(added='',lo='',hi='',odds_ratio='',orlo='',orhi='',sheets=len(set(t)|set(r)))
    if not t or not r:return out
    combined=np.stack([np.r_[t.get(k,np.zeros(4)),r.get(k,np.zeros(4))] for k in sorted(set(t)|set(r))])
    def calc(c):
        a,b=score(c[...,:4]);x,y=score(c[...,4:]);return a-x,ratio(b,y)
    d,o=calc(combined.sum(0));out['added']=digit(d);out['odds_ratio']=digit(o)
    if len(combined)>=3:
        v,w=calc(weights(len(combined))@combined)
        if np.mean(np.isfinite(v))>=.95:out['lo'],out['hi']=bounds(v)
        if np.mean(np.isfinite(w))>=.95:out['orlo'],out['orhi']=bounds(w)
    return out
def raw_data(rows):
    table=[]
    for field in ['state','blocked','tight','packed','short_above','close','short_below']:
        for h in ['all','1','2','3','4','5']:
            for prefix in ['all','o','qo']:
                v=[r for r in rows if h in ('all',r['hand']) and prefix in ('all',r['pre']) and r[field]!='']
                for (level,hit),rs in group(v,field+' hit').items():
                    c=Counter(a['letter'] for a in rs)
                    table.append(dict(field=field,level=level,hit=hit,hand=h,prefix=prefix,n=len(rs),l=c['l'],k=c['k'],t=c['t'],l_rate=tidy(c['l']/len(rs))))
    save('counts',table)
def run():
    main=testsites();raw_data(main);est=[];cross=[];hands=[]
    broad='page pre role';exact='page pre rest';tight='page pre rest role'
    def record(v,sample,h,letters,task,x,keys,field='',level=''):
        result,b=effect(v,x,keys)
        tags=dict(sample=sample,hand=h,letters=letters,question=task,x=x,match=keys,condition=field,value=level)
        est.append(dict(**tags,**result));return b
    def split_test(v,sample,h,letters,task,x,keys,field):
        t,r=[record([a for a in v if a[field]==level],sample,h,letters,task,x,keys,field,level) for level in (1,0)]
        cross.append(dict(sample=sample,hand=h,letters=letters,question=task,x=x,match=keys,condition=field,**difference(t,r)))
        return t,r
    for sample,rows in [('main',main),('full',testsites(sample='full')),('expanded',testsites(sample='expanded')),
                        ('added',testsites(sample='added')),('join',testsites('ZL_join','full')),('IT',testsites('IT','full')),('RF',testsites('RF','full'))]:
        for letters in (['lkt','lk','lt','kt'] if sample=='main' else ['lkt']):
            base=[dict(r,y=int(r['letter']==letters[0])) for r in rows if r['letter'] in letters]
            for keys in ([broad,exact,tight,'page pre','page pre role prior','page pre role rowtype','page line pre'] if sample=='main' and letters=='lkt' else [broad,exact]):
                result={}
                for h in (['all','1','2','3','4','5'] if keys in [broad,exact] and (letters=='lkt' and sample in ['main','expanded','IT'] or sample=='main') else ['all']):
                    v=[a for a in base if h in ('all',a['hand'])]
                    if not v:continue
                    near=[a for a in v if a['hit']]
                    f={}
                    f['aligned']=record(v,sample,h,letters,'aligned','hit',keys)
                    f['blocked']=record(near,sample,h,letters,'blocked','blocked',keys)
                    tests=['tight']
                    if sample=='main':tests+=['packed','close','short_above']
                    if sample=='main' and letters=='lkt':
                        tests+=['short_below','short_above_left','short_above_right','short_above_model']
                        if h=='all' and keys in [broad,exact]:tests+=['h10','h15','h25','h30','v28','v30','v34','v36']
                    for q in tests:
                        v1=[a for a in v if a[q]!='']
                        if not v1:continue
                        f['int_'+q]=split_test(v1,sample,h,letters,'aligned','hit',keys,q)
                        if sample=='main' and letters=='lkt' and keys in [broad,exact] and q in ['tight','short_above','packed']:
                            split_test([a for a in v1 if a['hit']],sample,h,letters,'blocked','blocked',keys,q)
                            if q=='tight':
                                for side in ['right','left']:
                                    split_test([a for a in v1 if not a['hit'] or a[side]],sample,h,letters,'open_'+side,'hit',keys,q)
                    if sample=='main' and letters=='lkt' and keys in [broad,exact,tight] and h in ['all','2','3']:
                        for col in ['b4','b6','b10','center','other','right','left']:
                            record(near,sample,h,letters,'trial',col,keys)
                        for col in ['plus','minus','control']:
                            relevant=[a for a in v if col!='control' or not a['hit']]
                            record(relevant,sample,h,letters,'control',col,keys)
                            for q in ['tight','short_above']:
                                split_test([a for a in relevant if a[q]!=''],sample,h,letters,'control',col,keys,q)
                        for fld in ['pre','restyes','kind']:
                            for (value,),z in group(v if fld!='kind' else near,fld).items():
                                if fld!='kind':record(z,sample,h,letters,'subgroup','hit',keys,fld,value)
                                record([a for a in z if a['hit']],sample,h,letters,'subgroup','blocked',keys,fld,value)
                    result[h]=f
                if '2' in result and '3' in result:
                    for k in ['aligned','blocked']:
                        hands.append(dict(sample=sample,letters=letters,match=keys,contrast=k,**difference(result['2'][k],result['3'][k])))
    save('effects',est);save('interactions',cross);save('byhand',hands)
    for a in est:
        if a['sample']=='main' and a['hand']=='all' and a['letters']=='lkt' and a['match'] in (broad,exact,tight) and a['question'] in ['aligned','blocked'] and not a['condition']:
            print(*a.values())
    for a in cross:
        if a['sample']=='main' and a['hand']=='all' and a['letters']=='lkt' and a['match'] in (broad,exact) and a['question']=='aligned' and a['condition'] in ('tight','close','packed','short_above','short_below'):
            print(*a.values())
if __name__=='__main__':run()
