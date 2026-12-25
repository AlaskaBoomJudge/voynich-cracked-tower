"""Follow-ups to the placement tests. New contrasts in this file are exploratory."""
from tests import *
from itertools import product
def geometry(rows,code='ZL',join=False):
    db=matches(code,join)
    for a in rows:
        p=a['page'];l=int(a['line'])-1;s=sc[p];x=float(a['x'])
        e=obstacles(p,l,db[p,l],s,x)
        assert flags(e)==(a['hit'],a['blocked'],a['right'],a['left'])
        def inside(x0):return any(abs(t-x0)<=.12+1e-7 for t,_,_ in e)
        a['slots']=''.join(str(int(inside(offset))) for offset in [0,.20])
        a['nextslot']=int(inside(.20))
        a['previousslot']=int(inside(-.20))
        a['bracket']=int(any(-.200001<=t<0 for t,_,_ in e) and any(.200001>=t>0 for t,_,_ in e))
        a['nearby2']=' '.join('%s %s %+.3f'%(u,k,t) for t,k,u in e if abs(t)<.200001)
        a['closer']=int(a['loss']>=.70)
        a['wide']=int(a['loss']>=.8)
        a['band']=int((abs(float(a['dx']))+1e-7)*25) if a['dx']!='' else ''
        if a['band']==3 and a['hit']:a['band']=2
        a['mode']='tall' if not a['y'] else ('end' if not a['rest'] else 'before' if a['rest'][0] in 'kt' else 'later' if re.search('[kptf]',a['rest']) else 'other')
        a['base']=a['pre']+(a['rest'] if a['y'] else a['letter']+a['rest'])
        a['plain']=int(not re.search('[kptf]',a['rest']) and a['rest']!='')
        # Continuous length of offsets still covered; allow shifts up to .08 either way.
        def coverage(d):
            intervals=sorted((max(-d,t-.12),min(d,t+.12)) for t,k,u in e if abs(t)<d+.12)
            end=-d;loss=0.
            for lo,hi in intervals:
                loss+=max(0,hi-max(end,lo));end=max(end,hi)
            return loss/(2*d)
        a['coverage']=tidy(coverage(.08));a['coverage12']=tidy(coverage(.12))
    return rows
def varying(rows,keys,x='hit'):
    return [a for g in group(rows,keys).values() if len({a[x] for a in g})==2 and len({a['y'] for a in g})==2 for a in g]
def contrast(rows,x,keys,value='y'):
    blocks=defaultdict(lambda:np.zeros(4))
    n=ng=0
    for g in group(rows,keys).values():
        u=np.array([a[x] for a in g]);u=u-u.mean()
        if u@u<1e-10:continue
        v=np.array([a[value] for a in g])
        blocks[g[0]['sheet']][:2]+=[u@v,u@u];ng+=1;n+=len(g)
    u=np.array(list(blocks.values()));lo=hi=d=''
    if len(u):
        d=digit(score(u.sum(0))[0])
        if len(u)>2:lo,hi=bounds(score(weights(len(u))@u)[0])
    return dict(groups=ng,n=n,sheets=len(u),change=d,lo=lo,hi=hi),blocks
def test():
    broad='page pre role';exact='page pre rest'
    details=[];byorb=[];slopes=[];counts=[];share=[];examples=[]
    for sample,code,join in [('main','ZL',False),('expanded','ZL',False),('IT','IT',False),('RF','RF',False)]:
        rows=geometry(testsites('sites' if code=='ZL' else code,sample),code,join)
        if sample=='main':
            save('geometry',[{k:a[k] for k in ('id','hand','text','mode','base','hit','blocked','slots','loss','coverage','coverage12','bracket','nearby2','above','below','tight','expected','room')} for a in rows])
            for (h,m,hit,b),g in group(rows,'hand mode hit blocked').items():counts.append(dict(hand=h,mode=m,hit=hit,blocked=b,n=len(g)))
            for x,y in [('hit','l'),('blocked','l'),('hit','k'),('blocked','k'),('hit','before')]:
                z=[dict(a,y=int(a['letter']==y)) for a in rows if (y!='k' or not a['y']) and (x=='hit' or a['hit'])]
                if y=='before':
                    z=[a for a in rows if a['mode'] in ('tall','before')]
                for a in varying(z,'page base' if y=='before' else exact,x):
                    examples.append(dict(comparison=y,exposure=x,**{k:a[k] for k in ('page','line','id','hand','text','pre','rest','base','hit','slots','state','nearby2','tight','room','above')}))
        for hand in ['all','2','3']:
            r=[a for a in rows if hand in ('all',a['hand'])]
            al=[a for a in r if a['hit']]
            def rec(lab,q,x,keys):
                t,b=effect(q,x,keys)
                details.append(dict(sample=sample,hand=hand,task=lab,x=x,match=keys,**t))
            for lab,q in [('l',r),('k',[dict(a,y=int(a['letter']=='k')) for a in r if not a['y']]),
                          ('no_other_tall',[a for a in r if a['plain']]),('before',[a for a in r if a['mode'] in ('tall','before')]),
                          ('ends',[a for a in r if a['mode'] in ('tall','end')])]:
                z=[a for a in q if a['hit']]
                for keys in [broad,'page base' if lab=='before' else exact]:
                    if lab=='ends' and keys==exact:continue
                    for x,v in [('hit',q),('blocked',z),('bracket',z),('closer',z),('wide',z)]:rec(lab,v,x,keys)
                    if lab=='before':
                        for x,v in [('nextslot',q),('hit',[a for a in q if not a['nextslot']]),('hit',[a for a in q if a['slots'] in ['10','01']])]:
                            tag='shifted' if x=='nextslot' else ('first_only_vs_none' if all(not a['nextslot'] for a in v) else 'first_vs_second')
                            rec(tag,v,x,keys)
                        for offset in range(-5,6):
                            if sample!='main':break
                            for a in q:a['check']=int(flags(obstacles(a['page'],0,cache[a['page'],int(a['line'])-1],sc[a['page']],float(a['x'])),offset/10)[0])
                            rec('profile'+str(offset),q,'check',keys)
                    if sample=='main':
                        for x in ['loss','coverage','coverage12']:
                            for tag,v in [('all',q),('hit',z)]:
                                out,_=contrast(v,x,keys)
                                slopes.append(dict(hand=hand,task=lab,sample=tag,match=keys,x=x,**out))
            for keys in ['page pre','page pre role','page pre role band','page pre role kind','page pre role short_above']:
                if code!='ZL' and 'short_above' in keys:continue
                rec('brackets',al,'bracket',keys)
            for a in r:a['dist']=('paired' if a['bracket'] else 'single' if a['blocked'] else 'one') if a['hit'] else 'away'
            for field in ['dist','slots','tight','short_above']:
                for (level,),g in group(r,field).items():
                    c=Counter(a['letter'] for a in g);m=Counter(a['mode'] for a in g)
                    share.append(dict(sample=sample,hand=hand,field=field,level=level,n=len(g),k=c['k'],t=c['t'],l=c['l'],before=m['before'],end=m['end'],other=m['other'],later=m['later']))
            if sample!='main':continue
            for keys in [broad,'page pre',exact]:
                for x in ['tight','packed','short_above','short_below','short_above_model']:
                    for y in ['hit','blocked']:
                        v=[a for a in (r if y=='hit' else al) if a[x]!='']
                        vv=[a for g in group(v,keys).values() if len({(a[x],a[y]) for a in g})==4 for a in g]
                        parts=[effect([a for a in vv if a[x]==j],y,keys) for j in [1,0]]
                        u,w=parts;d=difference(u[1],w[1])
                        byorb.append(dict(hand=hand,match=keys,x=y,condition=x,groups=u[0]['groups'],n=len(vv),tight=u[0]['points'],open=w[0]['points'],**d))
    save('followup',details);save('overlap',byorb);save('slopes',slopes);save('modes',counts);save('shares',share);save('examples',examples)
if __name__=='__main__':
    cache=matches()
    test()
