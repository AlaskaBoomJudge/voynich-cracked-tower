import sys,os,math,json,re; import numpy as np; from PIL import Image; from scipy import ndimage as nd; from concurrent.futures import ProcessPoolExecutor
D1="data/raw/beinecke_half/"; D2="data/raw/beinecke/"; NB=18
def load(p,rot=0.,width=None):
    im=Image.open(p).convert("RGB")
    if width: im=im.resize((width,round(im.size[1]*width/im.size[0])),Image.LANCZOS)
    if rot: im=im.rotate(rot,Image.BICUBIC,fillcolor=im.resize((1,1),Image.BOX).getpixel((0,0)))
    return np.asarray(im,np.float32)
def dark(a):
    """darkness against the parchment around it (0 = parchment), paint taken out"""
    k=a.shape[1]/1400; g=a@np.array([.299,.587,.114],np.float32); s=max(8,int(24*k)); h,w=g.shape; b=g[:h//s*s,:w//s*s].reshape(h//s,s,w//s,s).transpose(0,2,1,3).reshape(h//s,w//s,-1); c=nd.uniform_filter(np.percentile(b,80,2),3); bg=nd.zoom(c,(h/c.shape[0],w/c.shape[1]),order=1)[:h,:w]
    d=1-g/np.maximum(bg,1); d[bg<110]=0; paint=(a[...,1]>a[...,0]*.98)|(a[...,2]>a[...,0]*.95); return d,nd.binary_dilation(paint&(d>.12),iterations=max(1,int(2*k))),k
def textmask(d,paint,k):
    m=d>.2; m&=~paint; L,n=nd.label(m,np.ones((3,3))); 
    if not n: return m
    ob=nd.find_objects(L); sz=np.bincount(L.ravel()); keep=np.zeros(n+1,bool)
    for i,o in enumerate(ob,1):
        H=o[0].stop-o[0].start; W=o[1].stop-o[1].start; keep[i]=sz[i]>=12*k*k and 5*k<=H<=42*k and W<=110*k and sz[i]/(H*W)<.75
    e=int(20*k); q=keep[L]; q[:e]=0;q[-e:]=0;q[:,:e]=0;q[:,-e:]=0; return q
def strokes(a):
    """-> direction (degrees, up to the right = plus), ink across, x, y"""
    d,p,k=dark(a); m=textmask(d,p,k); s=1.1*k; G=lambda o:nd.gaussian_filter(d,s,order=o); f=G(0); yy,xx,xy=G((2,0)),G((0,2)),G((1,1)); t=.5*np.arctan2(2*xy,xx-yy); l1=(xx+yy)/2-np.hypot((xx-yy)/2,xy); l2=(xx+yy)/2+np.hypot((xx-yy)/2,xy)
    # t = direction of largest second derivative; the ridge normal has the most negative one
    nx,ny=-np.sin(t),np.cos(t); gy,gx=G((1,0)),G((0,1)); off=-(gx*nx+gy*ny)/np.where(l1<0,l1,-1e9); R=m&(l1<-.004/k/k)&(abs(off)<.5)&(abs(l2)<.45*abs(l1)); y,x=np.nonzero(R)
    if len(x)<200: return None
    n=np.stack([ny[R],nx[R]]); o0=off[R]; J=int(round(14*k)); r=np.arange(-J,J+1)*.5; pr=np.stack([nd.map_coordinates(d,[y+(o0+q)*n[0],x+(o0+q)*n[1]],order=1) for q in r]); c=len(r)//2; pk=pr[c-1:c+2].max(0)
    # walk outward from the middle until darkness falls under 15% of the peak or rises again
    ink=pr[c].copy(); ok=np.ones(len(x),bool)
    for sg in (1,-1):
        live=np.ones(len(x),bool); last=pr[c]
        for j in range(1,c+1):
            v=pr[c+sg*j]; stop=(v<.15*pk)|((v>last+.02)&(v<.6*pk)); live&=~stop; ink+=np.where(live,np.maximum(v,0),0); last=np.minimum(last,v)
        ok&=~live
    tx,ty=n[0],-n[1]; ang=(np.degrees(np.arctan2(-ty,tx))+90)%180-90; return ang[ok],(ink*.5/k)[ok],x[ok]/k,y[ok]/k
def fit(th,ink,minn=15):
    b=((th+90)//(180/NB)).astype(int)%NB; c=np.radians(-90+(np.arange(NB)+.5)*180/NB); n=np.bincount(b,minlength=NB); g=n>=minn
    if g.sum()<12: return None
    v=np.array([np.median(ink[b==i]) if g[i] else np.nan for i in range(NB)]); X=np.column_stack([np.ones(g.sum()),np.cos(2*c[g]),np.sin(2*c[g])]); q=np.linalg.lstsq(X,v[g]**2,rcond=None)[0]; A=math.hypot(q[1],q[2]); al=math.degrees(.5*math.atan2(-q[2],-q[1])); return al,math.sqrt((q[0]+A)/max(q[0]-A,1e-3*q[0])),v,n
def tilt(a):
    """page tilt from its lines, degrees, up to the right = plus"""
    d,p,k=dark(a); m=textmask(d,p,k).astype(np.float32); w=m.shape[1]; S=np.array_split(np.arange(w),50); P=np.stack([m[:,s].sum(1) for s in S]); xs=np.array([s.mean() for s in S])-w/2; best=(-1,0)
    for t in np.arange(-4,4.01,.1):
        q=sum(np.roll(P[i],int(round(xs[i]*math.tan(math.radians(t))))) for i in range(50)); v=np.square(np.diff(nd.gaussian_filter1d(q,2*k))).sum(); best=max(best,(v,t))
    return best[1]
def page(a):
    s=strokes(a)
    if s is None or len(s[0])<1500: return None
    t=tilt(a); th=(s[0]-t+90)%180-90; f=fit(th,s[1])
    if f is None: return None
    mid=np.median(s[3]); h=[fit(th[q],s[1][q],8) for q in (s[3]<mid,s[3]>=mid)]; return dict(angle=f[0],contrast=f[1],tilt=t,n=len(th),curve=f[2].tolist(),count=f[3].tolist(),half=[x and x[0] for x in h],width=float(np.median(s[1])))
