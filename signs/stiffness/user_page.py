"""One letter made of two loose parts (dot in square, dot over cross) against two neighbouring letters, in the user's own hand."""
import sys,re,numpy as np
from PIL import Image
from scipy.ndimage import label,find_objects,center_of_mass
im=np.asarray(Image.open(sys.argv[1]).convert("RGB")).astype(float); ink=(im[...,2]-im[...,0]>40)&(im[...,0]<170)
L,n=label(ink,np.ones((3,3))); ob=find_objects(L); A=np.bincount(L.ravel())[1:]
C=[dict(a=A[i],y0=o[0].start,y1=o[0].stop,x0=o[1].start,x1=o[1].stop) for i,o in enumerate(ob) if A[i]>=12]
rows=[l.split() for l in open("handmade/user_pages/page1_symbols.txt",encoding="utf-8") if not l.startswith("#")]
big=[c for c in C if c["y1"]-c["y0"]>=22 or c["x1"]-c["x0"]>=22]; small=[c for c in C if c not in big]
for c in big: c["cx"]=(c["x0"]+c["x1"])/2; c["cy"]=(c["y0"]+c["y1"])/2; c["dots"]=[]
# lines: page is slightly tilted, so cluster by y after removing slope
best=max(np.linspace(-.05,.05,41),key=lambda s:np.histogram([c["cy"]-s*c["cx"] for c in big],bins=np.arange(-100,2100,8))[0].astype(float).__pow__(2).sum())
v=sorted(big,key=lambda c:c["cy"]-best*c["cx"]); lines=[[v[0]]]
for c in v[1:]:
    if (c["cy"]-best*c["cx"])-np.mean([q["cy"]-best*q["cx"] for q in lines[-1]])>45: lines.append([])
    lines[-1].append(c)
print("shapes",len(big),"dots",len(small),"lines",len(lines),[len(l) for l in lines]); print("expected",[sum(map(len,r)) for r in rows])
H=np.median([c["y1"]-c["y0"] for c in big]); part={"S":[],"I":[]}; pair=[]
for l,r in zip(lines,rows):
    l.sort(key=lambda c:c["x0"]); s="".join(r)
    if len(l)!=len(s): continue
    k=0
    for w in r:
        q=l[k:k+len(w)]; k+=len(w)
        for c,x in zip(q,w):
            if x in part:
                d=[z for z in small if c["x0"]-15<(z["x0"]+z["x1"])/2<c["x1"]+15 and c["y0"]-35<(z["y0"]+z["y1"])/2<c["y1"]]
                if len(d)==1: part[x].append(((d[0]["x0"]+d[0]["x1"])/2-c["cx"],(d[0]["y0"]+d[0]["y1"])/2-c["cy"]))
        pair+=[(a["x1"]-a["x0"],b["x1"]-b["x0"],b["cx"]-a["cx"],b["cy"]-a["cy"],b["x0"]-a["x1"]) for a,b in zip(q,q[1:])]
rs=lambda v:(np.percentile(v,75)-np.percentile(v,25))/1.35/H
print("typical letter height",H,"pixels; wobble (robust spread) as share of letter height")
for x,nm in(("S","dot inside square"),("I","dot above cross")): p=np.array(part[x]); print(f"{nm:32s} n {len(p):3d} sideways {rs(p[:,0]):.3f} up-down {rs(p[:,1]):.3f}")
p=np.array(pair); res=p[:,2]-np.c_[np.ones(len(p)),p[:,:2]]@np.linalg.lstsq(np.c_[np.ones(len(p)),p[:,:2]],p[:,2],rcond=None)[0]
print(f"{'neighbouring letters in a word':32s} n {len(p):3d} sideways {rs(res):.3f} (letter widths allowed for) up-down {rs(p[:,3]):.3f}  gap {rs(p[:,4]):.3f}")
