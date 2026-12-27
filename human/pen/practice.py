from angle import *
from PIL import ImageDraw
def made(al,W,t,seed,slant=0.,big=6):
    """loops, arches, bars and tails drawn with a flat nib W wide, t thick, at angle al; pages 700 px at photo scale"""
    r=np.random.default_rng(seed); S=700*big; im=Image.new("L",(S,S),0); d=ImageDraw.Draw(im); a=math.radians(al); w=np.array([math.cos(a),-math.sin(a)])*W*big/2; h=np.array([math.sin(a),math.cos(a)])*t*big/2; Q=[w+h,w-h,-w-h,-w+h]
    for y in range(40,660,26):
        x=30.
        while x<660:
            k=r.integers(0,6); u=np.linspace(0,1,40)
            if k==0: p=np.c_[4*np.cos(2*np.pi*u+1),4*np.sin(2*np.pi*u+1)]
            elif k==1: p=np.c_[4*np.cos(np.pi*(.3+1.4*u)),-4*np.sin(np.pi*(.3+1.4*u))]
            elif k==2: p=np.c_[1.5*u,-4+8*u]
            elif k==3: p=np.c_[3-7*u**1.5,-3+16*u]
            elif k==4: p=np.c_[-4+9*u,1-2*u]
            else: p=np.c_[3*np.sin(3*u),-10+14*u]
            p=p*(1+.1*r.normal())+[x+5,y]; p=p@np.eye(2); 
            for z0,z1 in zip(p*big,p[1:]*big):
                P=[tuple(z+q) for z in (z0,z1) for q in Q]; c=np.array(P); m=c.mean(0); 
                from scipy.spatial import ConvexHull
                d.polygon([P[i] for i in ConvexHull(c).vertices],fill=255)
            x+=r.uniform(11,17)
    g=np.asarray(im.resize((700,700),Image.BOX),np.float32)/255; g=nd.gaussian_filter(g,.7); base=np.array([215,200,175.]); ink=np.array([120,85,55.]); a=base+(ink-base)*g[...,None]+r.normal(0,5,(700,700,1))+r.normal(0,2,(700,700,3)); 
    import io; b=io.BytesIO(); Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(b,"JPEG",quality=85); im=Image.open(b).convert("RGB"); full=Image.new("RGB",(1400,1400),(215,200,175)); [full.paste(im,(i*700,j*700)) for i in (0,1) for j in (0,1)]; return np.asarray(full,np.float32)
def mk(a): al,W,t,s=a; x=page(made(al,W,t,s)); return a,x and (x["angle"],x["contrast"],x["tilt"],x["n"])
def turn(a): p,r,w,src=a; x=page(load(src+p+".jpg",r,w)); return a,x and (x["angle"]+x["tilt"],x["angle"],x["tilt"],x["contrast"])
if __name__=="__main__":
    with ProcessPoolExecutor(8) as p:
        print("1. made strokes: true angle -> measured (contrast)")
        for a,x in p.map(mk,[(al,W,t,s) for W,t in ((2.8,1.),(2.2,1.2)) for al in (-40,-20,10,20,30,40,50,60) for s in (1,)]): print("  nib %.1f x %.1f  true %d  measured %s"%(a[1],a[2],a[0],x and "%.1f contrast %.2f tilt %.1f n %d"%x),flush=True)
        P=["f103r","f1r","f76r","f93r","f99r","f107v","f80v"]; o={}
        for a,x in p.map(turn,[(q,r,None,D1) for q in P for r in (0,5,10,-10)]+[(q,0,None,D2) for q in P]): o[a[0],a[1],a[3]]=x
        print("2. turned pages (raw angle, before tilt is taken off) and 3. two photo sizes")
        for q in P: print("  ",q,"turned 0, 5, 10, -10:",[round(o[q,r,D1][0],1) for r in (0,5,10,-10)],"| small photo %.1f large %.1f | contrast %.2f %.2f tilt %.1f %.1f"%(o[q,0,D1][1],o[q,0,D2][1],o[q,0,D1][3],o[q,0,D2][3],o[q,0,D1][2],o[q,0,D2][2]))
