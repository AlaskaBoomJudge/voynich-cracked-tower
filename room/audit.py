"""Recheck the matched associations, preserve the source of each review image."""
from position import *
import json
def stats(rows,x,k):
    g=group(rows,k)
    pos=neg=tie=ns=0;sh=set()
    for v in g.values():
        n=len(v);h=sum(a[x] for a in v);y=sum(a['y'] for a in v)
        if h in [0,n] or y in [0,n]:continue
        z=n*sum(a[x]*a['y'] for a in v)-h*y
        pos+=int(z>0);neg+=int(z<0);tie+=int(z==0);ns+=n;sh.add(v[0]['sheet'])
    obj,b=effect(rows,x,k)
    assert pos+neg+tie==obj['vary'] and ns==obj['informative']
    nonzero=[v[0] for v in b.values() if abs(v[0])>1.e-7]
    # Exact random sign reversal of each sheet's covariance, when feasible.
    p=''
    if len(nonzero) and len(nonzero)<20:
        z=sum(nonzero);u=np.array([0.])
        for a in nonzero:u=np.r_[u+a,u-a]
        p=tidy(np.mean(np.abs(u)>=abs(z)-1.e-7))
    return dict(**obj,positive=pos,negative=neg,tied=tie,informative_sheets=len(sh),signflip=p)
def run():
    rows=testsites();a_by={a['id']:a for a in rows};assert len(rows)==4489==len(a_by)
    assert not set(a_by)&{a['id'] for a in read('new_sites')}
    ph={a['id']:a for a in read('pitch')}
    sides={a['id']:a for a in read('side_sites')};geo={a['id']:a for a in read('geometry')}
    assert set(a_by)==set(sides)==set(geo)
    rr={a['id']:a for a in read('reading')};assert len(rr)==81
    assert set(rr)=={a['id'] for a in read('left_loop')}
    results=[];parts=[];manual=[]
    for a in rows:
        u=a['id'];a['side']=sides[u]['category']
        a['tail']=int(a['side']=='left')
        assert a['blocked']<=a['hit']
        assert int(geo[u]['hit'])==a['hit']
        if u in rr:
            r=rr[u];t=int(r['pixels']);s=float(ph[u]['s']);q=r['sign']
            good=a['page']!='f115v' and q in ['q','y']
            a['visual']=int(t<0)
            a['judge']=int(good and abs(t)>2)
            a['window']=int(a['judge'] and abs(t)<=.24*s)
            manual.append(dict(id=u,read_sign=q,read_pixels=t,projected=a['side'],upper=a['kind'],accept=a['judge'],window=a['window'],
                               same=int(a['visual']==a['tail']) if a['judge'] else ''))
    save('reread',manual)
    spans=[];mods=[]
    v=[dict(a,full8=int(float(geo[a['id']]['coverage'])>=.999999)) for a in rows if a['hit']]
    for h in ['all','1','2','3','5']:
        z=[a for a in v if h in ('all',a['hand'])]
        for k in ['page pre role','page pre rest','sheet hand pre rest']:
            vec=[]
            for f in ['all',1,0]:
                w=[a for a in z if f=='all' or a['tight']==f]
                obj,b=effect(w,'full8',k)
                spans.append(dict(hand=h,match=k,tight=f,**obj))
                if f!='all':vec.append(b)
            mods.append(dict(hand=h,match=k,**difference(*vec)))
    save('continuous',spans);save('continuous_difference',mods)
    for lab in ['l','k']:
        v=[dict(a,y=int(a['letter']==lab)) for a in rows if lab=='l' or not a['y']]
        for x in ['hit','blocked','tail','judge','window']:
            if lab=='l' and x in ('judge','window'):continue
            r=[a for a in v if x=='hit' or x=='blocked' and a['hit'] or x=='tail' and a['side'] in ('left','right') or x in ('judge','window') and a.get(x)]
            col='visual' if x in ('judge','window') else x
            for h in ['all','2','3']:
                z=[a for a in r if h in ('all',a['hand'])]
                results.append(dict(letter=lab,x=x,hand=h,**stats(z,col,'page pre rest')))
            if (lab,x) not in [('l','hit'),('l','blocked'),('k','tail'),('k','blocked')]:continue
            for (page,pre,rest),g in group(varying(r,'page pre rest',col),'page pre rest').items():
                items=[]
                for a in g:
                    u=a['id'];f=ph[u];m=geo[u];assert f['above_row']!=''
                    l=dict(id=u,word=a['text'],target=round(float(f['target']),2),row=round(float(f['above_row']),2),
                           s=round(float(f['s']),2),dx=a['dx'],kind=a['kind'],side=a['side'],state=a['state'],tight=a['tight'],
                           upper=a['upper'],pitch=f['above'],paired=int(m['bracket']),t=[])
                    if l['paired']:l['t']=[float(b) for b in m['nearby2'].split()[2::3]]
                    items.append(l)
                parts.append(dict(key=lab+x+'-'+page+'-'+pre+'_'+rest,page=page,hand=g[0]['hand'],word=pre+'_'+rest,task=lab+x,sites=items))
    save('checks',results)
    assert Counter(a['task'] for a in parts)=={'lblocked':2,'lhit':25,'ktail':24,'kblocked':10}
    (root/'evidence.js').write_text('const evidence = '+json.dumps(parts,ensure_ascii=False,indent=1)+';\n',encoding='utf8')
    print('Verified',len(rows),'sites and',len(parts),'sets.',sum(a['accept'] for a in manual),'judged,',sum(a['same']==1 for a in manual),'same side.')
    for a in results:
        if a['hand']=='all':
            print(*[a[k] for k in 'letter x positive negative informative_sheets signflip or_mh points lo hi'.split()])
if __name__=='__main__':run()
