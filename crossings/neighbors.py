"""All next words. Contrast a q/y projection with other projected sites and with row offsets."""
from prior import generate, precision
from overhead import *
def band(above,x,s):
    return any((a['text'].startswith('q') and abs((a['x']-x)/s+.10)<=.12000001) or
               (a['text'].endswith('y') and abs((a['x']+a['w']-x)/s-.12)<=.12000001) for a in above)
def extend(rows,data):
    scales={p:float(np.median([b[3] for b in v])) for p,v in coords.items()}
    for a in rows:
        p=a['page'];l=a['line'];s=scales[p];x=a['right']+.28*s
        for k,offset in [('above',-1),('below',1),('two',-2),('left',-1),('rightward',-1)]:
            pos=x+{'left':-.5,'rightward':.5}.get(k,0)*s
            above=[u for u in data.get((p,l+offset),{}).values() if u['x']-.1*s-1e-8<=pos<=u['x']+u['w']+.1*s+1e-8]
            a[k]=int(band(above,pos,s)) if above else -1
        assert a['above']==a['hit'],a
        a['initial']=a['typ'] if a['typ']!='other' else a['text'][0]
def subset(rows,target):
    for r in rows:
        if target=='contrast' and r['typ'] not in ('ch','sh'):continue
        if target=='bench':result=r['typ'] in ('ch','sh')
        elif target=='contrast':result=r['typ']=='sh'
        else:result=r['initial']==target
        yield dict(r,sh=int(result))
def run():
    results=[];checks=[]
    for code,join in [('ZL',False),('ZL',True),('IT',False),('RF',False)]:
        name=code+('_join' if join else '')
        data=matches(code,join);rows=list(generate(code,join))
        extend(rows,data)
        if name=='ZL':writecsv('contexts.csv',rows)
        for z in rows:z['tail']=z['prev'] # compare() matches page, position and this key
        for target in ('ch','sh','contrast','bench','tall','q','o','d','l','s','y'):
            v=list(subset(rows,target))
            for label,key in [('page','page'),('same_prev','word'),('same_row','row'),('prev_and_next_q','q')]:
                if target not in ('ch','contrast','sh','bench') and label not in ('page','same_prev'):continue
                if label=='prev_and_next_q':v=[r for r in v if r['q']>=0]
                info=dict(reading=name,target=target,match=label)
                r=compare(v,key)
                result=dict(**info,n=len(v),**r)
                if target in ('ch','contrast') and label=='same_prev':
                    extra=precision(v,key);print(name,target,r['groups'],r['obs'],r['expected'],r['mh'],extra)
                else:extra={}
                results.append(dict(**result,**{k:extra.get(k,'') for k in ('lo','hi','drop_max','tail_p')}))
        if name!='ZL':continue
        for target in ['ch','contrast','sh']:
            v=list(subset(rows,target))
            for k in ('above','below','two','left','rightward'):
                sub=[a for a in v if a[k]!=-1]
                for cond in set([k,'above']):
                    for label,key in [('page','page'),('same_prev','word')]:
                        info=dict(target=target,sample=k,cue=cond,match=label,n=len(sub))
                        checks.append(dict(**info,**compare(sub,key,predict=cond)))
        # Matched groups where the upper q/y is the only cue to opposite outcomes.
        z=[r for r in rows if r['typ'] in ('sh','ch') and r['q']>=0]
        d=defaultdict(list)
        for r in z:d[r['page'],r['role'],r['prev'],r['text'][2:],r['q']].append(r)
        same=[]
        for g in d.values():
            if len({a['sh'] for a in g})!=2 or len({a['hit'] for a in g})!=2:continue
            for a in g:same.append({k:a[k] for k in ('page','line','j','hand','prev','text','q','hit','upper_q','upper_y')})
        if same:writecsv('twins.csv',same)
        print('Twins',len(same),'rows')
    writecsv('context_tests.csv',results)
    writecsv('placebos.csv',sorted(checks,key=lambda a:(a['target'],a['sample'],a['cue'],a['match'])))
if __name__=='__main__':run()
