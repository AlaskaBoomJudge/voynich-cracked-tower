"""Made-up pages: same nib angle, different stroke mix, slant, size, pressure. Nib 3.2 x 1.0 and 2.4 x 1.1 px at photo size."""
import sys; sys.path[:0]=["human/pen"]
from angle import *; from PIL import ImageDraw; import io
u=np.linspace(0,1,40)
SH=dict(loop=np.c_[4*np.cos(2*np.pi*u+1),4*np.sin(2*np.pi*u+1)],arch=np.c_[4*np.cos(np.pi*(.3+1.4*u)),-4*np.sin(np.pi*(.3+1.4*u))],minim=np.c_[1.5*u,-4+8*u],tail=np.c_[3-7*u**1.5,-3+16*u],bar=np.c_[-4+9*u,1-2*u],hook=np.c_[3*np.sin(3*u),-10+14*u],gallows=np.c_[np.where(u<.5,0,5*np.sin(np.pi*(u-.5)*2)),np.where(u<.5,-14+36*u,-14+10*(u-.5)*2)],eight=np.c_[3*np.sin(4*np.pi*u),-5*np.cos(2*np.pi*u)])
BASE=dict(loop=.2,arch=.2,minim=.15,tail=.1,bar=.1,hook=.08,gallows=.07,eight=.1)
def made(al,W,t,seed,mix={},slant=0.,size=1.,press=0.,blur=.7,big=5,wob=0.):
    r=np.random.default_rng(seed); S=700*big; im=Image.new("L",(S,S),0); d=ImageDraw.Draw(im); k=list(SH); w=np.array([BASE[a]*mix.get(a,1) for a in k]); w/=w.sum()
    for y in range(40,660,30):
        x=30.
        while x<660:
            a=math.radians(al+wob*r.normal()); n1=np.array([math.cos(a),-math.sin(a)])*W*big/2; n2=np.array([math.sin(a),math.cos(a)])*t*big/2; p=SH[k[r.choice(len(k),p=w)]]*size*(1+.1*r.normal()); p=np.c_[p[:,0]-p[:,1]*math.tan(math.radians(slant)),p[:,1]]+[x+5,y]
            for z0,z1 in zip(p*big,p[1:]*big):
                f=1+press*(z1[1]-z0[1])/max(np.hypot(*(z1-z0)),1e-6); c=[f*q for q in (n1+n2,n1-n2,-n1-n2,-n1+n2)]; d.polygon([tuple(z1+q) for q in c],fill=255)
                for i in range(4): d.polygon([tuple(z0+c[i]),tuple(z1+c[i]),tuple(z1+c[i-1]),tuple(z0+c[i-1])],fill=255)
            x+=r.uniform(11,17)
    g=np.asarray(im.resize((700,700),Image.BOX),np.float32)/255; g=nd.gaussian_filter(g,blur); base=np.array([215,200,175.]); ink=np.array([120,85,55.]); a=base+(ink-base)*g[...,None]+r.normal(0,5,(700,700,1))+r.normal(0,2,(700,700,3)); b=io.BytesIO(); Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(b,"JPEG",quality=85); im=Image.open(b).convert("RGB"); full=Image.new("RGB",(1400,1400),(215,200,175)); [full.paste(im,(i*700,j*700)) for i in (0,1) for j in (0,1)]; return np.asarray(full,np.float32)
CASE=dict(base={},**{f"3x {k}":dict(mix={k:3}) for k in SH},**{f"no {k}":dict(mix={k:0}) for k in SH},**{f"slant {s:+d}":dict(slant=s) for s in (-15,-8,8,15)},**{"L2-like mix (more eight+tail+arch, fewer minims)":dict(mix=dict(eight=1.6,tail=1.4,arch=1.5,minim=.7)),"size 80%":dict(size=.8),"size 125%":dict(size=1.25),"downstrokes 15% heavier":dict(press=.15),"downstrokes 30% heavier":dict(press=.3),"blur 1.2":dict(blur=1.2),"blur 0.4":dict(blur=.4),"hold wobbles 10 deg":dict(wob=10)})
def run(j):
    c,al,W,t,s=j; q=strokes(made(al,W,t,s,**CASE[c])); f=fit(q[0],q[1]); return j,f and f[:2]
if __name__=="__main__":
    J=[(c,al,W,t,s) for c in CASE for al in (35,45,55) for W,t in ((3.2,1.),(2.4,1.1)) for s in (1,2)]
    with ProcessPoolExecutor(3) as e: O=dict(e.map(run,J,chunksize=4))
    g2=lambda a,b:(a-b+90)%180-90
    print("mean shift from the base mix at the same nib and angle (min to max over 6 nib settings, 2 pages each); thick/thin wide nib, narrow nib")
    for c in CASE:
        d=[np.mean([g2(O[c,al,W,t,s][0],O["base",al,W,t,s][0]) for s in (1,2)]) for al in (35,45,55) for W,t in ((3.2,1.),(2.4,1.1))]; e=[g2(O[c,al,W,t,s][0],al) for al in (35,45,55) for W,t in ((3.2,1.),(2.4,1.1)) for s in (1,2)]
        print(f"  {c:50s}{np.mean(d):+5.1f} ({min(d):+.1f} to {max(d):+.1f})  error from truth {np.mean(e):+.1f}  {np.mean([O[c,al,3.2,1.,s][1] for al in (35,45,55) for s in (1,2)]):.2f} {np.mean([O[c,al,2.4,1.1,s][1] for al in (35,45,55) for s in (1,2)]):.2f}")
