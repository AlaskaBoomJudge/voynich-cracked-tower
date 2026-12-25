"""Pairwise physical similarity. Compare like positions within the same photograph."""
from collect import *
import itertools
def cast(r):
    ints='ux uy line j order index seg para ok ok6 ok10 strict hi_ok main use native clean'.split()
    for k in ints:r[k]=int(r[k])
    for k in 'sweep bend short far first late hi_sweep width_ink pen contrast size width score'.split():r[k]=float(r[k])
    return r

def data(mode='main'):
    allrows=[cast(a) for a in rows('strokes')]
    def eligible(a):
        if mode=='full':return a['use']
        if a['page'] in ('f116r','f103r'):return False
        if mode=='short':return a['ok6'] and a['score']>=.66
        if mode=='relaxed':return a['ok']
        if mode=='native':return a['use'] and a['hi_ok']
        if mode=='strict':return a['strict']
        if mode=='long':return a['use'] and a['ok10']
        return a['use']
    return [a for a in allrows if eligible(a)]

def groups(v):
    u={}
    for j,key in enumerate(v):u.setdefault(key,[]).append(j)
    return {k:np.array(v) for k,v in u.items()}
def arr(g,k):return np.array([a[k] for a in g])
def edges(g):
    l=[];r=[]
    for ix in groups([(a['page'],a['hand']) for a in g]).values():
        i,j=np.triu_indices(len(ix),k=1)
        l.append(ix[i]);r.append(ix[j])
    i,j=np.concatenate(l),np.concatenate(r)
    def diff(k):
        v=arr(g,k);return v[j]-v[i]
    def same(k):
        v=arr(g,k);return v[j]==v[i]
    assert np.min(diff('order'))>0
    line=diff('line');word=diff('j');dy=diff('uy');dx=diff('ux')
    before=arr(g,'before')[j];wid=arr(g,'width')[i]
    side=abs(dx)/wid
    same_row=(line==0)&same('seg')&(dx>12)&(abs(dy)<32)
    down=(line>0)&same('para')
    nextline=down&(line==1)
    wrap=nextline&(diff('order')==1)&(before=='wrap')
    near=nextline&(side<=1)&(dy>=15)&(dy<=70)
    gap=diff('order')
    # Focus on successive positions in the inherited reading and physical closeness separately.
    flags=dict(adjacent=same_row&(word==1),skip1=same_row&(word==2),skip2=same_row&(word==3),
               skip34=same_row&(word>=4)&(word<=5),far_word=same_row&(word>=6),
               row=same_row,wrap=wrap,wrap3=nextline&(gap<=3),next=nextline,
               near=near,across=nextline&(side>=4),second=down&(line==2),
               lines34=down&(line>=3)&(line<=4),lines58=down&(line>=5)&(line<=8),
               lines9=down&(line>=9),separate=(line==1)&~same('para'),
               near2=down&(line==2)&(side<=1)&(dy>=30)&(dy<=130),
               firstlast=nextline&(arr(g,'role')[i]=='end')&(arr(g,'role')[j]=='line'))
    return i,j,flags,dict(word=word,line=line,dy=dy,dx=dx,side=side,order=gap,
          different=~same('text'),other=~same('prior'),para=same('para'),segment=same('seg'),inside=(arr(g,'role')[i]=='inside')&(arr(g,'role')[j]=='inside'))
def residual(g,key,adjust=True):
    # Standardize only for the auxiliary model. All distances remain in reference pixels.
    y=arr(g,key).astype(float)
    out=y.copy()
    if not adjust:return out
    for hand,ix in groups(arr(g,'hand')).items():
        h=[g[k] for k in ix]
        features=[]
        for k in ['size','score','width_ink','pen','contrast','ux','uy']:
            v=arr(h,k).astype(float);v=(v-v.mean())/(v.std()+.0001)
            features.extend([v,v*v])
        for k in ['prior','role','text']:
            for cat,ii in groups(arr(h,k)).items():
                if k=='text' and len(ii)<6:continue
                z=np.zeros(len(h));z[ii]=1
                features.append(z)
        X=np.stack(features,axis=1)
        z=y[ix].copy()
        for p,ii in groups(arr(h,'page')).items():
            z[ii]-=z[ii].mean()
            X[ii]-=X[ii].mean(0)
        beta=np.linalg.solve(X.T@X+5*np.eye(X.shape[1]),X.T@z)
        out[ix]=y[ix]-X@beta
    return out
def fmt(x):return round(float(x),6) if np.isfinite(x) else ''
def analyze(mode='main',variant='sweep',condition='different',corrected=False,save_pairs=False,sample=None):
    g=data(mode) if sample is None else sample
    i,j,flags,z=edges(g)
    allowed=z['different'].copy()
    if condition=='other':allowed&=z['other']
    if condition in ('kk','tt'):
        glyph=arr(g,'prior')
        allowed&=(glyph[i]==condition[0])&(glyph[j]==condition[0])
    if condition=='inside':allowed&=z['inside']
    if condition=='all':allowed[:]=True
    if condition=='same':allowed=~z['different']
    y=residual(g,variant,corrected)
    dist=np.abs(y[i]-y[j])
    page=arr(g,'page')[i]
    pidx=groups(page)
    tests=[];outputs=[]
    for p,idx in pidx.items():
        ix=idx[allowed[idx]]
        if not len(ix):continue
        a=g[i[ix[0]]];baseline=dist[ix].mean()
        for k,f in flags.items():
            take=ix[f[ix]]
            if not len(take):continue
            tests.append(dict(mode=mode,variant=variant,condition=condition,adjust=int(corrected),hand=a['hand'],sheet=a['sheet'],page=p,relation=k,
                n=len(take),obs=fmt(dist[take].sum()),exp=fmt(len(take)*baseline)))
    if save_pairs:
        links=[]
        for k in ('adjacent','wrap','near','next'):
            for e in np.where(allowed&flags[k])[0]:
                a,b=g[i[e]],g[j[e]]
                links.append(dict(relation=k,page=a['page'],sheet=a['sheet'],hand=a['hand'],a=a['id'],b=b['id'],first=a['text'],second=b['text'],
                    x0=a['ux'],x1=b['ux'],y0=a['uy'],y1=b['uy'],left0=a[variant],left1=b[variant],absdiff=fmt(dist[e]),words=z['order'][e],other=int(z['other'][e])))
        put('pairs',links)
    return tests

def summary(tests,seed=82717,draws=5000):
    rng=np.random.default_rng(seed)
    out=[]
    for k,g in by(tests,'relation').items():
        for h,group in [('all',g),*sorted(by(g,'hand').items())]:
            a=group[0];s=by(group,'sheet')
            sums=np.array([[sum(b[v] for b in z) for v in ('n','obs','exp')] for z in s.values()])
            n,m,b=sums.sum(0)
            if len(s)>=4:
                t=rng.multinomial(len(s),[1/len(s)]*len(s),size=draws)@sums
                ci=np.quantile(100*(1-t[:,1]/np.maximum(t[:,2],1e-8)),[.025,.975])
            else:ci=[np.nan,np.nan]
            out.append(dict(mode=a['mode'],variant=a['variant'],condition=a['condition'],adjust=a['adjust'],relation=k,hand=h,n=int(n),pages=len(group),
                sheets=len(s),favored=int(sum(sums[:,1]<sums[:,2]-1e-5)),obs=fmt(m/n),exp=fmt(b/n),closer=fmt(100*(1-m/b)) if b else '',
                low=fmt(ci[0]),high=fmt(ci[1])))
    return out
def run():
    tests=analyze(save_pairs=True)
    put('by_page',tests);put('results',summary(tests))
    checks=[]
    for mode,key,c,adj in [('main','sweep','other',0),('main','sweep','inside',0),('main','sweep','different',1),
         ('main','sweep','same',0),('main','sweep','all',0),('native','hi_sweep','different',0),
         ('short','short','different',0),('long','far','different',0),('strict','sweep','different',0),
         ('relaxed','sweep','different',0),('full','sweep','different',0),
         *[('main',k,'different',0) for k in ('first','late','bend','width_ink','pen')]]:
        tmp=analyze(mode,key,c,adj)
        checks+=summary(tmp,draws=3000)
    put('checks',checks)
if __name__=='__main__':run()
