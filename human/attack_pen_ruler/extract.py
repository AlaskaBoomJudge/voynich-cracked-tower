"""Same ruler as human/pen/angle.py, but keep for every stroke point: word box it lies in, blob height, darkness. One file per page."""
import sys; sys.path.insert(0,"human/pen")
from angle import *; import csv,gzip,time
O="human/attack_pen_ruler/cache/"; BX=json.loads(gzip.decompress(open("interruptions/boxes.json.gz","rb").read())); MP={r["page"]:{k:float(v) for k,v in r.items() if k!="page"} for r in csv.DictReader(open("crossings/maps.csv"))}
def one(p):
    a=load(D1+p+".jpg"); th,ink,x,y=strokes(a); d,pt,k=dark(a); m=textmask(d,pt,k); L,n=nd.label(m,np.ones((3,3))); ob=nd.find_objects(L); H=np.array([0]+[o[0].stop-o[0].start for o in ob]); yi,xi=np.round(y).astype(int),np.round(x).astype(int)
    B=np.full(m.shape,-1,np.int32)
    if p in MP and p in BX:
        q=MP[p]
        for i,(w,bx,by,bw,bh) in enumerate(BX[p]):
            x0=q["x0"]+bx*q["sx"]; y0=q["y0"]+by*q["sy"]; B[max(0,int(y0-3)):int(y0+bh*q["sy"]+4),max(0,int(x0-3)):int(x0+bw*q["sx"]+4)]=i
    # a blob belongs to a word if most of it lies in word boxes
    inb=np.bincount(L.ravel(),weights=(B>=0).ravel(),minlength=n+1)/np.maximum(np.bincount(L.ravel(),minlength=n+1),1)
    G=nd.gaussian_filter(d,.7); gm=np.hypot(nd.sobel(G,0),nd.sobel(G,1))/8
    lm=L[yi,xi]; mx=nd.maximum_filter(gm,5)[yi,xi]; pk=nd.maximum_filter(d,3)[yi,xi]
    np.savez_compressed(O+p,th=th.astype(np.float32),ink=ink.astype(np.float32),x=x.astype(np.float32),y=y.astype(np.float32),box=B[yi,xi],inb=inb[lm].astype(np.float32),H=H[lm],dk=pk.astype(np.float32),sharp=(mx/pk).astype(np.float32),tilt=tilt(a),lab=lm)
    return p
if __name__=="__main__":
    P=sorted(f[:-4] for f in os.listdir(D1) if f.endswith(".jpg")); t=time.time()
    with ProcessPoolExecutor(3) as q:
        for i,p in enumerate(q.map(one,P)): i%30==0 and print(i,p,round(time.time()-t),flush=True)
    print("done",round(time.time()-t))
