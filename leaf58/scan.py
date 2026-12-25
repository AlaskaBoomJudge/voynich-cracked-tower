"""rough scan measures: dark strokes against parchment. Reports line pitch, ink contrast, colour, share of page inked. By-eye crops in crops.png"""
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import median_filter,uniform_filter,label,find_objects
D="data/raw/beinecke_half/"
def one(p):
    im=Image.open(D+p+".jpg").convert("RGB"); A=np.asarray(im).astype(float); g=A.mean(2); H,W=g.shape
    bg=np.asarray(Image.fromarray(g.astype("uint8")).resize((W//8,H//8))).astype(float); bg=median_filter(bg,15); bg=np.asarray(Image.fromarray(bg.astype("uint8")).resize((W,H),Image.BILINEAR)).astype(float)
    r=(bg-g)/np.maximum(bg,1); m=(r>.13)&(bg>120)
    # text box: central columns/rows with many small strokes
    L,n=label(m); ob=find_objects(L); h=np.array([o[0].stop-o[0].start for o in ob]); w=np.array([o[1].stop-o[1].start for o in ob]); cy=np.array([(o[0].stop+o[0].start)/2 for o in ob]); cx=np.array([(o[1].stop+o[1].start)/2 for o in ob])
    ok=(h>=6)&(h<=60)&(w>=4)&(w<=110)&(cx>.12*W)&(cx<.9*W)&(cy>.05*H)&(cy<.93*H)
    keep=np.isin(L,np.where(ok)[0]+1); ink=r[keep]; col=A[keep]
    small=h[ok&(h>=8)&(h<=24)]
    # pitch: autocorrelation of row sums in vertical strips
    P=[]
    for c in range(int(.25*W),int(.75*W),60):
        s=keep[:,c:c+60].sum(1).astype(float); s=np.convolve(s,np.ones(5)/5,"same"); y=np.where(s>0)[0]
        if len(y)<200: continue
        s=s[y[0]:y[-1]]; s=s-uniform_filter(s,61); a=np.correlate(s,s,"full")[len(s)-1:]; a/=a[0]; k=20+np.argmax(a[20:60]); P.append((k,a[k]))
    pit=np.median([k for k,v in P if v>.1]) if P else np.nan
    pag=bg[(bg>150)]; 
    return dict(size=(W,H),pitch=pit,small=float(np.median(small)),contrast=float(np.median(ink)),red_minus_blue=float(np.median(col[:,0]-col[:,2])),parch=float(np.median(pag)),n=int(ok.sum()))
if __name__=="__main__":
    for p in ["f58r","f58v","f57r","f57v","f65v","f66r","f66v","f1r"]+[f"f{n}{s}" for n in(103,104,105,106,107,108,111,112,113,114,115,116) for s in "rv" if (n,s)!=(116,"v")]:
        try: print(p,{k:(round(v,2) if isinstance(v,float) else v) for k,v in one(p).items()})
        except FileNotFoundError: print(p,"no scan")
    F=ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf",30); C=[("f58r",(280,590,980,860)),("f58v",(440,140,1140,410)),("f111r",(80,60,780,330)),("f105r",(80,100,780,370)),("f103r",(80,100,780,370)),("f66r",(400,100,1100,370))]
    im=Image.new("RGB",(1440,3*330+10),"white"); d=ImageDraw.Draw(im)
    for i,(p,bx) in enumerate(C): im.paste(Image.open(D+p+".jpg").convert("RGB").crop(bx),(10+i%2*715,45+i//2*330)); d.text((12+i%2*715,4+i//2*330),p,font=F,fill="black")
    im.save("leaf58/crops.png")
