"""Summary, photograph checks and whole-sheet uncertainty. Run after paths and compare."""
from paths import *
from itertools import combinations
import math
sys.path.insert(0,str(work/'room'))
from tests import effect,difference,group,weights,bounds
def table():
    first=(base/'first.txt').read_text().split()
    z=read('windows');assert len(z)==len(first)==407
    assert [a['id'] for a in z]==(base/'cases.txt').read_text().split()
    fixes={int(a['case']):a['code'] for a in read('second')}
    scans=read('paths')
    alt={a['id']:a for a in read('transcript')}
    out=[]
    for j,(a,b,g) in enumerate(zip(z,first,scans),1):
        assert a['id']==g['id'] and int(a['case'])==j
        code=fixes.get(j,b);flag=code[0];assert flag in 'RLBUNGOD' and '?' not in code
        score=float(g['link']);u=alt[a['id']]
        assert u['ZL']==a['text']
        t=flag in 'RLB';ok=t or flag in 'NG'
        status='bridge' if t and score>=.4 else 'apart' if flag in 'NG' and score<.4 else 'unresolved' if ok else {'O':'other lower','D':'other upper','U':'unclear'}[flag]
        a.update(case=j,first=b,review=fixes.get(j,''),code=code,zone=flag,visual=int(t),classified=int(ok),status=status,
                 firm=int(status=='bridge'),weak=int(t and score>=.25),strong=int(t and score>=.55),path=score,ink=int(score>=.4),
                 crosscheck=int(g['edge']),agree=int(u['agree']=='1' and u['upper_agree']=='1'),lower_agree=int(u['agree']),
                 upper_agree=int(u['upper_agree']),IT=u['IT'],RF=u['RF'],side='left' if float(a['dx'])<0 else 'right',
                 q=int(a['kind']=='q'),k=int(a['letter']=='k'),h2=int(a['hand']=='2'),short=int(float(a['pitch'])<32),
                 pitch4=int(float(a['pitch'])//4),center=int(a['blocked']),right=int(flag=='R'),lateral=int(flag in 'LR'))
        out.append(a)
    return out
def counts(v):
    out=[]
    for keys in ['','hand','letter','kind','hand kind','kind letter','short','short kind','center','center kind','agree','hand short','hand letter','pitch4','zone','other','hand center','hand short kind']:
        for cat,items in group(v,keys).items():
            n=len(items);c=Counter(a['status'] for a in items);z=Counter(a['zone'] for a in items if a['firm'])
            d=dict(group=keys or 'all',value=' '.join(map(str,cat)),n=n,faces=len(set(a['page'] for a in items)),sheets=len(set(a['sheet'] for a in items)))
            for k in ['visual','ink','weak','firm','strong','classified','agree']:d[k]=sum(a[k] for a in items)
            for k in ['apart','unresolved','other upper','other lower','unclear']:d[k]=c[k]
            assert d['firm']+sum(d[k] for k in ['apart','unresolved','other upper','other lower','unclear'])==n
            d.update(left=z['L'],right=z['R'],bar=z['B'],firm_pct=round(100*d['firm']/n,2))
            out.append(d)
    save('counts',out)
def compare(v):
    out=[]
    for sample,z in [('all',v),('agree',[a for a in v if a['agree']]),('single',[a for a in v if a['other']=='0']),
                     ('clear',[a for a in v if a['status'] in ('bridge','apart')]),('2',[a for a in v if a['hand']=='2']),('3',[a for a in v if a['hand']=='3'])]:
        for x,keys in [('q','page letter'),('q','page letter short'),('k','page kind'),('short','page kind letter'),
                       ('short','page kind letter pre'),('short','page text kind'),('center','page kind letter'),
                       ('center','page kind letter short'),('side','page kind letter')]:
            u=[dict(a,side=int(a['side']=='left')) for a in z]
            for y in ['firm','visual','strong','weak','ink','right']:
                r=[a for a in u if a['firm'] and a['lateral']] if y=='right' else u
                t,b=effect(r,x,keys,y)
                out.append(dict(sample=sample,x=x,match=keys,y=y,**t))
    save('contrasts',out)
    # Standardize Hands 2 and 3 to their shared cells, with physical sheets bootstrapped within hand.
    estimates=[]
    for keys in ['kind letter','kind letter short','kind letter pitch4','kind letter pitch4 center','kind letter short pre']:
        for y in ['firm','visual','ink','strong']:
            for sample,t in [('all',v),('agree',[a for a in v if a['agree']])]:
                h=[a for a in t if a['hand'] in ('2','3')]
                groups=[g for g in group(h,keys).values() if len({a['hand'] for a in g})==2]
                if not groups:continue
                ws=[];ss=[]
                for hand in ['2','3']:
                    keys2=sorted(set(a['sheet'] for g in groups for a in g if a['hand']==hand))
                    A=np.zeros((len(keys2),len(groups),2))
                    for i,g in enumerate(groups):
                        for a in g:
                            if a['hand']==hand:A[keys2.index(a['sheet']),i,:]+=[1,a[y]]
                    n=len(keys2)
                    Z=np.random.default_rng(471+int(hand)).multinomial(n,[1/n]*n,size=6000)
                    ws.append((np.vstack((np.ones(n),Z))@A.reshape(n,-1)).reshape(-1,len(groups),2));ss.append(n)
                def delta(A,B):
                    a=A[:,:,0];b=B[:,:,0];w=1/np.maximum(1,a+b)
                    return (100*((A[:,:,1]*b-B[:,:,1]*a)*w).sum(1)/np.maximum(1.e-9,(a*b*w).sum(1)))
                vals=delta(*ws);lo,hi=bounds(vals[1:])
                estimates.append(dict(sample=sample,match=keys,outcome=y,groups=len(groups),n=sum(map(len,groups)),sheets2=ss[0],sheets3=ss[1],
                                     difference=round(float(vals[0]),3),lo=lo,hi=hi))
    save('hands',estimates)
def ruler(v):
    pics=pixels();data=[]
    for j,r in enumerate(read('ruler')):
        a=v[int(r['case'])-1];z=tone(pics[a['case']-1]);pts=[int(r[k]) for k in ['ux','uy','lx','ly']]
        t=score(z,pts,True);s=float(a['scale'])
        data.append(dict(**r,**{k:a[k] for k in ['id','text','page','sheet','kind','hand','letter','agree','status','path','code','pitch','firm']},
                         span=round((int(r['ly'])-int(r['cap']))/s,3),sample='matched' if j<46 else 'example',**t))
    save('measured',data)
    pairs=[];eff=[]
    for keys in ['sheet hand text kind','page text kind']:
        samples=[a for a in v if a['status'] in ('bridge','apart')]
        wanted={a['case'] for g in group(samples,keys).values() if len({r['firm'] for r in g})==2 for a in g}
        assert wanted.issubset({int(a['case']) for a in data if a['sample']=='matched'})
        for label in ['all','agree','link','both','close_pitch','k']:
            blocks=defaultdict(list)
            for cat,g in group([a for a in data if a['sample']=='matched'],keys).items():
                if label in ['agree','both']:g=[a for a in g if a['agree']]
                if label in ['link','both']:g=[a for a in g if (a['link']>=.4)==bool(a['firm'])]
                if label=='k':g=[a for a in g if a['letter']=='k']
                if len({a['firm'] for a in g})<2:continue
                yes,no=[[r for r in g if r['firm']==q] for q in [1,0]]
                if label=='close_pitch' and np.ptp([float(a['pitch']) for a in g])>5:continue
                hi,lo=[np.mean([a['span'] for a in p]) for p in [yes,no]]
                d=hi-lo
                blocks[g[0]['sheet']].append(d)
                pairs.append(dict(match=keys,sample=label,group=' '.join(cat),contact=' '.join(a['case'] for a in yes),
                                  apart=' '.join(a['case'] for a in no),tall=round(hi,3),clear=round(lo,3),change=round(d,3)))
            if blocks:
                u=np.array([[sum(x),len(x)] for x in blocks.values()]);s,n=u.sum(0)
                boot=weights(len(u))@u;L,H=bounds(boot[:,0]/boot[:,1])
                eff.append(dict(match=keys,sample=label,sheets=len(u),groups=int(n),higher=sum(d>0 for x in blocks.values() for d in x),
                                delta=round(s/n,3),lo=L,hi=H))
    save('pairs',pairs);save('height',eff)
def check_prior(v):
    refs={a['id']:a for a in read('transcript')};site={a['id']:a for a in read('../room/sites') if a['main']=='1'}
    out=[]
    for name,x,keys in [('kt_side','tail12','page pre rest'),('kt_blocked','blocked','page pre rest'),('l_hit','hit','page pre rest')]:
        u=[]
        for a in read('../room/side_sites'):
            r=site[a['id']];f=refs[a['id']]
            if name.startswith('kt') and r['letter']=='l':continue
            if name=='kt_blocked' and r['hit']!='1':continue
            if x=='tail12' and a[x]=='':continue
            u.append(dict(r,pred=int(a[x] if x=='tail12' else r[x]),response=int(r['letter']==name[0]),agree=int(f['agree']),ua=int(f['upper_agree'])))
        for sample in ['all','lower','both']:
            if sample=='both' and name=='l_hit':continue
            w=[a for a in u if sample=='all' or a['agree'] and (sample=='lower' or a['ua'])]
            t,_=effect(w,'pred',keys,'response')
            out.append(dict(test=name,sample=sample,**t))
    save('prior',out)
if __name__=='__main__':
    v=table();save('readings',v);counts(v);compare(v);ruler(v);check_prior(v)
    print(len(v),Counter(a['status'] for a in v))
