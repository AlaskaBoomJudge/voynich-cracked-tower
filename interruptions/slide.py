"""Keep the observed spacing of interruptions and slide the pattern by whole words."""
from multiple import *
original=locate.design
def features(e,k):
    if 'L' in k:
        yield 'leftsize',min(len(units(e.a)),7)
        yield 'rightsize',min(len(units(e.b)),7)
    for key in original(e,k):
        if 'X' in k and key[0].endswith('size'):continue
        yield key
def slide(g,v):
    y=np.where([e.tag=='gap' for e in g])[0]
    offsets=y-y[0];m=len(g)-offsets[-1]
    # Same distances, no wrapping around a line end.
    opt=np.arange(m)[:,None]+offsets
    assert np.array_equal(opt[y[0]],y) and m>=1
    if m==1:return 1,0,0,0
    z=np.log2(v[opt]).sum(1)
    tie=np.abs(z-z.max())<1e-8
    return m,1/m,float(tie[y[0]])/tie.sum(),z[y[0]]-z.max()-math.log2(np.mean(2**(z-z.max())))
def ci(x):
    a=np.array(list(x.values()))
    b=a[np.random.default_rng(164).integers(0,len(a),(10000,len(a)))].sum(1)
    return np.round(np.quantile(b[:,1:]/b[:,0,None],[.025,.975],axis=0).T,4)
def experiment(code='ZL',join=False,save=False):
    ro={}
    print('model; gaps, all, slide n, random, correct, avg gain in bits')
    for k in ('P','L','PL','ESC','ESCWX','ESCW','PESCW'):
        try:
            locate.design=features
            pred=predict(k,code,join)
        finally:locate.design=original
        s=np.array([slide(g,p) for g,p in pred]);z=np.array([calc(g,p) for g,p in pred])
        n=sum(s[:,0]>1)
        print(code,join,k,*np.round([z[:,2].sum(),z[:,4].sum(),n,s[:,1].sum(),s[:,2].sum(),s[:,3].sum()/n],3))
        ro[k]=np.c_[z[:,2],z[:,4],s[:,2],s[:,3]]
    for k,j in [('ESCW','PL'),('PESCW','PL'),('ESC','PL'),('PESCW','ESCW')]:
        for q in [0,2]:
            vs=defaultdict(lambda:np.zeros(3))
            for (g,p),u,t in zip(pred,ro[k]-ro[j],s):
                if q and t[0]==1:continue
                vs[meta[g[0].page]['sheet']]+=np.r_[1,u[q:q+2]]
            a=np.sum(list(vs.values()),0)
            print(k,'minus',j,'slide' if q else 'free','sheets',len(vs),'per line',np.round(a[1:]/a[0],4),'95% by sheet',ci(vs).tolist())
    if save:
        with (out/'slide.csv').open('w',newline='') as f:
            w=csv.writer(f);w.writerow(['page','locus','choices','chance']+[k+'_'+name for k in ro for name in ('hits','exact','slide','bits')])
            for i,(g,_) in enumerate(pred):w.writerow([*g[0].line,*s[i,:2],*np.array([ro[k][i] for k in ro]).flatten().round(6)])
if __name__=='__main__':
    experiment(save=True)
    for code in ['IT','RF']:experiment(code)
    experiment(join=True)
