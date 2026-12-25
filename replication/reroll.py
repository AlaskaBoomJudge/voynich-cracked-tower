"""Preserve a separate inventory on every literal line. Test ABAB conditioned on that information."""
from lineorder import *
def panel(code,join=False,draws=4999):
    print(code,'join',join)
    records0=records(code);ps=paragraphs(records0)
    gs=[list(lineset(code,H,join,'all')) for H in (HEADS[:2],HEADS[2:])]
    fits={};idx={}
    for f,g in enumerate(gs):
        for half in (0,1):
            train=[v for h,s,v,r,rows in g if h!=half]
            for k in (8,10):fits[f,half,k]=fit(train,k)
        for h,s,v,r,rows in g:
            idx[f,loc(r)]=(v,rows)
    rng=np.random.default_rng(229)
    stat=np.zeros((3,draws+1,3))
    fixed=0;eligible=0
    for p in ps:
        for r in p:
            ts=r.words(not join)
            initial=np.array([HEADS.index(h) if ok(w) and (h:=parse(w)[1]) in HEADS else -3 for w in ts])
            family=initial//2
            ix=[i for i in range(len(ts)-3) if tuple(family[i:i+4]) in ((0,1,0,1),(1,0,1,0))]
            if not ix:continue
            eligible+=len(ix)
            for i in ix:
                if all((f,loc(r)) not in idx or sum(family==f)==2 for f in (0,1)):fixed+=1
            for k,mode in enumerate((0,8,10)):
                sims=np.tile(initial,(draws+1,1))
                for f in (0,1):
                    if (f,loc(r)) not in idx:continue
                    V,rows=idx[f,loc(r)];pos=[i for i,a in rows]
                    A=orders(len(pos),int(sum(initial[pos]%2)))
                    weights=np.ones(len(A)) if not mode else np.exp(V[:,:mode]@fits[f,fold[r.page],mode])
                    samples=rng.choice(len(A),draws,p=weights/weights.sum())
                    sims[1:,pos]=2*f+A[samples]
                for i in ix:
                    t=sims[:,i:i+4];x=t[:,0]==t[:,2];y=t[:,1]==t[:,3]
                    stat[k,:,0]+=x&y
                    stat[k,:,1]+=x if family[i]==0 else y
                    stat[k,:,2]+=y if family[i]==0 else x
    print('alternating families windows',eligible,'guaranteed fixed by counts',fixed)
    for k,tag in enumerate(['uniform','position','position+repeat']):
        print(tag,'ABAB, repeated tall, repeated bench')
        for z in stat[k].T:
            print('actual %d mean %.1f 95%% %.0f %.0f p+ %.4f'%(z[0],z[1:].mean(),*np.quantile(z[1:],[.025,.975]),np.mean(z>=z[0])))
def loo(code,H):
    ds=list(lineset(code,H))
    print(code,H,'pooled coefficients and both half estimates')
    for sub in ('both',0,1):
        print(sub,fit([x for h,s,x,r,w in ds if sub=='both' or h==sub],10).round(3))
    vals=[]
    for sheet in sorted({s for h,s,x,r,w in ds}):
        train=[x for h,s,x,r,w in ds if s!=sheet]
        test=[x for h,s,x,r,w in ds if s==sheet]
        coeff=[fit(train,k) for k in (8,10)]
        losses=[sum(math.log2(np.exp(x[:,:len(w)]@w).sum()) for x in test) for w in coeff]
        vals.append([len(test),losses[0]-losses[1]])
    V=np.array(vals);rng=np.random.default_rng(239)
    boot=V[rng.integers(0,len(V),(9999,len(V)))].sum(1)
    print('LOSO extra gain per mixed line %.5f %.5f %.5f, positive sheets %d/%d'%(V[:,1].sum()/V[:,0].sum(),*np.quantile(boot[:,1]/boot[:,0],[.025,.975]),sum(V[:,1]>0),len(V)))
if __name__=='__main__':
    for c in sources:panel(c)
    panel('ZL',True)
    for H in (HEADS[:2],HEADS[2:]):loo('ZL',H)
