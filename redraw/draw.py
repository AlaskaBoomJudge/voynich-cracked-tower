"""Redraw a plant as center lines of one thickness, or as a filled shape. Same settings for every page; chosen on other pages than the ones in the decks."""
import os,sys
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(os.path.dirname(H),'drawsheets'))
import cut as C
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
HT=900;TH=3.0;S_TWIG=22
SET=dict(hi=.42,lo=.24,paintup=1.5,streak=3.,join=24,spur=14,piece=22,loop=60)
E8=np.ones((3,3));NB=[(-1,0),(-1,1),(0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1)]
def thin(m):
    m=np.pad(m,1)
    while 1:
        ch=False
        for st in(0,1):
            P=[np.roll(m,(-a,-b),(0,1)) for a,b in NB];n=sum(p.astype(np.int8) for p in P)
            t=sum((~P[i]&P[(i+1)%8]).astype(np.int8) for i in range(8))
            N,E,S,W=P[0],P[2],P[4],P[6]
            c=~(N&E&S)&~(E&S&W) if st==0 else ~(N&E&W)&~(N&S&W)
            d=m&(n>=2)&(n<=6)&(t==1)&c
            if d.any():m=m&~d;ch=True
        if not ch:return m[1:-1,1:-1]
def ends(s): return s&(nd.convolve(s.astype(np.int8),E8.astype(np.int8),mode='constant')==2)
def forks(s):
    P=[np.roll(np.pad(s,1),(-a,-b),(0,1))[1:-1,1:-1] for a,b in NB];return s&(sum((~P[i]&P[(i+1)%8]).astype(np.int8) for i in range(8))>2)
def prune(s,L):
    """drop side twigs shorter than L that hang on a longer line"""
    j=nd.binary_dilation(forks(s),E8)&s
    l,k=nd.label(s&~j,E8);c=np.bincount(l.ravel(),minlength=k+1);e=np.bincount(l.ravel(),ends(s).ravel(),k+1)
    t=np.bincount(l.ravel(),nd.binary_dilation(j,E8).ravel(),k+1)
    return thin(s&~((c<L)&(e>0)&(t>0)&(np.arange(k+1)>0))[l])
def join(s,G):
    """a line end goes on to the nearest other line lying ahead of it"""
    b_,k=nd.label(s&~nd.binary_dilation(forks(s),E8),E8);bl=np.bincount(b_.ravel(),minlength=k+1);bl[0]=0   # twigs do not go on, only real lines
    l,_=nd.label(s,E8);im=Image.fromarray(s.astype(np.uint8));d=ImageDraw.Draw(im);h,w=s.shape
    for y,x in np.argwhere(ends(s)):
        if bl[b_[y,x]]<S_TWIG:continue
        y0,x0=max(y-G,0),max(x-G,0);q=l[y0:y+G+1,x0:x+G+1];me=np.argwhere(q==l[y,x])+[y0,x0];o=np.argwhere((q>0)&(q!=l[y,x]))+[y0,x0]
        if len(o)==0:continue
        r=np.hypot(*(me-[y,x]).T);b=me[(r>3)&(r<9)]
        if len(b)==0:continue
        u=np.array([y,x])-b.mean(0);u=u/(np.hypot(*u)+1e-6);v=o-[y,x];D=np.hypot(*v.T);cs=v@u/D
        ok=(D<=G)&(cs>np.where(D<6,.6,.8))
        if ok.any():
            i=np.argmin(np.where(ok,D,1e9));d.line((int(x),int(y),int(o[i][1]),int(o[i][0])),fill=1)
    return thin(np.asarray(im)>0)
def ridge(r):
    v=-np.log(np.clip(nd.gaussian_filter(r.max(2),.8),.05,1.3));return v-nd.grey_opening(v,(11,11))
def level(x):
    """the page's own ink: middle strength of its line tops, found without any fixed darkness"""
    t=np.percentile(x,97)
    for _ in range(40):t=np.median(x[x>.5*t])
    return t
def lines(p,S=SET):
    """native-size center lines, solid shape, box"""
    a,r,k,solid,fg0,paint,pen,text=C.cut(p)
    if not k.any():return None
    area=nd.binary_dilation(solid|k,iterations=3);bh=ridge(r)
    pb=nd.gaussian_filter((nd.binary_opening((solid&(r.min(2)<.88)),iterations=2)).astype(np.float32),2)>.5
    pb=nd.binary_closing(np.pad(pb,12),iterations=6)[12:-12,12:-12]
    lh,nh=nd.label(~pb);ah=np.bincount(lh.ravel(),minlength=nh+1);pb|=(ah<1500)[lh]&(lh>0)
    lb,nb=nd.label(pb);ab=np.bincount(lb.ravel(),minlength=nb+1);pb&=(ab>250)[lb]
    top=area&(bh>=nd.maximum_filter(bh,5))&(bh>.02);free=top&~pb
    ink=level(bh[free] if free.sum()>800 else bh[top])
    inn=nd.binary_erosion(pb,iterations=5);w=np.full(bh.shape,ink)
    # inside paint a line must stand out from the brush streaks of that paint
    if (inn&top).any():w[inn]=max(S['paintup']*ink,S['streak']*np.percentile(bh[inn&top],75))
    m=area&nd.binary_propagation((bh>S['hi']*w)&area,E8,mask=(bh>S['lo']*w)&area)
    l,n=nd.label(m,E8);c=np.bincount(l.ravel(),minlength=n+1);c[0]=0;m=(c>18)[l]
    e=pb&~nd.binary_erosion(pb)&~nd.binary_dilation(m,iterations=5)
    l,n=nd.label(e,E8);c=np.bincount(l.ravel(),minlength=n+1);c[0]=0;e=(c>12)[l]
    s=thin(nd.binary_closing(np.pad(m|nd.binary_dilation(e),6),iterations=1)[6:-6,6:-6])
    # tiny loops (rungs between two close lines, blobs) are closed up
    l,n=nd.label(~s);c=np.bincount(l.ravel(),minlength=n+1);s=thin(s|((c<S['loop'])[l]&~s))
    s=prune(prune(s,S['spur']//2),S['spur']);s=join(s,S['join']);s=prune(join(s,S['join']),S['spur'])
    l,n=nd.label(~s);c=np.bincount(l.ravel(),minlength=n+1);s=prune(thin(s|((c<S['loop'])[l]&~s)),S['spur']//2)
    ys,xs=np.where(nd.uniform_filter((s|solid).astype(np.float32),9)>.08)
    y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;f=HT/(y1-y0)
    l,n=nd.label(s,E8);c=np.bincount(l.ravel(),minlength=n+1);c[0]=0;s=(c*f>S['piece'])[l]
    box=(y0,y1,x0,x1);b=np.s_[y0:y1,x0:x1]
    return dict(s=s[b],solid=solid[b],f=f,box=box,ink=float(ink),r=r[b])
def seg(s):
    """line points, smoothed, and links between neighbors"""
    q=np.argwhere(s);ix=-np.ones(s.shape,int);ix[tuple(q.T)]=np.arange(len(q));P=np.pad(ix,1,constant_values=-1);L=[]
    for a,b in((0,1),(1,0),(1,1),(1,-1)):
        j=P[q[:,0]+1+a,q[:,1]+1+b];g=j>=0
        if a and b: g&=(P[q[:,0]+1+a,q[:,1]+1]<0)&(P[q[:,0]+1,q[:,1]+1+b]<0)
        L.append(np.c_[np.where(g)[0],j[g]])
    L=np.concatenate(L);v=q.astype(float);dg=np.bincount(L.ravel(),minlength=len(q))
    for _ in range(4):
        t=np.zeros_like(v);np.add.at(t,L[:,0],v[L[:,1]]);np.add.at(t,L[:,1],v[L[:,0]])
        v=np.where((dg==2)[:,None],(v+t/np.maximum(dg,1)[:,None])/2,v)
    return v,L,dg
def paper(d,th=TH,ss=3):
    """black lines of one thickness on white, plant HT high"""
    f=d['f']*ss;h,w=d['s'].shape;im=Image.new('L',(round(w*f)+1,HT*ss),255);g=ImageDraw.Draw(im)
    if d['s'].any():
        v,L,_=seg(d['s']);v=(v+.5)*f;R=th*ss/2
        for a,b in L:g.line((v[a][1],v[a][0],v[b][1],v[b][0]),fill=0,width=round(th*ss))
        for y,x in v[::2]:g.ellipse((x-R,y-R,x+R,y+R),fill=0)
    return np.asarray(im.resize((max(1,round(w*d['f'])),HT),Image.LANCZOS))
def shade(d):
    """filled shape: solid parts plus fat strokes of one width for parts that are only lines"""
    fat=paper(d,9)<128;h,w=fat.shape
    s=np.asarray(Image.fromarray((d['solid']*255).astype(np.uint8)).resize((w,h),Image.BILINEAR))>127
    s=nd.binary_opening(s,iterations=3)|fat
    s=np.pad(s,20);s=nd.binary_closing(s,iterations=5);l,n=nd.label(~s);c=np.bincount(l.ravel(),minlength=n+1);s|=(c<4000)[l]&(l>0)
    s=nd.gaussian_filter(s.astype(np.float32),3)>.5;l,n=nd.label(s);c=np.bincount(l.ravel(),minlength=n+1);c[0]=0;s=(c>500)[l]
    return ((1-np.clip((nd.gaussian_filter(s.astype(np.float32),1)-.5)*2+.5,0,1))*255).astype(np.uint8)[20:-20,20:-20]
def meas(d):
    v,L,dg=seg(d['s']);v=v*d['f'];ln=float(np.hypot(*(v[L[:,0]]-v[L[:,1]]).T).sum());h,w=d['s'].shape
    A=d['solid'].sum()*d['f']**2;n=nd.label(d['s'],E8)[1]
    return dict(len=ln,boxshare=ln*TH/(HT*w*d['f']),share=ln*TH/A,pieces=n,endrate=1000*int((dg==1).sum())/ln,size=HT/d['f'],ink=d['ink'])
def view(p,d,big=False):
    """a page alone: photo, lines, shape"""
    if d is None:return Image.new('RGB',(300,100),'white')
    h=900 if big else 620;V=[np.clip(d['r']/1.0,0,1)*255,paper(d),shade(d)];L=[]
    for v in V:
        i=Image.fromarray(v.astype(np.uint8)).convert('RGB');L.append(i.resize((max(1,round(i.width*h/i.height)),h),Image.LANCZOS))
    W=Image.new('RGB',(sum(i.width for i in L)+40,h),(200,200,255));x=0
    for i in L:W.paste(i,(x,0));x+=i.width+20
    return W
