"""Position, replacement letters and upper stroke length inside words."""
from reach import *
def contrasts(rows,keys,B=10000):
    # Simultaneous resampling of the same manuscript sheets at both offsets for both prefixes.
    by=defaultdict(lambda:np.zeros((2,2,2)))
    gg=defaultdict(list)
    for a in rows:
        if a['pre'] in ('o','qo'):gg[tuple(a[k] for k in ['pre']+keys.split())].append(a)
    for g in gg.values():
        if len(g)<2:continue
        f=np.array([[a['s4'],a['s8'],a['tall']] for a in g],float)
        f-=f.mean(0)
        z=by[g[0]['sheet']][int(g[0]['pre']=='qo')]
        z[:,0]+=np.sum(f[:,:2]**2,axis=0);z[:,1]+=f[:,:2].T@f[:,2]
    u=np.array(list(by.values()))
    def dif(m):
        s=m[...,1]/m[...,0]*100
        return np.array([s[...,0,1]-s[...,0,0],s[...,1,0]-s[...,1,1],s[...,0,1]-s[...,0,0]+s[...,1,0]-s[...,1,1]])
    val=dif(u.sum(0));draws=u[np.random.default_rng(34).integers(len(u),size=(B,len(u)))].sum(1)
    lo,hi=np.quantile(dif(draws),[.025,.975],axis=1)
    return {k+name:round(col[i],3) for i,k in enumerate(['o','qo','sum']) for name,col in [('',val),('_lo',lo),('_hi',hi)]}
def run():
    rows=read('prefix_sites.csv')
    s=[];tot=[];cross=[];another=[]
    for place in ['prior','actual']:
        v=[r for r in rows if r['place']==place]
        for key in ['page role rowtype','page role band','page role prior','page line']:
            z=contrasts(v,key)
            cross.append(dict(place=place,match=key,**z))
            print(place,key,*z.values())
        for prefix in ['o','qo','ch','sh','o+qo']:
            g=[r for r in v if r['pre'] in prefix.split('+')]
            for h in ['all','1','2','3','5']:
                sub=[a for a in g if h in ('all',a['hand'])]
                if not sub:continue
                for outcome in ['tall','k','t','l','d','empty','e']:
                    if h!='all' and outcome not in ['tall','l']:continue
                    vs=[dict(r,opening='yes' if (int(r['tall']) if outcome=='tall' else r['letter']==('' if outcome=='empty' else outcome)) else 'no') for r in sub]
                    n1,n0=[sum(r['hit']==m for r in vs) for m in ['1','0']]
                    y1,y0=[sum(r['hit']==m and r['opening']=='yes' for r in vs) for m in ['1','0']]
                    res=fit(vs,lambda r:int(r['hit']),'yes','page role rowtype pre')
                    row=dict(place=place,pre=prefix,hand=h,letter=outcome,hits=y1,n_hits=n1,others=y0,n_others=n0,**res)
                    tot.append(row)
                    if place=='prior' and h=='all' and prefix in ['o','qo'] and outcome in ['tall','l']:print(*row.values())
            if prefix=='o+qo':
                for alt in ['l','d','none','ch']:
                    vs=[]
                    for a in g:
                        t=a['remainder']
                        if t and t[0] in 'ktpf':vs.append(dict(a,rest=t[1:],opening='yes'))
                        if alt=='none' or t.startswith(alt):vs.append(dict(a,rest=t if alt=='none' else t[len(alt):],opening='no'))
                    for key in ['page pre rest','page pre rest role','page pre rest rowtype','page pre rest band']:
                        for cue in ['hit','up','down']:
                            res=fit(vs,lambda a:int(a['hit']) if cue=='hit' else (float(a[cue])/5 if a[cue] else None),'yes',key)
                            another.append(dict(place=place,alt=alt,cue=cue,match=key,**res))
                            if place=='prior' and key=='page pre rest role':print(alt,cue,*res.values())
    write('shift_tests.csv',cross);write('replacements.csv',tot);write('same_rest.csv',another)
    # At a location already aligned with an upper stroke, is its length also informative?
    landed=read('landing.csv')
    for families in ['o qo','ch sh','o','qo','all']:
        for k in ['both','q','y']:
            for threshold in [0,.65,.7]:
                sub=[r for r in landed if (families=='all' or r['pre'] in families.split()) and k in ('both',r['kind']) and float(r['shape'])>=threshold]
                for m in ['drop','strong','strict','capped','clear','reaches','up']:
                    def value(a):
                        if m=='clear':return (float(a['up'])-4-float(a['drop']))/5
                        if m=='capped':return min(DEPTH[a['kind']],float(a['drop']))/5
                        return float(a[m])/(1 if m=='reaches' else 5)
                    rec=dict(prefix=families,letter=k,cut=threshold,measure=m,**fit(sub,value,'yes','page kind pre'))
                    if threshold==.65 and families=='o qo' and m in ['drop','clear','capped','up']:print(*rec.values())
                    s.append(rec)
    write('landing_tests.csv',s)
if __name__=='__main__':run()
