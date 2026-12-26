"""k and t tall letters on f116r: find them, name them from ZL where the count in the line agrees, measure, make a picture"""
import sys; sys.path[:0]=["switch116/attack_scan"]
from trace import *
O=pickle.load(open(D+"lines.pkl","rb"))
def find(p):
    g,bg,c=load(p); im=Image.open(f"data/raw/beinecke_half/{p}.jpg").convert("RGB"); out=[]; okl=0; tot=0
    for i,l in enumerate(P[p][0]):
        r=O[p]["R"][i]; x=np.arange(int(r["left"]) if r["left"]==r["left"] else 200,min(int(r["right"])+14,1285)); y=O[p]["C"][i][x-110]; off=np.arange(-36,14)
        A=nd.map_coordinates(c,[y[None]+off[:,None],np.repeat(x[None],50,0)],order=1); T=A>.42*r["dark"]
        Q=nd.binary_opening(T,np.ones((11,1))); B=Q[36-19:36-7].any(0)              # uprights through the band above the small letters
        B&=(T[36-17:36-3].sum(0)>=11); lb,k=nd.label(nd.binary_closing(np.pad(B,12),np.ones(17))[12:-12]); s=[z[0] for z in nd.find_objects(lb)]; s=[z for z in s if z.stop-z.start>=2]
        want="".join(ch for w in l for ch in w if ch in "ktpfKTPF"); tot+=1
        if len(s)!=len(want): continue
        okl+=1
        for z,ch in zip(s,want):
            a,b=max(z.start-4,0),min(z.stop+4,T.shape[1]); col=T[:36,a:b]; lab,_=nd.label(T[:40,a:b],np.ones((3,3))); ids=set(np.unique(lab[17:29][Q[17:29,a:b]]))-{0}
            rows=np.where(np.isin(lab,list(ids)).any(1))[0]; top=36-rows[0] if len(rows) else np.nan
            out.append(dict(p=p,line=i+1,ch=ch,top=top,wid=z.stop-z.start,x=(x[z.start]+x[z.stop-1])/2,y=y[(z.start+z.stop)//2],dark=float(np.median(A[17:29,a:b][T[17:29,a:b]])) if T[17:29,a:b].any() else np.nan))
    return im,out,okl,tot
if __name__=="__main__":
    for p in O:
        im,o,ok,tot=find(p); y=np.array([r["y"] for r in O[p]["R"]]); c=30 if p=="f116r" else min([i for i,b in enumerate(O[p]["st"]) if b and 8<=i<=len(y)-8],key=lambda i:abs(y[i]-1070))
        s=[f"{p} lines where count agrees {ok}/{tot}; cut after {c}"]
        for ch in("kK","tT"):
            for nm,f in(("above",lambda q:q["line"]<=c),("below",lambda q:q["line"]>c)):
                q=[z for z in o if z["ch"] in ch and f(z) and z["top"]<34]; s.append(f"{ch[0]} {nm} n={len(q)} height {np.mean([z['top'] for z in q]):.1f}+-{np.std([z['top'] for z in q])/max(len(q),1)**.5:.1f} width {np.mean([z['wid'] for z in q]):.1f}+-{np.std([z['wid'] for z in q])/max(len(q),1)**.5:.1f}" if q else f"{ch[0]} {nm} n=0")
        print(" | ".join(s))
        if p=="f116r":
            W=Image.new("RGB",(24*72,8*110+20),"white"); k=0
            for r,(ch,ab) in enumerate((("kK",0),("tT",0),("kK",1),("tT",1))):
                q=[z for z in o if z["ch"] in ch and (z["line"]>30)==bool(ab)]; q=q[::max(1,len(q)//48)][:48]
                for j,z in enumerate(q): W.paste(im.crop((int(z["x"])-17,int(z["y"])-34,int(z["x"])+18,int(z["y"])+18)).resize((70,104),3),((j%24)*72,(r*2+j//24)*110+r*6))
            W.save(D+"gal.png")
