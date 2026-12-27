import sys; sys.path.insert(0,'starink')
from measure import *
"""12 random stars per sheet: raw, their ring points (blue), ring edge (green)"""
g=np.random.default_rng(4); K=sorted(T); K=[K[i] for i in g.choice(len(K),24,replace=False)]; O=[]
for p,s in K:
    a=np.asarray(Image.open(HR[p]).convert('RGB')); H,W=a.shape[:2]; c=[c for c in C if c['p']==p and c['id']==s][0]; P=np.array(T[p,s]); ctr=np.array(c['xy'])*[W,H]; b=int(1.5*np.hypot(*(P-ctr).T).max()); x0,y0=max(int(ctr[0])-b,0),max(int(ctr[1])-b,0); z=a[y0:y0+2*b,x0:x0+2*b]; reg=ring(P,z.shape[:2],x0,y0,ctr); m=ink(np.log(np.maximum(z[...,1].astype(np.float32),5)),reg)
    v=z.copy(); v[reg^nd.binary_erosion(reg)]=[0,200,0]; v[m[3]]=[0,0,255]; t=Image.fromarray(np.concatenate([z,v],1)).resize((400,200)); O.append(np.asarray(t))
Image.fromarray(np.concatenate([np.concatenate(O[i:i+3],1) for i in range(0,24,3)])).save('starink/attack/rings.png')
