"""Which parts of the surrounding text predict a choice of prefix?"""
from peel import *
from wheel import code,labels
def rows_for(family):
    for p in ps:
        for i,(r,s) in enumerate(zip(p,p[1:])):
            u,w=token(r),token(s)
            if not u or not w:continue
            b=strip(w,'bench')
            if family=='qo':
                if not w.startswith(('o','qo')):continue
                base=strip(w,'q');y=int(w[0]=='q')
            elif family=='bench':
                if not b.startswith(('ch','sh')):continue
                base=b;y=int(b!=w)
            elif family=='d/y':
                if not b.startswith(('ch','sh')) or w==b or w[0] not in 'dy':continue
                base=b;y=int(w[0]=='d')
            elif family=='da/sa':
                if not w.startswith(('da','sa')):continue
                base=w[1:];y=int(w[0]=='d')
            prev=labels[code(units(u)[0])]
            traits={'metadata':{str(group(p)):1,'h'+str(s.hand):1,'s'+str(s.section):1},
                'above':{prev:1,'h'+str(s.hand)+prev:1},
                'base':{str(units(base)[:2]):1,'full'+base:1,'last'+base[-1]:1,'len'+str(len(units(base))):1},
                'upper end':{token(r,-1)[-1:]:1,'word'+token(r,-1):1},
                'word two':{token(s,1)[:1]:1,'word'+token(s,1):1},
                'position':{'pos'+str(min(i,5)):1,'len'+str(min(len(s.tokens)//2,7)):1,'last'+str(i==len(p)-2):1},
                'body':Counter(g for w2 in s.tokens[2:] if ok(w2) for g in units(w2))}
            for key in traits['body']:traits['body'][key]/=max(1,len(s.tokens)-2)**.5
            yield split(p),sheet(p),prev,y,traits
def design(data,names):
    rows=[{(k,g):v for k in names for g,v in z[k].items()} for *_,z in data]
    cols={k:i for i,(k,c) in enumerate((k,c) for k,c in Counter(k for row in rows for k in row).items() if c>=4)}
    x=np.zeros((len(rows),len(cols)+1));x[:,0]=1
    for i,r in enumerate(rows):
        for k,v in r.items():
            if k in cols:x[i,cols[k]+1]=v
    return x
def predict(x,y,ix):
    X=x[~ix];Y=y[~ix]
    penalty=np.eye(X.shape[1])*2;penalty[0,0]=.01
    coef=np.zeros(X.shape[1])
    for _ in range(12):
        prob=1/(1+np.exp(-X@coef))
        h=(X.T*(prob*(1-prob)))@X+penalty
        d=np.linalg.solve(h,X.T@(Y-prob)-penalty@coef)
        coef+=d
        if abs(d).max()<1e-8:break
    return 1/(1+np.exp(-x[ix]@coef))
def run():
    for family in ['qo','bench','d/y','da/sa']:
        data=list(rows_for(family));y=np.array([r[3] for r in data]);fold_id=np.array([r[0] for r in data])
        print(family,len(data),'choice 1 total',sum(y))
        base=['metadata']; full=base+['above','base']
        options=[base,base+['above'],base+['base'],full]+[full+[k] for k in ['upper end','word two','position','body']]
        for keys in options:
            x=design(data,keys); probs=np.zeros(len(y))
            for f in (0,1):
                test=fold_id==f
                active=np.count_nonzero(x[~test],axis=0)>=4
                probs[test]=predict(x[:,active],y,test)
            loss=-np.log2(np.where(y,probs,1-probs))
            if keys==base:bl=loss
            if keys==full:ref=loss
            delta=bl-loss if len(keys)<=3 else ref-loss
            print(' + '.join(keys),'accuracy %.3f log loss %.4f gain %.4f by fold %.4f %.4f'%(((probs>.5)==y).mean(),loss.mean(),delta.mean(),*(delta[fold_id==i].mean() for i in (0,1))))
if __name__=='__main__':run()
