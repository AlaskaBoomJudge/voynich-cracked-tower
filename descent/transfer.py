"""Conditional prediction, one pair per page, role and spelling remainder.
Learn the relative weights from other hands only. Keep the paired forms distinct."""
from paired import *
from scipy.optimize import minimize
from scipy.special import expit
def features(r):
    return [float(r['next']),float(r['hit'])]+[float(r[k])/5 if r[k] else None for k in ['up','up_left','up_right','up_box','down','earlier']]
def train(test,v):
    # Codes 0 next word begins q (+1), l/r (-1), else (0). 1 overhead. 2+ row pitches.
    if len(v)<2 or len({r['hand'] for r in v})<2:return []
    U=np.array([r['features'] for r in v],float)
    hands=np.array([r['hand'] for r in v]);out=[]
    for h in sorted(set(hands)):
        te=hands==h;X=U[~te]
        def loss(b):
            s=X@b
            return np.logaddexp(0,-s).sum()+.5*b@b,b-X.T@expit(-s)
        model=minimize(loss,np.zeros(X.shape[1]),jac=True,method='L-BFGS-B')
        assert model.success or np.max(abs(model.jac))<1.e-4
        for i in np.where(te)[0]:
            r=v[i];f=U[i]@model.x
            out.append(dict(hand=h,sheet=r['sheet'],high=r['high'],low=r['low'],score=1-np.logaddexp(0,-f)/np.log(2),
                            win=float(f>0)+.5*float(f==0),factor=np.exp(model.x[-1])))
    return out
def insert(data):
    # Comparisons include the bare word and adding one gallows to the same prefix and remainder.
    out=[]
    for alt in ['','l','d','ch']:
        by=defaultdict(list)
        for a in data:
            m=re.match('^(qo|o|ch|sh)(.*)$',a['text'])
            if m:
                p,t=m.groups()
                if t and t[0] in 'ktpf':by[a['page'],a['role'],p,t[1:]].append(dict(a,suffix=t[1:],prefix=p,high=True))
                if t.startswith(alt):by[a['page'],a['role'],p,t[len(alt):]].append(dict(a,suffix=t[len(alt):],prefix=p,high=False))
        for key,g in by.items():
            z=pair(g)
            if z:out.append(dict(task='insert_'+(alt or 'none'),**z))
    return out
def run():
    rows=read('rows.csv')
    extra=insert(rows);write('inside.csv',extra)
    db={r['id']:r for r in rows}
    w,ix=indices()
    for a in rows:
        p,l,j=a['id'].split('.');i=ix[p,l,int(j)]
        a['next']=0 if int(a['nextq'])==-1 else int(a['nextq'])-int(w[i+1].text[0] in 'lr')
    pairs=read('pairs.csv')+extra
    # Each observation orients the two feature vectors as high minus low. With a
    # symmetric logistic link and no intercept, reversing the display order cancels.
    for r in pairs:
        v1,v2=features(db[r['high']]),features(db[r['low']])
        r['du']=[x-y if x is not None and y is not None else None for x,y in zip(v1,v2)]
    output=[];extra_stats=[]
    for task in ['plume','tall','bare','insert','tall_vs_sh','insert_none','insert_l','insert_d','insert_ch']:
        pool=[r for r in pairs if r['task']==task]
        if task.startswith('insert_'):
            for cls in ['all','large']:
                stat=summary(pool,'up',cls);extra_stats.append(dict(task=task,sample=cls,**stat));print(task,cls,*stat.values())
        for i,k in enumerate(['up','up_left','up_right','up_box','down','earlier'],2):
            sub=[r for r in pool if r['du'][i] is not None]
            basefit=train(task,[dict(r,features=r['du'][:2]) for r in sub])
            fit2=train(task,[dict(r,features=r['du'][:2]+[r['du'][i]]) for r in sub])
            for h in ['all',*'12345']:
                sel=[(b,z) for b,z in zip(basefit,fit2) if h in ('all',z['hand'])]
                if not sel:continue
                block=defaultdict(float)
                for b,z in sel:
                    assert b['high']==z['high'] and b['low']==z['low']
                    block[z['sheet']]+=z['score']-b['score']
                q=np.array(list(block.values()));n=len(q)
                lo,hi=np.quantile(q[np.random.default_rng(1243).integers(n,size=(10000,n))].sum(1),[.025,.975])
                a=dict(task=task,cue=k,hand=h,pairs=len(sel),sheets=n,base_bits=round(sum(b['score'] for b,z in sel),3),
                   combined_bits=round(sum(z['score'] for b,z in sel),3),gain=round(q.sum(),3),lo=round(lo,3),hi=round(hi,3),
                   base_wins=sum(b['win'] for b,z in sel),combined_wins=sum(z['win'] for b,z in sel),odds=round(z['factor'],3) if h!='all' else '')
                output.append(a)
                if k=='up' and (task in ('plume','tall') or h=='all'):print(*a.values())
    write('transfer.csv',output);write('inside_tests.csv',extra_stats)
if __name__=='__main__':run()
