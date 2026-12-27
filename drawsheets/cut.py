"""Cut the plant out of a page photo. auto(page) gives ratio image, masks. Hand repairs are in fixes.json."""
import json,os
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
H=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(H)
SH=[s for s in json.load(open(R+'/oneline/sheets.json')) if s['g']=='A-plants' and s['k'][0] in 'ABCDEFG']
PAGES=[p for s in SH for p in s['pages']]
def load(p): return np.asarray(Image.open(f'{R}/data/raw/beinecke_half/{p}.jpg').convert('RGB'),np.float32)
def flat(a):
    """each channel over the skin color around it"""
    h,w,_=a.shape;s=a[::8,::8];lum=s.mean(2);ok=lum>105
    chroma=s.max(2)-s.min(2);med=np.median(s[ok],0)
    skin=ok&(np.abs(s/lum[...,None]-med/med.mean()).max(2)<.09)&(lum>.86*np.percentile(lum[ok],85))
    out=[]
    W=nd.gaussian_filter(skin.astype(np.float32),14)+1e-4
    for c in range(3):
        g=(nd.gaussian_filter(np.where(skin,s[...,c],0),14)+1e-4*np.median(s[...,c][skin]))/W
        out.append(np.asarray(Image.fromarray(g.astype(np.float32)).resize((w,h),Image.BILINEAR)))
    return np.clip(a/np.maximum(np.stack(out,2),40),0,1.3)
def masks(p):
    a=load(p);r=nd.gaussian_filter(flat(a),(.7,.7,0));lum=r.mean(2)
    # paint: far from skin and stronger than show-through; pen: thin dark
    paint=(r.min(2)<.62)
    bh=nd.grey_closing(lum,(11,11))-lum;pen=(bh>.10)&(lum<.86)
    return a,r,paint,pen
REG={}
for i,p in enumerate(PAGES):
    ox,oy=(i%8%4)*495,(i%8//4)*695
    for l in open(H+'/regions.txt'):
        q=l.split()
        if q[0]==p:
            v=np.array(list(map(float,q[2].split(',')))).reshape(-1,2);REG.setdefault(p,[]).append((q[1],((v-[ox,oy])/.35)))
NOGHOST=('f38v','f9v','f15r','f18v','f52r','f8v','f45r','f29r','f20v','f5v'[:0]) # real pale blue or gray paint
def region(p,t,shape):
    m=Image.new('L',shape[::-1]);d=ImageDraw.Draw(m)
    for k,v in REG.get(p,[]):
        if k==t:d.polygon([tuple(x) for x in v],fill=1)
    return np.asarray(m)>0
def cut(p):
    """ratio image, kept pixels (paint and pen of the plant), solid plant area, all marks"""
    a,r,paint,pen=masks(p);sh=pen.shape
    A,K,X=[region(p,t,sh) for t in 'AKX'];fg0=paint|pen;fg=fg0&A
    body=nd.binary_opening(paint&A,iterations=4)
    lab,n=nd.label(nd.binary_dilation(fg));sl=nd.find_objects(lab)
    if n==0:return a,r,fg&False,fg&False,fg0,paint,pen,fg&False
    area=np.bincount(lab.ravel(),fg.ravel(),n+1);bs=np.bincount(lab.ravel(),body.ravel(),n+1)
    box=np.array([[s[0].start,s[0].stop,s[1].start,s[1].stop] for s in sl]);hh=box[:,1]-box[:,0];ww=box[:,3]-box[:,2]
    # writing is looked for on the whole page, so a word cut by the region is still seen as writing
    l2,n2=nd.label(nd.binary_dilation(fg0));s2=nd.find_objects(l2)
    b2=np.array([[s[0].start,s[0].stop,s[1].start,s[1].stop] for s in s2]);h2=b2[:,1]-b2[:,0];w2=b2[:,3]-b2[:,2]
    ar2=np.bincount(l2.ravel(),fg0.ravel(),n2+1)[1:];bo2=np.bincount(l2.ravel(),nd.binary_opening(paint,iterations=4).ravel(),n2+1)[1:]
    cy=b2[:,:2].mean(1);cx=b2[:,2:].mean(1);t2=np.zeros(n2+1,bool)
    ix=np.where((h2<75)&(w2<190)&(bo2<150)&(ar2>25)&(h2>8))[0]
    for i in ix:t2[i+1]=((np.abs(cy[ix]-cy[i])<16)&(np.abs(cx[ix]-cx[i])<260)).sum()>=7
    text=np.bincount(lab.ravel(),(t2[l2]&fg).ravel(),n+1)[1:]>.5*area[1:]
    keep=np.zeros(n+1,bool);keep[1:]=((hh>110)|(ww>230)|(bs[1:]>600))&~text
    kk=fg0&K
    for _ in range(6):
        near=nd.binary_dilation((keep[lab]&fg)|kk,iterations=14)
        t=np.bincount(lab.ravel(),near.ravel(),n+1)[1:]>0
        new=t&~text&(area[1:]>12)&~keep[1:]
        if not new.any():break
        keep[1:]|=new
    k=((keep[lab]&fg)|kk)&~X
    # clean dust
    l3,n3=nd.label(nd.binary_dilation(k,iterations=3));c=np.bincount(l3.ravel(),k.ravel(),n3+1);k&=(c>60)[l3]
    pal=(r.min(2)<.84)&K&~X
    k|=nd.binary_opening(pal,iterations=2)
    # pale but truly colored paint touching the plant (show-through is grayish)
    tint=nd.binary_opening((r.max(2)-r.min(2)>.16)&(r.min(2)<.86)&A&~X&~paint,iterations=3)
    lt,nt=nd.label(tint);tt=np.bincount(lt.ravel(),nd.binary_dilation(k,iterations=6).ravel(),nt+1)>0;tt[0]=False;k|=tt[lt]
    # show-through and rubbed-off paint from other pages: pale, bluish gray
    q=nd.gaussian_filter(r,(2.5,2.5,0));ghost=(q[...,2]>=q[...,1]-.02)&(q[...,2]>q[...,0]+.02)&(q.mean(2)>.72)&(q.max(2)-q.min(2)<.17)
    ghost=ghost&~nd.binary_dilation(pen&(r.mean(2)<.72),iterations=1)&(p not in NOGHOST)
    k&=~ghost
    ST=region(p,'S',sh);k|=ST&fg0
    other=nd.binary_dilation(fg0&~k,iterations=3)
    f=nd.binary_closing(np.pad(k,12),iterations=5)[12:-12,12:-12]
    h=nd.binary_fill_holes(f)&~f
    # fill small and middle holes only; large ones are gaps between stalks unless they hold pale paint
    lh,nh=nd.label(h);ah=np.bincount(lh.ravel(),minlength=nh+1);md=np.r_[1,nd.mean(r.min(2),lh,np.arange(1,nh+1))] if nh else np.ones(1)
    okh=(ah<9000)|(md<.86);okh[0]=False
    solid=(k|(f&~(other&~k))|(okh[lh]&~other))&~(X&~k)
    solid=(solid&~ghost)|ST
    return a,r,k,solid,fg0,paint,pen,t2[l2]&fg0&~nd.binary_dilation(k,iterations=6)
def color(r,solid,k):
    al=np.clip(nd.gaussian_filter(nd.binary_dilation(solid|k,iterations=1).astype(np.float32),.8)*1.3,0,1)[...,None]
    v=np.clip(r/.94,0,1);return ((v*al+1-al)*255).astype(np.uint8)
def outline(r,solid,k,thr=.075,paint=None):
    """pen lines only: dark in every channel at once, thinner than about 11 px; one tone"""
    v=nd.gaussian_filter(r.max(2),.6);bh=nd.grey_closing(v,(11,11))-v
    hi=(bh>thr*1.9)&(v<.80);lo=(bh>thr)&(v<.90)
    m=nd.binary_dilation(solid|k,iterations=2)&nd.binary_propagation(hi,mask=lo)
    l,n=nd.label(m,np.ones((3,3)));c=np.bincount(l.ravel(),minlength=n+1);c[0]=0
    m=m&(c>18)[l]
    if paint is not None:
        # where paint hides the pen line, the edge of the shape is drawn thin instead
        b=nd.gaussian_filter((nd.binary_opening((solid&(r.min(2)<.88))|k,iterations=2)).astype(np.float32),1.5)>.5
        b=nd.binary_closing(np.pad(b,12),iterations=6)[12:-12,12:-12]
        lh,nh=nd.label(~b);ah=np.bincount(lh.ravel(),minlength=nh+1);b|=(ah<4000)[lh]&(lh>0)
        e=b&~nd.binary_erosion(b,iterations=2)&~nd.binary_dilation(m,iterations=7)
        l,n=nd.label(e,np.ones((3,3)));c=np.bincount(l.ravel(),minlength=n+1);c[0]=0;m|=e&(c>25)[l]
    return m
def draw(m): return ((1-np.clip(nd.gaussian_filter(m.astype(np.float32),.6)*1.2,0,1))*255).astype(np.uint8)
