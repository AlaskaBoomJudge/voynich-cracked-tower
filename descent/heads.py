"""Locate letter heads in the existing 1,400-pixel Yale scans. No lower readings used."""
from locate import *
from scipy import ndimage as ndi
from scipy.signal import fftconvolve
from functools import lru_cache
def blur(a,z):return ndi.gaussian_filter(a,float(z))
def image(p):
    with Image.open(scans/(p+'.jpg')) as im:
        v=np.asarray(im.convert('L'),dtype='f')
    return np.maximum(ndi.uniform_filter(v,31)-v-3,0.)
def path(k):
    # coordinates in scan pixels, relative to the lower-right of the loop or triangle
    if k=='q':
        return [[(-10,-1),(-7,-4),(-2,-8),(0,-8),(0,4)],[(-10,-1),(-7,0),(0,0),(5,0)]]
    if k=='y':
        return [[(-2,-1),(-5,0),(-8,-1),(-9,-4),(-7,-7),(-4,-8),(-1,-6),(0,-3),(0,1),(-1,4)]]
    if k=='l':
        return [[(1,1),(-3,-1),(-5,-4),(-4,-8),(-1,-10),(2,-10),(2,-7),(-3,0),(-6,3)]]
@lru_cache(None)
def template(k,size,skew):
    # Kernel images are line models, never copies of manuscript pixels.
    rr=20
    g=np.zeros((2*rr+1,)*2,'f')
    for curve in path(k):
        for (x,y),(x1,y1) in zip(curve,curve[1:]):
            u=np.linspace(x,x1,50);v=np.linspace(y,y1,50)
            g[np.rint(v*size+rr).astype(int),np.rint((u+skew*v)*size+rr).astype(int)]=1
    z=blur(g,.87);mask=ndi.maximum_filter(g,7)
    yy,xx=np.mgrid[-rr:rr+1,-rr:rr+1]
    mask[yy>4*size]=0
    z*=mask;z-=mask*z.sum()/mask.sum()
    return z/np.linalg.norm(z),mask
def detect(ink,kind,x,y,sz,ht):
    xi,yi=round(x),round(y)
    rad=42
    if xi<rad or yi<rad or xi+rad>=ink.shape[1] or yi+rad>=ink.shape[0]:return
    data=ink[yi-rad:yi+rad+1,xi-rad:xi+rad+1]
    z=blur(data,.55)
    # baseline near box center. Diagonal page slopes can shift the center by 10-15 px.
    yp,xp=np.mgrid[-22:23,-22:23]
    sx=np.clip(sz/80,.88,1.20)
    penalty=.043*((xp/11)**2+(yp/8.5)**2)
    best=(-1e9,)
    for size in (.80,1.0,1.24):
        a=round(sx*size,1)
        for skew in (0.,-.18):
            kernel,m=template(kind,a,skew)
            f=fftconvolve(z,kernel[::-1,::-1],mode='valid')
            sums=fftconvolve(z,m[::-1,::-1],mode='valid')
            squares=fftconvolve(z*z,m[::-1,::-1],mode='valid')
            ncc=f/np.sqrt(np.maximum(squares-sums**2/m.sum(),0)+1600.)
            score=ncc-penalty
            j,i=np.unravel_index(score.argmax(),score.shape)
            if score[j,i]>best[0]:
                best=(float(score[j,i]),float(ncc[j,i]),a,skew,xi+i-22,yi+j-22)
    return best
def selection():
    boxes={v['id']:v for v in read('boxes.csv')}
    wd={v['id']:v for v in read('words.csv')}
    vals=defaultdict(list)
    for link in read('links.csv'):
        k=link['letter'];s=link['side']
        if (s,k) not in [('start','q'),('end','y'),('end','l'),('start','y')]:continue
        i=link['upper']
        if i not in boxes:continue
        vals[i,s,k].append(link)
    for (i,s,k),ls in vals.items():
        b=boxes[i];a=wd[i];w=float(b['width']);x=float(b['left'])+.13*w if s=='start' else float(b['right'])-.065*w
        if k=='l':x-=.025*w
        y=float(b['center'])
        # When there's an ascender in the word its center is higher than the baseline.
        if re.search('[tkpf]',a['text']):y+=.11*float(b['height'])
        elif k=='l':y+=.07*float(b['height'])
        else:y-=.08*float(b['height'])
        v=min(ls,key=lambda l:abs(float(l['dist'])))
        yield dict(id=i,side=s,kind=k,page=b['page'],hand=a['hand'],width=w,height=float(b['height']),
                   ax=round(x,2),ay=round(y,2),near=max(int(l['near']) for l in ls),dist=v['dist'])
def run(test=False):
    pages=defaultdict(list)
    for a in selection():
        p=a['page']
        if test and p not in ['f77r','f76v','f77v','f105v','f103v','f104v','f108v','f43v','f90r','f2v','f112r','f113v']:continue
        pages[p].append(a)
    out=[]
    for c,(p,ls) in enumerate(pages.items()):
        ink=image(p)
        for a in ls:
            if not int(a['near']) and abs(float(a['dist']))>.4:continue
            fit=detect(ink,a['kind'],a['ax'],a['ay'],a['width'],a['height'])
            if fit is None:continue
            score,shape,scale,skew,x,y=fit
            out.append(dict(**a,score=round(score,4),shape=round(shape,4),sz=scale,skew=skew,x=x,y=y))
        if c%20==0:print(c,p,len(out),flush=True)
    write(('pilot' if test else 'heads')+'.csv',out)
    print('Found',len(out),flush=True)
    for k in 'qyl':
        sub=[a for a in out if a['kind']==k and int(a['near'])]
        print(k,len(sub),np.quantile([a['shape'] for a in sub],[0,.1,.25,.5,.75,.9]))
if __name__=='__main__':run('--pilot' in sys.argv)
