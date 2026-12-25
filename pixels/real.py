import sys,gzip,json; sys.path.insert(0,"pixels")
from dig import *
import os
B=json.load(gzip.open("interruptions/boxes.json.gz","rt",encoding="utf8")); f=lambda w:cv.get(join(w))
tab={}
def colour(w):
    w=join(w); 
    if w in cv: return cv[w]
    a=parts(w); return tuple(int(35+215*sc[j].get(a[j],.5)) for j in range(3))
def register(b,g):
    """find scale and shift that put most ink inside the boxes"""
    H,W=g.shape; small=g[::4,::4]; loc=np.array(Image.fromarray(small).resize((small.shape[1]//12+1,small.shape[0]//12+1)).resize((small.shape[1],small.shape[0]))).astype(float); D=np.clip(loc-small,0,60)>14; I=np.pad(D.astype(float).cumsum(0).cumsum(1),((1,0),(1,0)))
    from scipy.ndimage import gaussian_filter
    h,w=D.shape; x=np.array([[q[1],q[2],q[1]+q[3],q[2]+q[4]] for q in b],float); E=D.astype(float); E=np.minimum(gaussian_filter(E,1),.6); E=E-gaussian_filter(E,14); HH,WW=2*h,2*w; FE=np.fft.rfft2(E,(HH,WW)); best=(-1,)
    for s in np.arange(.30,.70,.004):
        T=np.zeros((HH,WW)); c=np.round(x*s).astype(int)
        if c[:,2].max()>w or c[:,3].max()>h: continue
        for q in c: T[q[1]:q[3],q[0]:q[2]]=1
        T=T-gaussian_filter(T,14); T/=np.linalg.norm(T); C=np.fft.irfft2(FE*np.conj(np.fft.rfft2(T)),(HH,WW)); j=int(C.argmax()); oy,ox=divmod(j,WW); v=C.flat[j]
        if v>best[0]: best=(v,s,ox-WW if ox>w else ox,oy-HH if oy>h else oy)
    return best
if __name__=="__main__":
    pics=[]
    for p in ("f4v","f26r","f78r","f103r"):
        im=Image.open(f"data/raw/beinecke_half/{p}.jpg").convert("RGB"); g=np.array(im.convert("L")).astype(float); r=register(B[p],g.astype(np.uint8)); print(p,im.size,r)
        s=r[1]*4; ov=im.copy(); d=ImageDraw.Draw(ov)
        for w,x,y,a,b in B[p]: d.rectangle((x*s+r[2]*4,y*s+r[3]*4,(x+a)*s+r[2]*4,(y+b)*s+r[3]*4),fill=colour(w))
        A=np.array(im).astype(float); C=np.array(ov).astype(float); pics.append(Image.fromarray((A/255*.75*C+.25*C).clip(0,255).astype(np.uint8)) if False else Image.fromarray(np.where(np.abs(A-C).sum(2,keepdims=True)>0,A*.0+C*(.35+.65*(g[:,:,None]/255)),A*.8).clip(0,255).astype(np.uint8)))
    h=1500; q=[i.resize((int(i.width*h/i.height),h)) for i in pics]; o=Image.new("RGB",(sum(i.width for i in q)+20*5,h+110),(18,18,20)); d=ImageDraw.Draw(o); x=20
    for i,n in zip(q,("f4v, plant page (A)","f26r, plant page (B)","f78r, bathing page (B)","f103r, star page (B)")): d.text((x,30),n,font=F(38),fill="white"); o.paste(i,(x,90)); x+=i.width+20
    o.save("pixels/on_the_page.png"); print(o.size)
