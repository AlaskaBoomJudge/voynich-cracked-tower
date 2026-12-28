"""Cut and draw all 64 pages with drawsheets/cut.py and redraw/draw.py unchanged, but with the fresh regions. python cut_all.py KEYDIR [pages]
No page has a setting of its own: the old list of pages without show-through cleaning is emptied."""
import sys,os,pickle,json
import common as M,draw as D,numpy as np
from PIL import Image,ImageDraw,ImageFont
from multiprocessing import Pool
C=D.C;C.NOGHOST=();C.PAGES=M.PAGES;C.REG={}
for l in open(M.H+'/regions.txt'):
    p,t,v=l.split();C.REG.setdefault(p,[]).append((t,np.array(list(map(float,v.split(',')))).reshape(-1,2)))
# One rule for all pages: inside the plant area faint and small marks are kept too (the old code dropped them unless a K
# region was drawn by hand), except marks that belong to a line of writing. Writing is found as in drawsheets/cut.py.
import functools
from scipy import ndimage as nd
_reg,_masks=C.region,functools.lru_cache(1)(C.masks);C.masks=_masks
def text(paint,pen):
    f=paint|pen;l,n=nd.label(nd.binary_dilation(f));b=np.array([[s[0].start,s[0].stop,s[1].start,s[1].stop] for s in nd.find_objects(l)])
    h=b[:,1]-b[:,0];w=b[:,3]-b[:,2];a=np.bincount(l.ravel(),f.ravel(),n+1)[1:];o=np.bincount(l.ravel(),nd.binary_opening(paint,iterations=4).ravel(),n+1)[1:]
    cy=b[:,:2].mean(1);cx=b[:,2:].mean(1);t=np.zeros(n+1,bool)
    for i in (ix:=np.where((h<75)&(w<190)&(o<150)&(a>25)&(h>8))[0]):t[i+1]=((np.abs(cy[ix]-cy[i])<16)&(np.abs(cx[ix]-cx[i])<260)).sum()>=7
    return t[l]
def straight(m,L=17):
    """marks that run on for L pixels in some direction; the grain of rough skin only makes short crooked ones"""
    o=np.zeros_like(m)
    for a in np.arange(0,180,15):
        c,s_=np.cos(np.radians(a)),np.sin(np.radians(a));e=np.zeros((L,L),bool);t=np.linspace(-(L//2),L//2,4*L);e[np.round(L//2+t*s_).astype(int),np.round(L//2+t*c).astype(int)]=1
        o|=nd.binary_opening(m,e)
    return o
def region(p,t,sh):
    if t!='K':return _reg(p,t,sh)
    _,_,paint,pen=C.masks(p);m=paint|pen;l,n=nd.label(m,np.ones((3,3)));g=np.bincount(l.ravel(),straight(m).ravel(),n+1)>0;g[0]=False
    return _reg(p,'K',sh)|(nd.binary_dilation(g[l]&~nd.binary_dilation(text(paint,pen),iterations=2))&_reg(p,'A',sh))
C.region=region
# Same rule for faint pen: the fixed darkness of the old mask loses whole stems and roots on pages with pale ink. Half of that
# contrast is enough when the mark is long (box 40 px or more), is not bluish show-through and is not writing.
_cut=C.cut;GRAIN={}
def cut(p):
    a,r,k,solid,fg0,paint,pen,tx=_cut(p);sh=k.shape;lum=r.mean(2);bh=nd.grey_closing(lum,(11,11))-lum
    A=_reg(p,'A',sh)&~_reg(p,'X',sh);q=nd.gaussian_filter(r,(2.5,2.5,0));gh=(q[...,2]>q[...,0]+.02)&(q[...,2]>=q[...,1]-.02)
    m=(bh>.05)&(lum<.93)&A&~gh;H=_reg(p,'K',sh);tz=nd.binary_dilation(text(paint,pen),iterations=4)
    small=m&H;m=nd.binary_dilation(straight(m),iterations=2)&m&~tz
    l,n=nd.label(m,np.ones((3,3)));c=np.bincount(l.ravel(),minlength=n+1);ok=np.zeros(n+1,bool)
    for i,s in enumerate(nd.find_objects(l)):ok[i+1]=max(s[0].stop-s[0].start,s[1].stop-s[1].start)>=40 and c[i+1]>=80
    m=ok[l]
    l,n=nd.label(small,np.ones((3,3)));m|=(np.bincount(l.ravel(),minlength=n+1)>=25)[l]&small   # where the eye saw a lost part (hand K), short marks too
    # Skin grain: on rough pages it comes out as a net of small loops. What is no darker than the grain of that page's own bare
    # skin (98th of 100 on empty places) is wiped, unless it runs on straight.
    v=nd.gaussian_filter(r.max(2),.8);cl=nd.grey_closing(v,(11,11));b=cl-v
    skin=(nd.uniform_filter(r.min(2),41)>.88)&~nd.binary_dilation(k|m|solid|fg0,iterations=8);g=float(np.percentile(b[skin],98)) if skin.sum()>5000 else .03
    keep=nd.binary_dilation(straight((b>.5*g)&(k|solid|m),23),iterations=2)
    w=nd.gaussian_filter(((b<1.3*g)&~keep&(r.min(2)>.62)).astype(np.float32),.7)[...,None]
    r=r*(1-w)+np.maximum(r,nd.grey_closing(r,(11,11,1)))*w;GRAIN[p]=g
    return a,r,k|m,solid|m,fg0,paint,pen,tx
C.cut=cut
def go(p):
    d=D.lines(p)
    if d is None:return p,None
    y0,y1,x0,x1=map(int,d['box']);im=Image.open(f'{M.R}/data/raw/beinecke_half/{p}.jpg');W,H=im.size
    m=D.meas(d);m.update(grain=GRAIN[p],width=x1-x0,height=y1-y0,wh=(x1-x0)/(y1-y0),height_share=(y1-y0)/H,width_share=(x1-x0)/W,box_share=(y1-y0)*(x1-x0)/(H*W),solid_share=float(d['solid'].sum())/(H*W),top=y0/H,page_w=W,page_h=H)
    return p,dict(line=D.paper(d),shape=D.shade(d),meas=m,view=np.asarray(D.view(p,d)))
if __name__=='__main__':
    K=sys.argv[1];o=M.order(K);f=K+'/pages.pkl';R=pickle.load(open(f,'rb')) if os.path.exists(f) else {}
    todo=[o[int(i)] for i in sys.argv[2:]] or o
    with Pool(5) as P:R.update(P.imap_unordered(go,todo))
    pickle.dump(R,open(f,'wb'))
    if all(p in R for p in M.PAGES):json.dump({p:R[p]['meas'] if R[p] else None for p in M.PAGES},open(K+'/meas.json','w'),indent=1)
    F=ImageFont.truetype('arial.ttf',26);S=[(o.index(p),Image.fromarray(R[p]['view']) if R[p] else Image.new('RGB',(600,620))) for p in todo]
    for b in range(0,len(S),2):
        q=S[b:b+2];q=[(i,v) for i,v in q];W=Image.new('RGB',(sum(v.width for _,v in q)+20,620),'white');x=0
        for i,v in q:
            ImageDraw.Draw(v).text((4,4),f'#{i}',fill=(255,0,0),font=F);W.paste(v,(x,0));x+=v.width+20
        W.save(f"{K}/views/cut_{'r' if len(sys.argv)>2 else ''}{q[0][0]:02d}.png")
