"""Own ink measure per word. dark = log(local bare skin / ink core). usage: ink.py half|old [dir]"""
import sys,json,gzip,csv,os; import numpy as np; from PIL import Image; from scipy import ndimage as nd; from concurrent.futures import ProcessPoolExecutor
BX=json.loads(gzip.decompress(open("interruptions/boxes.json.gz","rb").read())); FIT=json.load(open("across/attack_ink/fit.json" if os.path.exists("across/attack_ink/fit.json") else "starink/maps.json"))
MODE=sys.argv[1] if len(sys.argv)>1 else "half"; OLD=sys.argv[2] if len(sys.argv)>2 else ""
def page(p):
    im=Image.open(f"data/raw/beinecke_half/{p}.jpg" if MODE=="half" else f"{OLD}/old_{p}.png").convert("RGB")
    if im.size[0]!=1400: im=im.resize((1400,round(im.size[1]*1400/im.size[0])),Image.BOX)
    a=np.asarray(im,np.float32); H,W=a.shape[:2]; a=np.maximum(a,3); g,r=np.log(a[...,1]),np.log(a[...,0])
    # first guess of skin: high percentile in 45 px, then ink mask, then skin = mean of non-ink pixels in a 61 px window
    small=nd.percentile_filter(g[::3,::3],75,15); bg=nd.zoom(small,(H/small.shape[0],W/small.shape[1]),order=1); d0=bg-g; near=nd.binary_dilation(d0>.10,iterations=3)
    ok=(~near)&(d0>-.15); w=nd.uniform_filter(ok.astype(np.float32),61); sk=lambda v:nd.uniform_filter(np.where(ok,v,0).astype(np.float32),61)/np.maximum(w,1e-3); sg,sr=sk(g),sk(r); dg,dr=sg-g,sr-r
    hole=nd.binary_opening(dg>1.35,np.ones((4,4))); hole=nd.binary_dilation(hole,iterations=4)
    paint=nd.binary_dilation(((a[...,1]>a[...,0]*.98)|(a[...,2]>a[...,0]*.95))&(dg>.12),iterations=2)
    ink=(dg>.18)&~hole&~paint&(w>.05); ed=nd.distance_transform_edt(ink); ridge=ink&(ed>=nd.maximum_filter(ed,3))&(ed>=1)
    q=FIT[p]; out=[]; ln=0; px=None; B=BX[p]
    for i,(t,x,y,bw,bh) in enumerate(B):
        if px is None or x<px-20: ln+=1
        px=x; u,v=x+bw/2,y+bh/2; X,Y=q[0]+q[1]*u+q[2]*v,q[3]+q[4]*u+q[5]*v; hw,hh=q[1]*bw/2+2,q[5]*bh/2+2
        s=np.s_[max(0,int(Y-hh)):max(0,int(Y+hh)+1),max(0,int(X-hw)):max(0,int(X+hw)+1)]; R=ridge[s]
        if R.size==0 or R.sum()<10: continue
        out.append([p,ln,i,t,round(X,1),round(Y,1),round(float(np.median(dg[s][R])),4),round(float(np.median(dr[s][R])),4),round(float(np.log(2*ed[s][R].mean())),4),round(float(np.median(sg[s])),4),round(float(np.median(sr[s])),4),int(R.sum()),round(float(np.median(g[s][R])),4)])
    return out
if __name__=="__main__":
    P=[p for p in FIT if p in BX and os.path.exists(f"data/raw/beinecke_half/{p}.jpg" if MODE=="half" else f"{OLD}/old_{p}.png")]
    with ProcessPoolExecutor(4) as ex: A=sum(ex.map(page,P),[])
    with open(f"across/attack_ink/words_{MODE}.csv","w",newline="",encoding="utf8") as f:
        w=csv.writer(f); w.writerow("page line i word x y dark red width skin skinr n core".split()); w.writerows(A)
    print(MODE,len(P),"pages",len(A),"words of",sum(len(BX[p]) for p in P))
