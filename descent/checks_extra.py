"""Alternative reach proxy and specificity checks at the interior position."""
from letters import *
def lengthcheck():
    # Measure where the archive's word box ends relative to the fitted loop or triangle.
    # Use the externally stored word bottom deliberately to avoid following a stroke into another row.
    boxes={a['id']:a for a in read('boxes.csv')};wr={a['id']:a for a in read('words.csv')}
    z=read('locations.csv');res=[]
    for scene,data in [('start',z),('interior',[r for r in read('landing.csv') if r['pre'] in ('o','qo')])]:
        for k in 'qyl' if scene=='start' else 'qy':
            sub=[]
            for r in data:
                if r['kind']!=k or float(r['shape'])<.65:continue
                if scene=='start' and r['side']!=('start' if k=='q' else 'end'):continue
                r['word']=wr[r['upper']]['text']
                a=boxes[r['upper']]
                r['bottom']=float(a['center'])+.5*float(a['height'])-float(r['y'])
                r['boxh']=float(a['height'])
                r['sole']=int(not re.search('[qylmg]',r['word'][1:] if k=='q' else r['word'][:-1]))
                r['peaklen']=int(r['drop'])==dict(q=33,y=30,l=21)[k]
                r['clipped']=min(int(r['drop']),dict(q=21,y=16,l=10)[k])
                sub.append(r)
            for label,v in [('all',sub),('sole',[a for a in sub if a['sole']]),('below_cap',[a for a in sub if not a['peaklen']]),('same_word',sub)]:
                if not v:continue
                key='page'+(' pre' if scene=='interior' else '')+(' word' if label=='same_word' else '')
                for col in ['bottom','boxh','drop','clipped']:
                    field='ch' if scene=='start' else 'yes'
                    stat=fit(v,lambda a:float(a[col])/5,field,key)
                    obj=dict(scene=scene,kind=k,sample=label,measure=col,capped=sum(r['peaklen'] for r in v),
                        corr=round(np.corrcoef([float(r['drop']) for r in v],[float(r['bottom']) for r in v])[0,1],3),**stat)
                    res.append(obj)
                    if label=='all' and col in ('bottom','drop') or label=='below_cap' and col=='drop':print(*obj.values())
    write('length_checks.csv',res)
def specific():
    db=matches();s=scale()
    rows=[r for r in read('prefix_sites.csv') if r['place']=='prior' and r['pre'] in ['o','qo']]
    edges=[]
    for a in rows:
        p=a['page'];l=int(a['line']);j=int(a['id'].split('.')[2]);prev=db[p,l][j-1];top=db[p,l-1]
        target=prev['x']+prev['w']+(.28+float(a['dx']))*s[p]
        for side,c,o in [('start','q','o'),('end','y','n')]:
            near=[]
            for b in top.values():
                center=b['x']+.1*s[p] if side=='start' else b['x']+b['w']-.12*s[p]
                dx=(center-target)/s[p]
                if abs(dx)>.12000001:continue
                near.append((b['text'][0 if side=='start' else -1],dx))
            if len(near)!=1:continue
            letter,dx=near[0]
            other='on_y' if c=='q' else 'on_q'
            if int(a[other]):continue
            edges.append(dict(a,which=c,letter=letter,bin=int(np.clip(np.floor((dx+.1200001)/.06),0,3))))
    out=[]
    for k,o in [('q','o'),('y','n'),('l','n'),('r','n')]:
        for pre in ['o','qo','both']:
            g=[r for r in edges if r['which']==('q' if k=='q' else 'y') and r['letter'] in [k,o] and pre in ['both',r['pre']]]
            for key in ['page pre role','page pre role bin']:
                rec=dict(pre=pre,letter=k,reference=o,match=key,**matched(g,k,'yes',key))
                out.append(rec)
                if pre=='both':print(*rec.values())
    write('specificity.csv',out)
    # Exact alternative L or no inserted gallows. Only groups varying in both features count.
    pairs=[]
    for alt in ('l','none','d','ch'):
        vs=[]
        for a in rows:
            t=a['remainder']
            if t and t[0] in 'ktpf':vs.append(dict(a,letter=a['hit'],rest=t[1:],opening='yes'))
            if alt=='none' or t.startswith(alt):vs.append(dict(a,letter=a['hit'],rest=t if alt=='none' else t[len(alt):],opening='no'))
        for key in ['page pre rest','page pre rest role','page pre rest role rowtype']:
            g=matched(vs,'1','yes',key)
            pairs.append(dict(alt=alt,match=key,**g))
            if key.endswith('role'):print(alt,*g.values())
    write('exact.csv',pairs)
if __name__=='__main__':lengthcheck();specific()
