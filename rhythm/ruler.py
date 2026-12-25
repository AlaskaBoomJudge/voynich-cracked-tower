"""Measure early sweep at two resolutions. Positions increase to the left."""
from collect import *
def track(samples):
    raw=samples.astype('f')
    light=np.percentile(raw,88,axis=(1,2))
    dark=np.percentile(raw[:,10:32,12:50],5,axis=(1,2))
    v=(light[:,None,None]-raw)/np.maximum(40,light-dark)[:,None,None]
    n=len(raw);ix=np.arange(n);X=np.arange(80)[None,:]
    x=np.full(n,40.);vel=np.zeros(n)
    path=[];width=[];peaks=[];bads=[]
    for k in range(2,22):
        pred=np.clip(x+vel,7,73)
        strip=v[:,28+k,:]
        # Pick a dark ridge and take the center of its contiguous ink run.
        pick=(np.minimum(strip,1.1)-.036*(X-pred[:,None])**2).argmax(1)
        mx=strip[ix,pick];w=np.zeros(n);sx=w.copy();nc=w.copy()
        for step in [1,-1]:
            on=np.ones(n,bool)
            for d in range(0 if step==1 else 1,8):
                j=np.clip(pick+d*step,0,79)
                a=strip[ix,j];on&=a>=.26
                weight=on*np.clip(a-.12,0,1.2)
                w+=weight;sx+=weight*j;nc+=on
        center=np.where(w>0,sx/np.maximum(.001,w),pred)
        fail=(w==0)|(abs(center-pred)>3.6)|(nc>11)
        bads.append(fail);width.append(nc/2);peaks.append(mx)
        vel=np.clip(.5*vel+.5*(center-x),-1.8,.65)
        x=center;path.append((40-x)/2)
    y=np.array(path).T;thick=np.array(width).T;bad=np.array(bads).T;peak=np.array(peaks).T
    def pos(k):return y[:,2*k-3:2*k].mean(1)
    def ok(k):return (~bad[:,:2*k].any(1))&(abs(y[:,0])<=1.85)&(thick[:,:2*k].mean(1)>=.72)
    result=dict(sweep=pos(8)-pos(2),first=pos(5)-pos(2),late=pos(8)-pos(5),bend=pos(8)-2*pos(5)+pos(2),
        short=pos(6)-pos(2),far=pos(10)-pos(2),width_ink=thick[:,:16].mean(1),peak=peak[:,:16].mean(1),
        pen=(peak[:,:16].mean(1)*(light-dark)),contrast=light-dark,ok=ok(8),ok6=ok(6),ok10=ok(10),
        clean=ok(8)&(thick[:,:16].max(1)<=4.5)&(peak[:,:16].min(1)>.38)&(abs(y[:,0])<1.35))
    for k in range(1,11):result['x'+str(k)]=y[:,2*k-2]
    return {k:(a.astype(int) if a.dtype==bool else a.round(4)) for k,a in result.items()}
def run():
    s=rows('locations')
    with np.load(folder/'patches.npz') as data:
        for size,pre in [('small',''),('large','hi_')]:
            u=track(data[size])
            for i,a in enumerate(s):
                a.update({pre+k:v[i] for k,v in u.items()})
    for a in s:
        a['use']=int(float(a['score'])>=.66 and a['ok'])
        a['strict']=int(float(a['score'])>=.72 and a['clean'])
        a['main']=int(a['use'] and a['page'] not in ('f103r','f116r'))
    put('strokes',s)
    for hand,g in by(s,'hand').items():
        m=[a for a in g if a['main']]
        overlap=[a for a in m if a['hi_ok']]
        print(hand,len(g),len(m),sum(r['strict'] for r in m),len(overlap),len(by(m,'page')),len(by(m,'sheet')))
        if not m:continue
        for key in ('sweep','bend','width_ink'):
            print(key,np.quantile([r[key] for r in m],[.05,.25,.5,.75,.95]).round(2),round(np.corrcoef([[a[k] for a in overlap] for k in [key,'hi_'+key]])[0,1],3) if len(overlap)>10 else '')
if __name__=='__main__':run()
