"""Does the extra left loop of t line up with a side-specific preference?"""
from position import *
def main():
    out=[];hands=[];data=[];shared=[];shape=[]
    for sample,code,join in [('main','ZL',False),('expanded','ZL',False),('join','ZL',True),('IT','IT',False),('RF','RF',False)]:
        z=matches(code,join);rows=testsites('sites' if code=='ZL' and not join else 'ZL_join' if join else code,sample)
        for a in rows:
            p=a['page'];l=int(a['line'])-1;s=sc[p];x=float(a['x'])
            a['quire']=a['sheet'][0]
            for side in ['tail','ref','far','past','forward']:
                if sample!='main' and side!='tail':continue
                row=l-int(side=='far')
                origin=x+.55*s*((side=='forward')-(side=='past'))
                e=obstacles(p,row,z.get((p,row),{}),s,origin,'alt' if side=='ref' else 'tail')
                for step in ([.08,.10,.12,.14,.16] if side=='tail' and sample=='main' else [.12]):
                    k=side+str(int(step*100))
                    b,c=[flags(e,d,rad=step)[0] for d in (-step,step)]
                    a[k]=b if b!=c else ''
                    if step==.12 and side=='tail':
                        a['category']='left' if b>c else 'right' if c>b else 'both' if b else 'neither'
                        a['radius']=int(abs(float(a['dx']))/.08) if a['dx']!='' else ''
                        if a['radius']==3:a['radius']=2
            if sample=='main':
                data.append({k:a[k] for k in ('id','text','hand','sheet','role','kind','dx','category','tail12','ref12','far12','past12','forward12')})
        for letters in ['kt','lk','lt','lkt']:
            base=[dict(a,y=int(a['letter']==letters[0])) for a in rows if a['letter'] in letters]
            for keys in ['page pre role','page pre rest','sheet hand pre rest']+(['page pre rest role','page pre rest prior','page pre role kind radius','page pre role prior','page pre role short_above','page pre role tight'] if sample=='main' and letters=='kt' else []):
                for x in ['tail12']+(['hit','blocked'] if keys in ('sheet hand pre rest','page pre rest','page pre role') else [])+(['tail8','tail10','tail14','tail16','ref12','far12','past12','forward12'] if sample=='main' and letters=='kt' and keys in ('page pre role','page pre rest') else []):
                    if x!='tail12' and 'radius' in keys:continue
                    v=[a for a in base if a[x]!='' and (a['hit'] if x=='blocked' else True) and (x!='ref12' or a['category']=='neither')]
                    if keys.endswith('tight'):v=[a for a in v if a['tight']!='']
                    res={}
                    for h in ['all','2','3']+(['1','5'] if sample=='main' and x=='tail12' else []):
                        tags=dict(sample=sample,letters=letters,match=keys,x=x)
                        u=[a for a in v if h in ('all',a['hand'])]
                        t,b=effect(u,x,keys)
                        out.append(dict(**tags,hand=h,**t));res[h]=b
                        if sample=='main' and x=='tail12' and keys=='page pre rest' and h=='all' and letters=='kt':
                            for a in varying(u,keys,x):
                                shared.append({k:a[k] for k in ('id','hand','page','pre','rest','text','kind','dx','category','hit','tight','above')})
                    hands.append(dict(**tags,**difference(res['2'],res['3'])))
        for h in ['all','2','3']:
            for (k,),v in group([a for a in rows if h in ('all',a['hand'])],'category').items():
                c=Counter(a['letter'] for a in v)
                shape.append(dict(sample=sample,hand=h,side=k,l=c['l'],k=c['k'],t=c['t'],k_share=tidy(c['k']/(c['k']+c['t']))))
    save('side_sites',data);save('sides',out);save('side_hands',hands);save('left_loop',shared);save('composition',shape)
if __name__=='__main__':main()
