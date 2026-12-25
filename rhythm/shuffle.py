"""Fixed positions, labels and eligibility. Permute measurements only."""
from pairs import *
def permutations(draws=4000):
    g=data();i,j,F,z=edges(g)
    u=arr(g,'hand')[i]
    w=stream()
    middle=np.array([a.text.endswith('y') for a in w])[arr(g,'order')[i]+1]
    F['skip_y']=F['skip1']&middle;F['skip_no_y']=F['skip1']&~middle
    # Gap after an omitted section or illustration.
    F['gap']=(z['line']==0)&(z['word']==1)&~z['segment']
    F['one_or_two']=F['adjacent']|F['skip1']
    rng=np.random.default_rng(40231);out=[]
    for adj in [False,True]:
        y=residual(g,'sweep',adj)
        for level in ('face','line'):
            if adj and level=='face':continue
            keys=[(a['page'],a['hand'],a['seg'] if level=='line' else -1) for a in g]
            # Sort random ranks inside groups. All positions in g are contiguous by page and segment.
            unique,ids=np.unique(np.array(['|'.join(map(str,k)) for k in keys]),return_inverse=True)
            idx=np.argsort(ids,kind='stable')
            original=np.argsort(idx)
            measured={}
            for name in ('adjacent','skip1','skip_y','skip_no_y','skip2','skip34','far_word','row','next','near','near2','wrap','gap','one_or_two'):
                if level=='line' and name in ('row','next'):continue
                for h in ['all','2','3']:
                    for pre in (0,1):
                        if pre and (name not in ('adjacent','near','skip1') or h!='all'):continue
                        mask=z['different']&F[name]
                        if h!='all':mask&=(u==h)
                        if pre:mask&=z['other']
                        n=np.flatnonzero(mask)
                        if len(n)<20:continue
                        measured[(name,h,pre)]=(i[n],j[n],np.zeros(draws))
            for k in range(0,draws,100):
                # Sorting a uniform jitter inside integer labels never exchanges two groups.
                order=np.argsort(ids[None,:]+rng.random((min(100,draws-k),len(g))),axis=1)[:,original]
                a=y[order]
                for ii,jj,vals in measured.values():vals[k:k+len(a)]=abs(a[:,ii]-a[:,jj]).mean(1)
            for (name,h,pre),(ii,jj,vals) in measured.items():
                obs=abs(y[ii]-y[jj]).mean();exp=vals.mean()
                lo,hi=np.quantile(vals,[.025,.975]);p=(1+np.sum(abs(vals-exp)>=abs(obs-exp)))/(1+draws)
                out.append(dict(shuffle=level,adjust=int(adj),relation=name,hand=h,other=pre,n=len(ii),obs=fmt(obs),exp=fmt(exp),
                    closer=fmt(100*(1-obs/exp)),low=fmt(lo),high=fmt(hi),p=fmt(p)))
    put('shuffles',out)
if __name__=='__main__':permutations()
