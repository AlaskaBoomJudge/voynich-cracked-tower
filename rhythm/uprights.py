"""Remeasure the vertical strokes on the larger scans without using the fitted tilt."""
from slant import *
from matched import contrast
def collect():
    loc=load('posts')
    photos={r['page']:r['file'] for r in rows('scans')}
    crops=[];items=[]
    for p,g in by(loc,'page').items():
        f=work/photos[p]
        if 'beinecke_half' in str(f):continue
        with Image.open(f) as im:gray=np.array(im.convert('L'))
        for a in g:
            crops.append(patch(gray,a['ux'],a['uy'],gray.shape[1]/1400))
            items.append(a)
    np.savez_compressed(folder/'post_patches.npz',gray=np.array(crops))
    return items
def estimate(g,raw):
    # Horizontal profile at depths one and eight above the body. Search each band independently.
    y0=np.percentile(raw,90,axis=(1,2))
    ink=np.maximum(y0[:,None,None]-raw,0.)
    measurements=[]
    for r in (26,12):
        z=ink[:,r-2:r+3,:].mean(axis=1)
        z=nd.gaussian_filter1d(z,.9,axis=1)
        # Peaks must be visually separated by a local minimum.
        mx=(nd.maximum_filter1d(z,7,axis=1)==z)&(z>=12)
        offsets=np.arange(80)-40
        for idx,a in enumerate(g):
            col=offsets[mx[idx]&(abs(offsets)<=21)]
            candidates=[]
            for x1,x2 in itertools.combinations(col,2):
                if x2-x1<8 or x2-x1>29 or abs((x1+x2)/2)>(7 if r==26 else 11):continue
                u=z[idx];p=min(u[40+x1],u[40+x2])
                valley=np.min(u[40+x1:41+x2])
                if p<18 or valley>.68*p:continue
                score=(p-valley)+.15*(u[40+x1]+u[40+x2])
                candidates.append((score,x1,x2))
            if not candidates:continue
            _,x1,x2=max(candidates)
            def center(x):
                t=np.arange(x-3,x+4)
                return (u[t+40]@t)/sum(u[t+40])/2
            a['l'+str(r)]=center(x1);a['r'+str(r)]=center(x2)
    for a in g:
        if not ('l12' in a and 'l26' in a):continue
        left=a['l12']-a['l26'];right=a['r12']-a['r26']
        if abs(left-right)>2 or max(abs(left),abs(right))>5:continue
        a['original']=a['sweep']
        a['sweep']=(left+right)*3/7
        measurements.append(a)
    put('remeasured',measurements)
    return measurements
def compare():
    loc=collect()
    with np.load(folder/'post_patches.npz') as v:
        real=estimate(loc,v['gray'])
    print('traceable',len(real),len(loc),np.corrcoef(arr(real,'original'),arr(real,'sweep'))[0,1])
    out=[];cs=[]
    for c in ('different','kk','tt','other'):
        t=analyze('direct','sweep',c,sample=real);out+=summary(t)
        if c=='different':cs+=contrast(t)
    put('direct',out)
    t=[r for r in rows('control_pages') if r['condition']=='different' and r['mode']=='posts']
    put('post_contrasts',[dict(mode='posts',**r) for r in contrast(t)]+[dict(mode='direct',**r) for r in cs])
if __name__=='__main__':compare()
