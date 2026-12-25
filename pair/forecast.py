"""Mask q in o/qo spellings and predict it. Also forecast starts without seeing the target."""
from common import *
from rules import family,branch
from choice import predict,design
from functools import lru_cache

@lru_cache(None)
def traits(w):
    if not w:return {'missing':1}
    return {'initial'+start(w):1,'last'+end(w):1,'branch'+branch(w):1,'type'+shape(w):1,
            'word'+w:1,'penult'+str(units(w)[-2:]):.65,'base'+start(strip(w,'four')):.7,
            'pair'+start(w)+branch(w):.7,'len'+str(min(6,len(units(w)))):.6}
def analyze(xs,merge=False,save=False):
    above={ (r.page,r.locus):p[i-1] for p in allparas() for i,r in enumerate(p) if i}
    out=[]
    for j in range(5):
        for task in ['mask','q','ch/sh'] if j else ['mask']:
            data=[];ids=[]
            for v in xs:
                w=v.t[j]
                if task=='mask' and not family(w):continue
                prev=above[v.r.page,v.r.locus]
                y=int(B(w) if task=='ch/sh' else w.startswith('q'))
                x={'meta':{'hand'+v.r.hand:1,'var'+v.r.language:1,'sec'+v.r.section:1,'pos'+str(min(5,v.pos)):1},
                   'above':traits(token(prev,j,merge)),'left':traits(v.t[j-1] if j else token(prev,-1,merge)),
                   'first':traits(v.t[0]),'second':traits(v.t[1])}
                if task=='mask':
                    base=strip(w,'q')
                    x['base']={'word'+base:1,'beg'+str(units(base)[:2]):1,'end'+end(base):1,'form'+shape(base):1,'len'+str(min(6,len(units(base)))):.65}
                if j>=2:
                    a,b=v.t[:2]
                    x['both']={'ss'+start(a)+start(b):.65,'es'+branch(a)+start(b):.65,
                               'ee'+branch(a)+branch(b):.65,'se'+start(a)+branch(b):.65,'gg'+shape(a)+shape(b):.65}
                data.append((v.half,v.sheet,v.pid,y,x));ids.append(v)
            folds=np.array([r[0] for r in data])
            y=np.array([r[3] for r in data])
            ref=['meta']+(['base'] if task=='mask' else [])
            models={'meta':['meta'],'ref':ref,'up':ref+['above'],'left':ref+['left'],'upLeft':ref+['above','left']}
            if task!='mask':del models['meta']
            if j>=2:
                models['open']=ref+['first','second','both']
                if j>=3:models['local+open']=ref+['left','first','second','both']
            print('word',j+1,task,len(y),'positive',sum(y),'  accuracy / bits lost / gain vs reference / gain vs left, pooled and each half')
            preds={}
            for name,keys in models.items():
                x=design(data,keys);p=np.zeros(len(y))
                for h in (0,1):
                    test=folds==h
                    active=np.count_nonzero(x[~test],axis=0)>=6
                    p[test]=predict(x[:,active],y,test)
                preds[name]=p
                loss=-np.log2(np.where(y,p,1-p))
                if name in ('meta','ref'):baseline=loss
                if name=='left':left=loss
                print(name,'%.3f %.4f %+.4f'%(((p>.5)==y).mean(),loss.mean(),(baseline-loss).mean()),
                    *(['%+.4f'%np.mean((left-loss)[ix]) for ix in [folds>=0,folds==0,folds==1]] if name in ['upLeft','open','local+open'] else []))
            if j==1 and task=='ch/sh':
                # Four simple groups only, with one pseudocount per outcome.
                for key in [lambda v:0,lambda v:branch(v.t[0]),lambda v:(v.r.hand,branch(v.t[0]))]:
                    p=np.zeros(len(y))
                    for h in (0,1):
                        pool=defaultdict(list)
                        for v,t in zip(ids,y):
                            if v.half!=h:pool[key(v)].append(t)
                        for i,v in enumerate(ids):
                            if v.half==h:
                                s=pool[key(v)];p[i]=(1+sum(s))/(2+len(s))
                    print('simple','%.3f %.4f'%(((p>.5)==y).mean(),-np.log2(np.where(y,p,1-p)).mean()))
            if save:
                for i,v in enumerate(ids):
                    out.append([v.r.page,v.r.locus,v.pid,v.r.hand,v.half,*v.t[:5],j+1,task,y[i],*[round(preds[k][i],5) if k in preds else '' for k in ['ref','up','left','upLeft','open','local+open']]])
    if save:
        with (folder/'forecasts.csv').open('w',encoding='utf8',newline='') as f:
            wr=csv.writer(f);wr.writerow(['page','locus','paragraph','hand','held_out_half','w1','w2','w3','w4','w5','target_position','task','actual','p_reference','p_above','p_left','p_above_left','p_opening_pair','p_left_pair'])
            wr.writerows(out)
if __name__=='__main__':
    analyze(rows(),save=True)
    print('joined')
    analyze(rows(merge=True),merge=True)
