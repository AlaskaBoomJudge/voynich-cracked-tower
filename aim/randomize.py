"""Shuffle measured post angles within pages. Report direction and hand differences."""
from results import *
def tests():
    rows=read('angles')
    out=[];examples=[]
    for sample,sel in [('main',lambda r:r['clean']=='1'),('bands',lambda r:r['bands']=='1'),('agree',lambda r:r['agree']==r['clean']=='1'),
                       ('separated',lambda r:r['clean']=='1' and float(r['gap'])>=29)]:
        for match in ['page letter','page letter kind','page letter pre']:
            for step in [1,2,4]:
                rng=np.random.default_rng(180722)
                arr=[]
                for key,g in keys([r for r in rows if sel(r)],match).items():
                    n=len(g)
                    if n<2:continue
                    lev=np.array([float(a['lean']) for a in g])
                    deriv=np.array([float(a['delta'+str(step)]) for a in g])
                    # Leave one out reference = n/(n-1) times centered lean.
                    x=(lev-lev.mean())*n/(n-1)
                    y=deriv/(2*step)*16/9
                    valid=abs(deriv)>=.1
                    draw=np.vstack((x,x[rng.random((6000,n)).argsort(1)]))
                    arr.append((g[0]['hand'],g[0]['sheet'],np.stack([np.full(len(draw),n),np.full(len(draw),sum(valid)),
                               (draw*y).sum(1),((draw[:,valid]*y[valid])>0).sum(1)],axis=1)))
                    if match=='page letter' and step==2 and sample=='main':
                        for i,r in enumerate(g):
                            examples.append(dict(**{k:r[k] for k in ['case','id','hand','sheet','kind','letter','lean','zone','status','minus2','plus2']},
                                               centered=number(x[i]),change=number(deriv[i]),distinct=int(valid[i]),toward=int(x[i]*y[i]>0)))
                for metric in ['direction','gain']:
                    def stat(a):
                        n,z=(1,3) if metric=='direction' else (0,2)
                        return 100*a[:,z]/np.maximum(a[:,n],1)
                    stats=[];groups=[]
                    for h in ['2','3','all']:
                        s=[(k,a) for hand,k,a in arr if h=='all' or hand==h]
                        items=defaultdict(list)
                        for key,a in s:items[key].append(a[0])
                        n=len(items);sh=np.stack([sum(g) for g in items.values()])
                        bs=np.random.default_rng(473111+n).multinomial(n,[1/n]*n,size=6000)@sh
                        totals=sum(a for k,a in s);obs=totals[0]
                        p=stat(totals);boot=stat(bs)
                        drop=stat(obs-sh)
                        stats.append((p,boot,drop));groups.append((n,int(obs[0]),int(obs[1]),int(obs[3])))
                    stats.append(tuple(a-b if j<2 else np.r_[a-stats[1][0][0],stats[0][0][0]-b] for j,(a,b) in enumerate(zip(*stats[:2]))))
                    for hand,(p,bs,d),size in zip(['2','3','all','2 minus 3'],stats,groups+[(0,0,0,0)]):
                        null=p[1:];mu=null.mean()
                        pv=(1+sum(abs(null-mu)>=abs(p[0]-mu)))/(len(null)+1)
                        out.append(dict(sample=sample,match=match,shift=step,metric=metric,hand=hand,sheets=size[0],n=size[1],distinct=size[2],toward=size[3],
                                     actual=number(p[0]),shuffled=number(mu),p_two=number(pv),lo=number(np.quantile(bs,.025)),hi=number(np.quantile(bs,.975)),
                                     drop_lo=number(min(d)),drop_hi=number(max(d))))
    save('permutation',out);save('direction',examples)
if __name__=='__main__':tests()
