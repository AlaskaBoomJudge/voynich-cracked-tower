"""Compare unopposed y trajectories with the eight previously marked junctions."""
from trace import *
def rnd(x):return round(float(x),4) if np.isfinite(x) else ''
def at(p,y):
    return np.interp(y,p[:,1],p[:,0],left=np.nan,right=np.nan) if len(p) else np.nan
def profiles(cut=.30):
    for a,p,m in paths(cut):
        b=dict(n=int(a['n']),id=a['id'],group=a['group'],case=int(a['case']),page=a['page'],hand=a['hand'],sheet=a['sheet'],
               text=a['text'],role=a['role'],size=float(a['size']),score=float(a['uscore']),deep=int(a['deep']),wide=int(a['side']),
               end=rnd(p[-1,1]) if len(p) else 0,left=rnd(max(p[:,0])) if len(p) else 0)
        b.update({f'x{d}':rnd(at(p,d)) for d in [1,2,4,6,8,10,12,14,16]})
        yield b,p,m
def diffs(cut):
    allp=list(profiles(cut));marks=cases()
    for a,p,_ in allp:
        if not a['case']:continue
        t=marks[a['id']];x=-float(t['dx']);y=float(t['dy'])
        for b,q,m in allp:
            if b['group']=='contact' or a['hand']!=b['hand']:continue
            if b['group']=='repeat' and not (b['page']==a['page'] and a['text']==b['text']):continue
            z=at(q,y)
            d=np.sqrt(((m-[x,y])**2).sum(axis=1)).min() if len(m) else np.inf
            j=y-3
            # Before contact. Use the center relative to the first tail row for a second check.
            near=at(q,j);target=at(p,j);first=at(q,1);firsttarget=at(p,1)
            offset=near-first;own=target-firsttarget
            ys=np.arange(1,j+.001,.5)
            ds=np.array([at(p,yy)-at(q,yy) for yy in ys])
            rmse=np.sqrt(np.mean(ds**2))
            yield dict(cut=cut,case=a['case'],upper=a['id'],hand=a['hand'],group=b['group'],n=b['n'],id=b['id'],text=b['text'],
                same_face=int(b['page']==a['page']),same_word=int(b['text']==a['text']),same_sheet=int(b['sheet']==a['sheet']),
                wide=int(b['wide']<=86),size_near=int(abs(b['size']-a['size'])<=.101),clear=int(b['deep']<=10),
                x=rnd(x),y=rnd(y),left=b['left'],end=b['end'],reached=int(np.isfinite(z)),at_height=rnd(z),as_far=int(z>=x),
                nearest=rnd(d),near1=int(d<=1),near2=int(d<=2),near3=int(d<=3),
                above_y=rnd(j),above_target=rnd(target),above_blank=rnd(near),above_as_far=int(near>=target),
                drift_target=rnd(own),drift_blank=rnd(offset),drift_as_far=int(offset>=own),rmse=rnd(rmse),
                x4=rnd(at(p,4)),x4_blank=rnd(at(q,4)),early=int(at(q,4)>=at(p,4)),all_left=int(b['left']>=x))
def summaries(rows):
    for k,g in by(rows,'case').items():
        for name,f in [('all',lambda r:1),('wide',lambda r:r['wide']),('clear',lambda r:r['clear']),
                       ('size',lambda r:r['size_near']),('page',lambda r:r['same_face']),
                       ('elsewhere',lambda r:not r['same_sheet']),('word',lambda r:r['same_word'])]:
            z=[v for v in g if v['group']=='blank' and f(v)]
            a=g[0]
            count=lambda key:sum(r[key] for r in z)
            chosen=[r for r in z if r['rmse']!='' and r['nearest']!='']
            best=min(chosen,key=lambda r:r['rmse']+.45*r['nearest']) if chosen else None
            yield dict(cut=a['cut'],sample=name,case=k,upper=a['upper'],hand=a['hand'],x=a['x'],y=a['y'],n=len(z),
                **{u:count(u) for u in 'reached as_far near1 near2 near3 all_left early above_as_far drift_as_far'.split()},
                above_n=sum(r['above_blank']!='' for r in z),above_y=a['above_y'],above_target=a['above_target'],drift_target=a['drift_target'],
                close_trace=sum(r['rmse']!='' and r['rmse']<=1 and r['near2'] for r in z),
                best=best['id'] if best else '',n_best=best['n'] if best else '')
def run():
    group=[a for a,_,_ in profiles()]
    print(Counter((a['group'],a['hand']) for a in group))
    put('measured',group)
    cmp=[];out=[]
    for cut in [.30,.22,.40]:
        u=list(diffs(cut));cmp+=u;out+=list(summaries(u))
    put('comparisons',cmp);put('counts',out)
    for name in ['all','wide','page']:
        print(name)
        for r in out:
            if r['cut']==.30 and r['sample']==name:
                print(*[r[u] for u in 'case x y n reached as_far near1 near2 all_left early above_as_far above_n drift_as_far close_trace best'.split()])
    for h,z in by([r for r in group if r['group']=='blank'],'hand').items():
        print('hand',h,len(z),'pages',len(by(z,'page')),'sheets',len(by(z,'sheet')))
        for k in ['end','left','x4','x6','x10']:
            print(k,np.quantile([r[k] for r in z if r[k]!=''],[.1,.25,.50,.75,.90]))
if __name__=='__main__':run()
