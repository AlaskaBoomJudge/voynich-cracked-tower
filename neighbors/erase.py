"""How much information about a drawing is carried by the removable marks?"""
from restore import *
import locate
original=locate.design
def newdesign(e,k):
    if k=='position':
        yield from original(e,'P');return
    if k=='word':
        yield from original(e,'ESCW');return
    a,b=e.a,e.b
    if k=='size':
        yield 'leftsize',min(len(units(a)),7)
        yield 'rightsize',min(len(units(b)),7)
        return
    if k=='marks':
        for side,x in [('left',a),('right',b)]:
            v=separate(x)
            for j in range(1,5):yield side,j,v[j]
        return
    if k=='p_right':b=norm(b)
    elif k=='p_left':a=norm(a)
    elif k=='s_left':a=separate(a)[0]
    elif k=='s_right':b=separate(b)[0]
    elif k=='p_both':a,b=norm(a),norm(b)
    elif k=='s_both':a,b=separate(a)[0],separate(b)[0]
    elif k=='s_position':
        yield from original(e,'P')
        a,b=separate(a)[0],separate(b)[0]
    elif k=='w_position':
        yield from original(e,'P')
    elif k!='raw':raise ValueError(k)
    # Same design regardless of spelling level. No explicit prefix-recognition feature.
    A,B=units(a),units(b)
    yield 'end',A[-1]
    yield 'start',B[0]
    yield 'both',A[-1],B[0]
    yield 'left2',A[-2:]
    yield 'right2',B[:2]
    yield 'leftsize',min(len(A),7)
    yield 'rightsize',min(len(B),7)
    yield 'leftstart',A[0]
    yield 'rightend',B[-1]
def score(ds,k):
    out=[]
    for h in (0,1):
        train=[g for g in ds if g[0].half!=h];test=[g for g in ds if g[0].half==h]
        preds=locate.fit(train,test,k)
        for g,pr in zip(test,preds):
            truth=next(i for i,e in enumerate(g) if e.tag=='gap');p=pr[truth]
            credit=(1/sum(abs(pr-p)<1e-9) if p>=pr.max()-1e-9 else 0)
            out.append([g[0].page,g[0].locus,k,meta[g[0].page]['sheet'],credit,math.log2(p*len(g))])
    return out
def check(code='ZL',join=False,wr=None):
    ds=list(locate.candidates(code,join));print(code,join,len(ds))
    modes=('raw','size','position','word','marks','p_left','p_right','p_both','s_left','s_right','s_both','w_position','s_position')
    if code!='ZL' or join:modes=('raw','p_right','p_both','s_both','w_position','s_position')
    for k in modes:
        out=score(ds,k)
        if wr:wr.writerows(out)
        a=np.array([r[-2:] for r in out]);ids=np.array([repr(r[-3]) for r in out])
        if k=='raw':raw=a.copy()
        V=np.array([[sum(ids==x),*(raw[ids==x]-a[ids==x]).sum(0)] for x in sorted(set(ids))])
        ix=np.random.default_rng(234).integers(0,len(V),(5000,len(V)))
        z=V[ix].sum(1);ci=np.quantile(z[:,2]/z[:,0],[.025,.975])
        print('%-11s top1 %.3f bits %.3f deficit vs raw %.3f [%.3f %.3f]'%(k,*a.mean(0),(raw-a).mean(0)[1],*ci))
if __name__=='__main__':
    locate.design=newdesign
    with (root/'erased.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['page','locus','model','sheet','accuracy_credit','bits_over_uniform'])
        check(wr=w)
    check(join=True);check('IT');check('RF')
