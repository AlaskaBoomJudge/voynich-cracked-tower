"""Find the scale and translation of the existing text coordinates in each 1400-pixel Yale scan.
All image arrays are transient. No source photograph or previous annotation is changed.
"""
from pathlib import Path
import json,csv,gzip,sys,re
from collections import Counter,defaultdict
import numpy as np
from scipy.ndimage import uniform_filter, gaussian_filter, map_coordinates
from scipy.fft import rfft2, irfft2
from scipy.optimize import minimize
from PIL import Image
here=Path(__file__).resolve().parent
work=here.parent
raw=work/'data/raw'
scans=raw/'beinecke_half'
coords=json.loads(gzip.decompress((work/'interruptions/boxes.json.gz').read_bytes()))
def readcsv(path):
    with path.open(encoding='utf8',newline='') as f:return list(csv.DictReader(f))
def writecsv(fn,rows):
    with (here/fn).open('w',encoding='utf8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def panel(p):
    with Image.open(scans/(p+'.jpg')) as im:lum=np.asarray(im.convert('L'),dtype=np.float32)
    bg=uniform_filter(lum,31)
    ink=np.clip((bg-lum-12)/50,0,1)
    return ink
def geometry(p):
    table=coords[p]
    # Favor the center of a word box over the tops of ascenders and bottoms of tails.
    x,y,w,h=np.array([a[1:] for a in table if a[3]>=8 and a[4]>=6],float).T
    x=x+.5*w;y=y+.5*h
    return x,y,w,h
def heat(p):
    ink=panel(p);k=4
    H,W=ink.shape
    z=ink[:H//k*k,:W//k*k].reshape(H//k,k,W//k,k).mean((1,3))
    z=gaussian_filter(z,.62)-gaussian_filter(z,3.1)
    x,y,w,h=geometry(p)
    x0,y0=np.median(x),np.median(y)
    # Downsampled cross correlation, testing isotropic scale at increments of one percent.
    wid,hei=z.shape[1],z.shape[0]
    spec=rfft2(z)
    best=(-np.inf,)
    for scale in np.arange(1.40,2.05,.015):
        b=np.zeros((hei,wid),np.float32)
        step=scale/k
        u=(x-x0)*step;v=(y-y0)*step
        for f in np.linspace(-.41,.41,9):
            np.add.at(b,(np.rint(v).astype(int)%hei,np.rint(u+f*w*step).astype(int)%wid),np.clip(w,12,75))
        q=irfft2(spec*rfft2(b).conj(),s=z.shape)
        # Keep all but the most extreme center points inside the photograph.
        cx,cy=np.arange(wid),np.arange(hei)
        validx=((cx+np.percentile(u,1))>=-2)&((cx+np.percentile(u,99))<wid+2)
        validy=((cy+np.percentile(v,1))>=-2)&((cy+np.percentile(v,99))<hei+2)
        if not validx.any() or not validy.any():continue
        q[:,~validx]=-1e9;q[~validy,:]=-1e9
        j,i=np.unravel_index(q.argmax(),q.shape)
        if q[j,i]>best[0]:best=(q[j,i],scale,i*k+1.5,j*k+1.5)
    if len(best)==1:raise ValueError(p)
    score,scale,i,j=best
    # Small independent horizontal and vertical scale corrections.
    def value(A):
        a,b,c,d=A
        u=(x-x0)*c+a;v=(y-y0)*d+b
        X=u[:,None]+np.linspace(-.41,.41,11)[None,:]*w[:,None]*c
        Y=np.broadcast_to(v[:,None],X.shape)
        return -np.average(map_coordinates(z,[(Y-1.5)/4,(X-1.5)/4],order=1).mean(axis=1),weights=np.clip(w,12,75))
    fit=minimize(value,[i,j,scale,scale],method='Powell',bounds=[(i-8,i+8),(j-8,j+8),(scale-.025,scale+.025),(scale-.025,scale+.025)],options={'maxiter':8})
    a,b,c,d=fit.x
    return dict(page=p,N=len(x),x0=round(a-c*x0,3),y0=round(b-d*y0,3),sx=round(c,5),sy=round(d,5),score=round(float(-fit.fun),5))
if __name__=='__main__':
    pages=sys.argv[1:] or sorted(set(coords)&{p.stem for p in scans.glob('*.jpg')})
    out=[]
    for p in pages:
        v=heat(p);out.append(v)
        if len(sys.argv)>1 or len(out)%25==0:print(len(out),v,flush=True)
    if len(sys.argv)==1:writecsv('maps.csv',out)
