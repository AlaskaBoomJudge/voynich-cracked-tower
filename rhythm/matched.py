"""Separate proximity on the sheet from adjacency in the reading."""
from pairs import *
def tests(mode='main',key='sweep',adjust=0,other=False):
    g=data(mode)
    i,j,flags,z=edges(g)
    y=residual(g,key,adjust)
    diff=abs(y[i]-y[j]);x=arr(g,'ux');h=arr(g,'uy');w=arr(g,'width')
    allowed=z['different'].copy()
    if other:allowed&=z['other']
    adj=flags['adjacent']&allowed
    near=flags['near']&allowed
    word2=flags['skip1']&allowed
    line=arr(g,'line')
    row=flags['row']&allowed
    across=(z['line']>0)&z['para']&allowed
    # Per relation record the held fixed source, observed other end and the mean for alternatives.
    out=[]
    for page,inside in groups(arr(g,'page')[i]).items():
        ix=inside[allowed[inside]]
        if not len(ix):continue
        a=g[i[ix[0]]]
        def collect(name,delta):
            if not delta:return
            v=np.asarray(delta)
            out.append(dict(mode=mode,variant=key,condition='other' if other else 'different',adjust=adjust,hand=a['hand'],sheet=a['sheet'],page=page,
                relation=name,n=len(v),obs=fmt(v[:,0].sum()),exp=fmt(v[:,1].sum())))
        local=ix[row[ix]|across[ix]]
        edges_at={}
        for u in local:
            edges_at.setdefault(i[u],[]).append(u);edges_at.setdefault(j[u],[]).append(u)
        # Compute averaged comparisons for each *pair*, even if both ends qualify.
        d=np.hypot(z['dx'][local],z['dy'][local])
        span={k:v for k,v in zip(local,d)}
        for name,flag in [('word',adj),('skip',word2),('vertical',near)]:
            comparisons={k:[] for k in ('row','radius','strip','block')}
            for e in ix[flag[ix]]:
                alt={k:[] for k in comparisons}
                for a0,b0 in ((i[e],j[e]),(j[e],i[e])):
                    ns=np.array(edges_at[a0])
                    ns=ns[ns!=e]
                    if len(ns)==0:continue
                    end=np.where(i[ns]==a0,j[ns],i[ns])
                    rad=np.hypot(z['dx'][ns],z['dy'][ns])
                    # Equal distance in two dimensions, anchored on this y.
                    same=np.abs(rad-span[e])<=.20*w[a0]
                    if name=='vertical':
                        cond={'row':(line[end]==line[b0])&(z['side'][ns]>=2),
                              'strip':(z['line'][ns]>=5)&(z['side'][ns]<=1),
                              'block':(line[end]==line[b0])&(z['side'][ns]>1)&(z['side'][ns]<=4)}
                    else:
                        cond={'row':row[ns]&(z['word'][ns]>=3),
                              'radius':across[ns]&same&(z['dy'][ns]>=15),
                              'strip':across[ns]&(z['line'][ns]>=5)&(abs(x[end]-x[b0])<=w[b0]),
                              'block':across[ns]&(z['line'][ns]<=3)&(abs(x[end]-x[b0])<=w[b0])}
                    for k,mask in cond.items():
                        if mask.any():alt[k].append(diff[ns[mask]].mean())
                for k,val in alt.items():
                    if val:comparisons[k].append((diff[e],np.mean(val)))
            for k,v in comparisons.items():collect(name+'_'+k,v)
    return out
def contrast(ds):
    rng=np.random.default_rng(14662);out=[]
    for name,g in by(ds,'relation').items():
        grp=by(g,'hand')
        if not all(h in grp for h in '23'):continue
        vals=[];est=[]
        for h in '23':
            t=by(grp[h],'sheet')
            sums=np.array([[sum(float(b[v]) for b in z) for v in ('obs','exp')] for z in t.values()])
            d=rng.multinomial(len(t),[1/len(t)]*len(t),size=10000)@sums
            vals.append(100*(1-d[:,0]/d[:,1]));est.append(100*(1-sums[:,0].sum()/sums[:,1].sum()))
        ci=np.quantile(vals[0]-vals[1],[.025,.975])
        out.append(dict(relation=name,h2=fmt(est[0]),h3=fmt(est[1]),gap=fmt(est[0]-est[1]),low=fmt(ci[0]),high=fmt(ci[1])))
    return out
def run():
    res=tests()
    put('paired_pages',res);put('hand_contrasts',contrast(rows('by_page'))+contrast(res))
    s=summary(res)
    put('matched',s)
    for kw in [dict(adjust=1),dict(other=True),dict(mode='native',key='hi_sweep'),dict(key='bend'),dict(key='pen'),dict(mode='short',key='short')]:
        s+=summary(tests(**kw),draws=3000)
    put('matched',s)
if __name__=='__main__':run()
