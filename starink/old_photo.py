"""Same measure on the 2004 photographs: warp each to the 2014 frame with the stored registration (local files only)."""
import sys; sys.path[:0]=['starink','sheet_survey/air','sheet_survey/order']
import measure as m, numpy as np, csv, json; from PIL import Image; from scipy import ndimage as nd; from concurrent.futures import ProcessPoolExecutor
import urllib.request, types; sys.modules['cv2']=types.SimpleNamespace(setNumThreads=lambda n:0)   # only the plain-numpy transform is used
def no(*a,**k): raise RuntimeError('no internet')
urllib.request.urlopen=no
V=sys.argv[1]
def one(p):
    import os; from registration import transform,older
    from locations import size
    try:
        W,H=Image.open(m.HR[p]).size; w,h=older.metadata()[p]; w,h=(w+1)//2,(h+1)//2; P=np.zeros((h+256,w+256,3),np.uint8); ok=np.zeros((h+256,w+256),np.float32)   # level 4 = half size; tiles not on disk stay empty
        for r in older.needed([p,0,0,*older.metadata()[p],4],older.metadata()):
            if (older.original/r['file']).is_file(): t=np.asarray(Image.open(older.original/r['file']).convert('RGB')); i,j=r['x']*256,r['y']*256; P[j:j+len(t),i:i+t.shape[1]]=t; ok[j:j+len(t),i:i+t.shape[1]]=1
    except Exception as e: return p,None,repr(e)[:90]
    gx,gy=np.meshgrid(np.linspace(0,1,60),np.linspace(0,1,80)); U=np.stack([gx.ravel(),gy.ravel()],1)
    with np.load(f'sheet_survey/air/camera/{p}_3.npz') as f: T,_=transform(f['Q'],f['P'],U*size(p))
    T=(2*T+.5).reshape(80,60,2); yy,xx=np.mgrid[:H,:W].astype(np.float32); q=[yy/(H-1)*79,xx/(W-1)*59]; X,Y=[nd.map_coordinates(T[...,i],q,order=1) for i in (0,1)]
    a=np.stack([nd.map_coordinates(P[...,c].astype(np.float32),[Y,X],order=1,mode='nearest') for c in range(3)],-1).clip(0,255).astype(np.uint8); f=f'{V}/old_{p}.png'; Image.fromarray(a).save(f); m.HR[p]=f; g=nd.map_coordinates(ok,[Y,X],order=0); g=nd.minimum_filter(g[::4,::4],25); r=[e for e in m.page(p) if g[min(int(float(e['y']))//4,g.shape[0]-1),min(int(float(e['x']))//4,g.shape[1]-1)]>0]
    os.replace(f'{V}/{p}_0.png',f'{V}/old_{p}_0.png') if '--view' in sys.argv else 0
    return p,r,''
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex: R=list(ex.map(one,m.PG))
    print('no 2004 photo on disk:',[(p,e) for p,r,e in R if r is None]); A=sum((r for _,r,_ in R if r),[])
    if A:
        w=csv.DictWriter(open('starink/measure_2004.csv','w',newline='',encoding='utf8'),list(A[0])); w.writeheader(); w.writerows(A)
