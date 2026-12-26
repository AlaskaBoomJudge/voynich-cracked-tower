from groups import *
from PIL import ImageDraw,ImageFont
C,E=pickle.load(open("squeeze/checked.pkl","rb")); A,_=load(); R={(r["p"],r["line"]):r for r in pickle.load(open("squeeze/strips.pkl","rb"))}
a=[d for d in C if d["grp"]=="a" and d["kind"]=="native"]
if len(sys.argv)>1: print([(un(d["head"])+"|"+un(d["tail"]),d["p"],d["loc"],round(float(d["g"]),2),round(float(d["x"]),1)) for d in a]); sys.exit()
import pick; sel=[next(d for d in a if (d["p"],d["loc"])==k) for k in pick.P]
W=1400; F=lambda s,b=0:ImageFont.truetype("arialbd.ttf" if b else "arial.ttf",s); cw,ch=640,196; H=150+4*(ch+62)+500; im=Image.new("RGB",(W,H),"white"); D=ImageDraw.Draw(im); ink=(25,25,25); red=(190,60,20)
D.text((40,24),"Is there a hidden space near the end of these lines?",font=F(42,1),fill=ink); D.text((40,84),"Eight line ends, picked by hand. The arrow marks the place measured.",font=F(28),fill=(80,80,80))
S=[]
for i,d in enumerate(sel):
    r=R[d["p"],A[d["li"]]["line"]]; o=A[d["li"]]; j=d["j"]; mid=o["gs"][j]+d["g"]*U/2; z=r["z"]; n=int(9.2*U); x0=mid-n*.6; f=cw/n
    I=np.asarray(Image.open(photo(d["p"])[0]).convert("RGB")).astype(float); xs=x0+(np.arange(cw)+.5)/f; Y=np.interp(xs,np.arange(len(r["Y"])),r["Y"]); ys=(np.arange(ch)-ch*.56)/f*z
    g=np.stack([ni.map_coordinates(I[:,:,c],[Y[None]+ys[:,None],np.repeat((r["X0"]+xs*z)[None],ch,0)],order=1,mode="nearest") for c in range(3)],2)
    lo,hi=np.percentile(g,1),np.percentile(g,97); g=np.clip((g-lo)/(hi-lo)*225+25,0,255).astype(np.uint8); X=40+i%2*(cw+40); yy=140+i//2*(ch+62); im.paste(Image.fromarray(g),(X,yy)); c=X+cw*.6; D.polygon([(c-11,yy+2),(c+11,yy+2),(c,yy+24)],fill=red); D.polygon([(c-11,yy+ch-2),(c+11,yy+ch-2),(c,yy+ch-24)],fill=red)
    D.text((X,yy+ch+8),f"{un(d['head'])} | {un(d['tail'])}",font=F(28,1),fill=ink); t=f"page {d['p'][1:]}"; D.text((X+cw-D.textlength(t,font=F(26)),yy+ch+9),t,font=F(26),fill=(90,90,90))
y0=150+4*(ch+62)+6; D.line((40,y0-8,W-40,y0-8),fill=(200,200,200),width=2); D.text((40,y0+4),"Size of the gap after y or n",font=F(36,1),fill=ink); D.text((40,y0+50),"Dot = middle value, bar = the middle 80 of 100 places. 1 = room one sign takes on that page.",font=F(26),fill=(80,80,80))
L=580; sc=530; rows=[("a","Line ends like these",red),("d","Mid-line words, inner y or n",(110,110,110)),("c","Last space of a line",(40,95,170)),("b","Spaces in mid-line",(40,95,170))]
for k in(0,.5,1.0): D.line((L+k*sc,y0+100,L+k*sc,y0+345),fill=(220,220,220),width=2); t=f"{k:g}"; D.text((L+k*sc-D.textlength(t,font=F(26))/2,y0+350),t,font=F(26),fill=(80,80,80))
for i,(g,n,co) in enumerate(rows):
    v=[d["g"] for d in C if d["grp"]==g]; y=y0+130+i*60; D.text((40,y-18),f"{n} ({len(v)})",font=F(28),fill=ink); q=np.percentile(v,[10,50,90]); D.line((L+q[0]*sc,y,L+q[2]*sc,y),fill=co,width=10); x=L+q[1]*sc; D.ellipse((x-13,y-13,x+13,y+13),fill=co,outline="white",width=3); D.rectangle((L+q[2]*sc+12,y-16,L+q[2]*sc+78,y+16),fill="white"); D.text((L+q[2]*sc+18,y-16),f"{q[1]:.2f}",font=F(28,1),fill=co)
D.text((40,H-62),"Readers saw no space there, so small gaps are expected. Photos: Beinecke, MS 408.",font=F(26),fill=(80,80,80)); im.save("squeeze/squeeze.png"); print(im.size)
