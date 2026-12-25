import sys,os,glob,numpy as np,collections,re
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter1d
R=sys.argv[1]; N=re.findall(r"'([^']+)'",open(sys.argv[2]).read().split("names:")[1].split("]")[0]); im0=glob.glob(R+"/test-images/images/*"); W=collections.defaultdict(list); B=collections.defaultdict(list); cnt=collections.Counter(); show=[]; allr=[]
for li,f in enumerate(sorted(im0)):
    lab=R+"/test-labels/labels/"+os.path.basename(f).rsplit(".",1)[0]+".txt"
    if not os.path.exists(lab): continue
    im=np.asarray(Image.open(f).convert("L")).astype(float); H,Wd=im.shape; bx=[]
    for l in open(lab):
        v=l.split()
        if len(v)<5: continue
        c=int(v[0]); xs=np.array(v[1:],float)
        if len(xs)==4: x,y,w,h=xs; x0,x1,y0,y1=(x-w/2)*Wd,(x+w/2)*Wd,(y-h/2)*H,(y+h/2)*H
        else: X,Y=xs[::2]*Wd,xs[1::2]*H; x0,x1,y0,y1=X.min(),X.max(),Y.min(),Y.max()
        bx.append((x0,x1,y0,y1,N[c])); cnt[N[c]]+=1
    bx.sort(); m=[b for b in bx if b[4] in "nmu"]
    if len(m)<3: continue
    xh=np.median([b[3]-b[2] for b in m]); th=(np.percentile(im,5)+np.percentile(im,70))/2; S=[]
    for b in bx:
        if b[4] not in("n","m","u","i"): continue
        c=(b[2]+b[3])/2; band=im[int(c-.12*xh):int(c+.18*xh),max(0,int(b[0])):int(b[1])+1]
        if band.size==0: continue
        p=gaussian_filter1d((band<th).mean(0),xh*.03); r=p>.5; e=np.flatnonzero(np.diff(np.r_[0,r.astype(int),0])); st=[((a+z)/2+max(0,int(b[0])),(z-a)) for a,z in zip(e[::2],e[1::2]) if z-a>.05*xh]
        if len(st)=={"n":2,"m":3,"u":2,"i":1}[b[4]]: S.append((b,st))
    if len(show)<4: show.append((f,bx,S))
    for b,st in S:
        for a,z in zip(st,st[1:]): W[b[4]].append((z[0]-a[0])/xh); allr.append((li,1,(z[0]-a[0])/xh,(z[0]-z[1]/2-a[0]-a[1]/2)/xh))
    for (b,s),(c,t) in zip(S,S[1:]):
        d=t[0][0]-s[-1][0]
        if abs(c[0]-b[1])<.35*xh and 0<d<1.3*xh and bx.index(c)==bx.index(b)+1: B[b[4]+c[4]].append(d/xh); allr.append((li,0,d/xh,(t[0][0]-t[0][1]/2-s[-1][0]-s[-1][1]/2)/xh))
rs=lambda v:(np.percentile(v,75)-np.percentile(v,25))/1.35
print("letters",cnt.most_common(12)); print("stroke distance as share of small-letter height: middle, wobble, wobble/middle")
for nm,D in(("inside one letter",W),("between two letters",B)):
    a=np.concatenate([D[k] for k in D]); print(f"{nm:20s} n {len(a)} middle {np.median(a):.3f} wobble {rs(a):.3f} ratio {rs(a)/np.median(a):.2f} |",{k:(len(v),round(float(np.median(v)),3),round(float(rs(v)),3)) for k,v in sorted(D.items(),key=lambda x:-len(x[1])) if len(v)>=15})
A=np.array(allr)
for j,nm in((2,"centre distance"),(3,"clear gap")): 
    i=A[A[:,1]==1,j]; o=A[A[:,1]==0,j]; print(nm,"inside",round(np.median(i),3),round(rs(i),3),"between",round(np.median(o),3),round(rs(o),3),"chance a between-distance is the larger:",round((np.searchsorted(np.sort(i),o)/len(i)).mean(),2))
o=Image.new("RGB",(1700,900),"white"); y=0
for f,bx,S in show[:3]:
    im=Image.open(f).convert("RGB"); d=ImageDraw.Draw(im)
    for b in bx: d.rectangle(b[:1]+b[2:3]+b[1:2]+b[3:4],outline=(200,0,0)); d.text((b[0],b[2]-10),b[4],fill=(0,0,200))
    for b,st in S:
        for x,w in st: d.line((x,b[2],x,b[3]),fill=(0,160,0))
    k=1700/im.width; im=im.resize((1700,int(im.height*k))); o.paste(im,(0,y)); y+=im.height+10
o.crop((0,0,1700,min(900,y))).save("corpuscode/check.png")
