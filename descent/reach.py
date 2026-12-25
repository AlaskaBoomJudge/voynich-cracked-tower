"""Compare openings within page and upper letter. Every row is an aligned pair."""
from windows import *
def load():
    rpos=readcsv(topdir/'crossings/contexts.csv')
    env={tag(a['page'],a['line'],a['j']):a for a in rpos}
    tr={(r['id'],r['side']):r for r in read('traces.csv')}
    wr={r['id']:r for r in read('words.csv')}
    labels={(a['upper'],a['kind']):a for a in read('checks.csv')}
    out=[]
    for link in read('links.csv'):
        key=(link['upper'],link['side'])
        if key not in tr:continue
        a=tr[key];k=a['kind'];v=env[link['id']]
        scored_side='start' if k=='q' else 'end'
        label=labels.get((link['upper'],k),{}) if int(link['near']) and link['side']==scored_side else {}
        b=wr[link['upper']];c=wr[link['prev']]
        out.append(dict(id=link['id'],upper=link['upper'],page=a['page'],sheet=c['sheet'],hand=v['hand'],role=v['role'],prev=v['prev'],prior=v['prev'][-1],
                text=v['text'],opening=start(v['text']),cap=v['typ'],nextq=int(v['q']),word=b['text'],kind=k,side=a['side'],
                near=int(link['near']),double=int(link['double']),dist=float(link['dist']),actual=float(link['actual']) if link['actual'] else 10.,
                bin=int(np.floor((float(link['dist'])+.1200001)/.06)),peak=float(a['peak']),shape=float(a['shape']),score=float(a['score']),
                x=int(a['x']),y=int(a['y']),width=float(a['width']),sz=float(a['sz']),height=float(a['height']),projected=float(link['projected']),
                **{f:int(a[f]) for f in ['weak','drop','strong','strict','xend','yend','reaches']},
                check=label.get('label',''),rating=label.get('rating','')))
    return out
def event(r,target):
    if target=='benches':return int(r['opening'] in ('ch','sh'))
    if target=='marked':return int(r['opening']=='sh') if r['opening'] in ('ch','sh') else None
    return int(r['opening']==target)
def fit(rows,X,target='ch',keys='page',B=6000,seed=878):
    # OLS with group fixed effects and sheet bootstrap. X is in the units being reported.
    g=defaultdict(list);bl=defaultdict(lambda:np.zeros(2))
    un=[];ng=nt=0
    for r in rows:
        y=event(r,target);x=X(r)
        if y is None or x is None:continue
        g[tuple(r[k] for k in keys.split())].append((x,y,r['sheet']))
        un.append((x,y))
    for vals in g.values():
        if len(vals)<2:continue
        v=np.array([a[:2] for a in vals],dtype=float)
        v-=v.mean(0)
        s=v[:,0]@v
        if s[0]<=1e-9:continue
        assert len({a[2] for a in vals})==1
        bl[vals[0][2]]+=s
        ng+=1;nt+=len(vals)
    e=lo=hi=dl=dh=''
    if len(bl)>=2:
        z=np.array(list(bl.values()))
        vals=z.sum(0);e=round(100*vals[1]/vals[0],3)
        left=vals-z
        dl,dh=np.round([np.min(100*left[:,1]/left[:,0]),np.max(100*left[:,1]/left[:,0])],3)
        if B:
            t=z[np.random.default_rng(seed).integers(len(z),size=(B,len(z)))].sum(axis=1);t=t[t[:,0]>1.e-9]
            lo,hi=np.round(np.quantile(100*t[:,1]/t[:,0],[.025,.975]),3)
    return dict(n=len(un),used=nt,groups=ng,sheets=len(bl),points=e,lo=lo,hi=hi,drop_min=dl,drop_max=dh)
def keep(r):
    return r['side']==('start' if r['kind']=='q' else 'end') and r['near'] and r['shape']>=.65
def tests(rows):
    results=[];freq=[]
    for k in 'qyl':
        kk=[r for r in rows if r['kind']==k and r['side']==('start' if k=='q' else 'end')]
        thresh=DEPTH[k]
        v=[r for r in kk if keep(r)]
        checks=[r for r in kk if r['rating'] in ('S','R')]
        print(k,len(v),Counter((r['hand'],r['cap']) for r in v))
        for name,sub in [('fixed',v),('visible',checks),('all',[a for a in kk if a['near']]),('high',[a for a in v if a['shape']>=.72]),
                         ('unique',[a for a in v if a['double']<2]),
                         ('actual_x',[a for a in kk if a['shape']>=.65 and abs(a['actual'])<=.1200001]),
                         ('offset',[a for a in kk if a['shape']>=.65 and .25<=abs(a['dist'])<=.4]),
                         *[(h,[a for a in v if a['hand']==h]) for h in '123']]:
            for outcome in ['ch','sh','marked','benches','tall','q','o','d','l']:
                def evaluate(feature,func,keys='page'):
                    f=fit(sub,func,outcome,keys)
                    z=dict(kind=k,sample=name,target=outcome,measure=feature,match=keys,**f)
                    results.append(z)
                    if outcome=='ch' and (name in ['fixed','visible','offset','actual_x'] and keys=='page' or feature=='drop' and keys=='page'):print(*z.values())
                if name=='visible':evaluate('rated',lambda r: int(r['rating']=='R'))
                else:
                    evaluate('drop',lambda r:r['drop']/5)
                    if name=='fixed' or outcome=='ch':
                        evaluate('reaches',lambda r:r['reaches'])
                    if name=='fixed':
                        for feature in ['strong','weak','strict']:
                            evaluate(feature,lambda r:r[feature]/5)
                        evaluate('limited',lambda r:min(r['drop'],thresh)/5)
                        for key in ['role','role prior','word','bin','prev','sz']:
                            evaluate('drop',lambda r:r['drop']/5,'page '+key)
            bins=[('short',lambda r:r['drop']<thresh),('medium',lambda r:thresh<=r['drop']<thresh+6),('long',lambda r:r['drop']>=thresh+6)]
            if name=='visible':bins=[('short',lambda r:r['rating']=='S'),('reached',lambda r:r['rating']=='R')]
            for label,f in bins:
                z=[r for r in sub if f(r)]
                freq.append(dict(kind=k,sample=name,group=label,n=len(z),**{o:sum(r['opening']==o for r in z) for o in ['ch','sh','tall','q','o','d','l']}))
                if name in ['fixed','visible']:print(*freq[-1].values())
    write('trends.csv',results);write('bins.csv',freq)
if __name__=='__main__':
    data=load()
    write('locations.csv',[r for r in data if r['near']])
    tests(data)
