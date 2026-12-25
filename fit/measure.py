"""Estimate landmarks in the lower word without loading any upper transcriptions or flags."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['MKL_NUM_THREADS']='1'
from pathlib import Path
from collections import defaultdict,Counter
import csv,hashlib,sys,math,re
import numpy as np
from scipy import ndimage as nd
from PIL import Image
base=Path(__file__).resolve().parent
last=base.parent/'descent'
scans=base.parent/'data/raw/beinecke_half'
def read(f,src=base):
    with (src/(f+'.csv')).open(encoding='utf8',newline='') as h:return list(csv.DictReader(h))
def save(f,rows):
    with (base/(f+'.csv')).open('w',encoding='utf8',newline='') as h:
        t=csv.DictWriter(h,fieldnames=rows[0].keys());t.writeheader();t.writerows(rows)
def hashid(v):return hashlib.sha256(v.encode()).hexdigest()
def norm(v):return round(float(v),3) if v is not None else ''
def make(y,x,s,shape,d,tilt):
    z=x+tilt*y
    if shape=='o':
        # An oval ranging from upright to right-leaning.
        off=np.hypot(z/d,y/s)-1
        return np.exp(-.5*(off*4.5/1.08)**2)
    if shape=='post':
        return np.exp(-.5*((np.abs(z)-d*.5)/1.05)**2)
    # q, anchor at the lower right corner of the triangular head.
    u=np.abs(z+5.);v=y+4
    a=np.abs(z);b=np.abs(y)
    diag=np.abs(y+.8*(z+10))/1.28
    e=np.minimum(np.hypot(a,np.maximum(0,-v-4)),np.hypot(b,np.maximum(0,-z-10)))
    e=np.minimum(e,np.hypot(diag,np.maximum(0.,u-5)))
    return np.exp(-.5*(e/1.12)**2)
def bank(k):
    if k=='post':bounds=(-11,4,-11,11);values=[(0,d,t) for d in range(5,14) for t in (-.13,.02,.17,.32)]
    if k=='o':bounds=(-7,7,-8,8);values=[(s,d,t) for s in (3.3,4.6,5.8) for d in (3.8,5.2,6.6) for t in (.08,.40)]
    if k=='q':bounds=(-10,5,-13,3);values=[(0,0,t) for t in (-.08,.1,.25)]
    y0,y1,x0,x1=bounds;y,x=np.mgrid[y0:y1+1,x0:x1+1]
    T=np.stack([make(y,x,s,k,d,t).ravel() for s,d,t in values],axis=0)
    T-=T.mean(1)[:,None];T/=np.linalg.norm(T,axis=1)[:,None]
    return bounds,np.array(values),np.array(T.T,order='C',dtype='f')
BANK={k:bank(k) for k in ['o','post','q']}
def corr(img,k,x,y,rx,ry):
    (y0,y1,x0,x1),v,T=BANK[k];x=round(x);y=round(y)
    patch=img[y-ry+y0:y+ry+y1+1,x-rx+x0:x+rx+x1+1]
    if patch.shape!=(2*ry+y1-y0+1,2*rx+x1-x0+1):return
    a=np.lib.stride_tricks.sliding_window_view(patch,(y1-y0+1,x1-x0+1))
    w=np.ascontiguousarray(a.reshape(-1,T.shape[0]))
    var=np.sum(w*w,1)-np.sum(w,1)**2/T.shape[0]
    r=(w@T)/np.sqrt(np.maximum(0,var)+2000)[:,None];idx=np.argmax(r,1)
    val=r[np.arange(len(idx)),idx].reshape(a.shape[:2])
    yy,xx=np.mgrid[y-ry:y+ry+1,x-rx:x+rx+1]
    return xx,yy,val,v[idx].reshape(*a.shape[:2],3)
def refine(pr,x,r=2.35):
    a=round(x);u=np.arange(a-3,a+4)
    if a<3 or a+3>=len(pr):return x
    wt=np.maximum(0,pr[u]-min(pr[u]))*np.exp(-.5*((u-x)/r)**2)
    return x if wt.sum()<.01 else float(wt@u/wt.sum())
def fit(img,b,t):
    qo=t.startswith('q');L,R,C,H,S=[float(b[k]) for k in ('left','right','center','height','width')]
    u=np.clip(S/77,.85,1.2)
    x=L+(31 if qo else 11)*u;y=C+(1 if qo or t[-1] in 'ymg' else 6)
    if L<19 or x+60>=img.shape[1] or y<38 or y+26>=img.shape[0]:return
    ox,oy,oa,ov=corr(img,'o',x,y,17 if qo else 14,17)
    mx,my,ma,mv=corr(img,'post',x+17*u,y,20,17)
    # Consider distinct peaks only. The o and posts must sit on the same row.
    oi=np.nonzero(oa==nd.maximum_filter(oa,(5,5)))
    mi=np.nonzero(ma==nd.maximum_filter(ma,(6,5)))
    A=oa[oi];B=ma[mi]
    dx=mx[mi][None,:]-ox[oi][:,None];dy=my[mi][None,:]-oy[oi][:,None]
    yg=(oy[oi]-y)[:,None];xg=(ox[oi]-x)[:,None]
    val=(A[:,None]+1.12*B[None,:]-.06*(yg/8.)**2-.05*(xg/(10 if qo else 7))**2
         -.045*((dx-17*u)/6.5)**2-.025*((dy+1)/3.0)**2)
    val[(dx<9)|(dx>31)|(np.abs(dy)>7)|(ox[oi][:,None]<L-3)]=-100
    if val.size==0 or val.max()<.45:return
    i,j=np.unravel_index(val.argmax(),val.shape)
    a=int(ox[oi][i]);c=int(oy[oi][i]);mx0=int(mx[mi][j]);my0=int(my[mi][j])
    _,d,r=mv[mi][j];ry,rx,sk=ov[oi][i]
    # Derive two independent local centers along the posts, separated vertically by nine pixels.
    def posts(z):
        pr=img[c+z-2:c+z+3].mean(0)
        return [refine(pr,mx0+(my0-c-z)*r+w*d/2,1.45) for w in [-1,1]]
    left,right=posts(0);l2,r2=posts(-9)
    m=(left+right)*.5;upper=(l2+r2)*.5
    pr=img[c-2:c+3].mean(0)
    oe=refine(pr,a+rx,1.65);os=refine(pr,a-rx,1.65);o=(oe+os)*.5
    qx=qy=qs=''
    if qo:
        q=corr(img,'q',a-18*u,c+3,12,7)
        if q is None:return
        X,Y,Q,V=q;z=Q-.05*((X-(a-18*u))/8)**2-.04*((Y-c-3)/5)**2
        ij=np.unravel_index(z.argmax(),z.shape);qx=int(X[ij]);qy=int(Y[ij]);qs=norm(Q[ij])
    return dict(ox=norm(o),oy=c,stem=norm(m),stem9=norm(upper),span=norm(m-o),open_space=norm(left-oe),
                feet=norm(right-left),lean=norm(upper-m),odiam=norm(oe-os),o_left=norm(os),o_right=norm(oe),
                qx=qx,qy=qy,qscore=qs,oscore=norm(A[i]),pscore=norm(B[j]),tilt=r,
                strength=norm(val[i,j]),py=my0,px=mx0,fit_width=d,fit_ox=a,fit_rx=rx)
def image(p):
    with Image.open(scans/(p+'.jpg')) as im:v=np.array(im.convert('L'),dtype='f')
    return nd.gaussian_filter(np.maximum(nd.uniform_filter(v,31)-v-3,0.),.58)
def main(pilot):
    wa={r['id']:r for r in read('words',last)}
    pages=defaultdict(list)
    for b in read('boxes',last):
        w=wa[b['id']];t=w['text']
        if re.match('^q?o[kt]',t):pages[b['page']].append((b,w))
    out=[]
    for j,(p,items) in enumerate(pages.items()):
        if pilot and p not in ['f1r','f6r','f7r','f31v','f75r','f76v','f84v','f42r','f103v','f104v','f115v','f58r','f41r','f48r']:continue
        im=image(p)
        for b,w in items:
            v=fit(im,b,w['text'])
            if v is None:continue
            out.append(dict(**b,**{n:w[n] for n in ('hand','sheet','role','text')},**v))
        if j%40==0:print(j,len(out),flush=True)
    print('Eligible',len(out),Counter(r['hand'] for r in out))
    for f in ('oscore','pscore','span','feet','open_space','lean','qscore'):
        print(f,np.quantile([a[f] for a in out if a[f]!=''],[.05,.2,.5,.8,.95]))
    save('pilot' if pilot else 'lower',out)
if __name__=='__main__':main('--pilot' in sys.argv)
