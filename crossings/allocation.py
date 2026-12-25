"""Decompose change in counts on identical exposure-varying strata. Evaluate the plain-ch effect."""
from register import *
from scipy.special import logsumexp
from scipy.stats import hypergeom
from scipy.optimize import minimize_scalar
def load():
    rows=readcsv(here/'contexts.csv')
    for r in rows:
        for k in ('hit','line','j','sh','upper_q','upper_y'):r[k]=int(r[k])
    return rows
def process(rows,level='prev'):
    strata=defaultdict(list)
    for r in rows:
        key=(r['page'],r['role'])
        if level=='prev':key+=(r['prev'],)
        strata[key].append(r)
    stats=[];blocks=[]
    for group in strata.values():
        n=len(group);m=sum(r['hit'] for r in group)
        if not 0<m<n:continue
        ref=group[0]
        obj=dict(sheet=ref['sheet'],hand=ref['hand'],n=n,m=m)
        for typ in ['ch','sh','bench','tall','other']:
            z=[r for r in group if (r['typ'] in ('ch','sh') if typ=='bench' else r['typ']==typ)]
            k=len(z);a=sum(r['hit'] for r in z)
            obj[typ]=[a,m*k/n,a*(n-m-k+a)/n,(m-a)*(k-a)/n]
            if typ=='ch' and 0<k<n:
                x=np.arange(max(0,m+k-n),min(k,m)+1)
                blocks.append((ref['hand'],ref['sheet'],x-a,hypergeom.logpmf(x,n,m,k)))
        stats.append(obj)
    for h in ['all',*'12345']:
        z=[r for r in stats if h in ('all',r['hand'])]
        if not z:continue
        n=sum(r['n'] for r in z);m=sum(r['m'] for r in z)
        for typ in ['ch','sh','bench','tall','other']:
            a,b,u,v=np.sum([r[typ] for r in z],axis=0)
            by=defaultdict(float)
            for r in z:by[r['sheet']]+=r[typ][0]-r[typ][1]
            diffs=np.array(list(by.values()))
            boot=diffs[np.random.default_rng(67).integers(len(by),size=(20000,len(by)))].sum(axis=1)
            lo,hi=np.quantile(boot,[.025,.975])
            counts.append(dict(level=level,hand=h,opening=typ,groups=len(z),n=n,exposed=m,observed=int(a),expected=round(b,3),
                    difference=round(a-b,3),lo=round(lo,3),hi=round(hi,3),mh=round(u/v,3) if v else ''))
    fits=[]
    for h in sorted({a[0] for a in blocks}):
        train=[a for a in blocks if a[0]!=h]
        def ell(a,b):return logsumexp(a[3]+a[2]*b)
        opt=minimize_scalar(lambda b:sum(ell(a,b) for a in train)+.5*b*b,bounds=(-4,4),method='bounded')
        assert opt.success
        for a in blocks:
            if a[0]==h:fits.append((h,a[1],opt.x,(ell(a,0)-ell(a,opt.x))/np.log(2)))
    for h in ['all',*'12345']:
        z=[r for r in fits if h in ('all',r[0])]
        if not z:continue
        by=defaultdict(float)
        for _,s,coef,gain in z:by[s]+=gain
        g=np.array(list(by.values()))
        lo,hi=np.quantile(g[np.random.default_rng(68).integers(len(by),size=(20000,len(by)))].sum(axis=1),[.025,.975])
        forecast.append(dict(level=level,held_out=h,odds=round(np.exp(coef),4) if h!='all' else '',
                        groups=len(z),sheets=len(by),bits=round(g.sum(),3),lo=round(lo,3),hi=round(hi,3)))
if __name__=='__main__':
    rows=load();counts=[];forecast=[]
    for level in ('prev','page'):process(rows,level)
    writecsv('balance.csv',counts);writecsv('ch_predictions.csv',forecast)
    for a in counts:
        if a['level']=='prev' and (a['hand']=='all' or a['opening']=='ch'):print(*a.values())
    for a in forecast:
        if a['level']=='prev':print(*a.values())
