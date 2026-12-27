"""Own page traits from the gray pictures the helpers saw, plus native plant size from cut.py. Writes feats.json"""
import json,os,sys;import numpy as np;from PIL import Image;from scipy import ndimage as nd;from multiprocessing import Pool
A=os.path.dirname(os.path.abspath(__file__));H=os.path.dirname(A);sys.path.insert(0,H)
def thin(b):
    b=np.pad(b,1).astype(np.uint8)
    while 1:
        ch=0
        for s in(0,1):
            P=[np.roll(b,q,(0,1)) for q in((1,0),(1,-1),(0,-1),(-1,-1),(-1,0),(-1,1),(0,1),(1,1))]
            n=sum(P);t=sum((P[i]==0)&(P[(i+1)%8]==1) for i in range(8));N,E_,S,W=P[0],P[2],P[4],P[6]
            c=(N*E_*S==0)&(E_*S*W==0) if s==0 else (N*E_*W==0)&(N*S*W==0)
            d=(b==1)&(n>=2)&(n<=6)&(t==1)&c;b[d]=0;ch+=d.sum()
        if not ch:return b[1:-1,1:-1].astype(bool)
def traits(on):
    y,x=np.where(on);on=on[y.min():y.max()+1,x.min():x.max()+1];h,w=on.shape;s=thin(on);L=s.sum()
    g=nd.gaussian_filter(s.astype(float),3);gy,gx=np.gradient(g)
    J=[nd.gaussian_filter(q,3)[s] for q in(gx*gx,gy*gy,gx*gy)];th=(.5*np.arctan2(2*J[2],J[0]-J[1])+np.pi/2)%np.pi
    o=np.bincount(np.minimum((th/np.pi*8).astype(int),7),minlength=8)/L
    v=np.array([q.sum() for q in np.array_split(s,8)])/L
    wd=np.array([np.ptp(np.where(q.any(0))[0])/h if q.any() else 0 for q in np.array_split(s,8)])
    fine=[np.log(s[::1].sum()/h)]+[np.log(sum(q.any() for r in np.array_split(s,h//k) for q in np.array_split(r,max(w//k,1),1))) for k in(12,24,48)]
    ed=[max((s[:,:4] if k==0 else s[:,-4:]).any(1).mean(),0) for k in(0,1)]
    return dict(orient=o.tolist(),vert=v.tolist(),width=wd.tolist(),fine=fine,aspect=[float(np.log(w/h))],thick=[float(on.sum()/L)],cutedge=[float(max(ed))])
def leafjob(a):
    f,fol,sheet=a;im=np.asarray(Image.open(f).convert('L'))<128;c=im.any(0);x=np.where(c)[0];g=np.diff(x);k=np.where(g>=88)[0]
    if fol==1:return {'f1v':traits(im)}
    # the gap between the two pictures is the widest one of at least 88 px
    j=np.argmax(g);return {f'f{fol}r':traits(im[:,:x[j]+1]),f'f{fol}v':traits(im[:,x[j]+1:]),'_gaps':[(fol,len(k),int(g[j]))]}
def size(p):
    import cut
    a,r,k,s,*_=cut.cut(p)
    if not k.any():return p,None
    y,x=np.where(nd.uniform_filter((k|s).astype(np.float32),7)>.06);return p,[float(np.log(np.ptp(y))),float(np.log(np.ptp(x))),float(y.min()/a.shape[0]),float(y.max()/a.shape[0])]
if __name__=='__main__':
    K=json.load(open(H+'/key/key.json'));jobs=[(f'{H}/decks/gray/{n}/{c}.png',x['leaf'],x['sheet']) for n,v in K['gray'].items() for c,x in v['codes'].items()];F={};G=[]
    with Pool(10) as P:
        for d in P.map(leafjob,jobs):G+=d.pop('_gaps',[]);F.update(d)
        S=dict(P.map(size,[p for p in K['single'].values()]))
    for p in F:F[p]['size']=S[p]
    json.dump(F,open(A+'/feats.json','w'));print(len(F),'splits with other than one wide gap:',[g for g in G if g[1]!=1])
