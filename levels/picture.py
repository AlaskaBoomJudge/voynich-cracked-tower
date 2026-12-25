import json,re
from PIL import Image,ImageDraw,ImageFont
J=json.load(open("levels/levels.json")); LV=J["LV"]; F=lambda n:ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf",n)
R={}
for l in open("levels/result.txt",encoding="utf8").read().split("map that returns")[1].splitlines()[1:]:
    if len(l)>40: R[l[:32].strip()]=[float(x) for x in l[32:].split()]
W=2000; im=Image.new("RGB",(W,1950),(18,18,20)); d=ImageDraw.Draw(im); g=(195,195,200)
d.text((40,22),"Which layer looks like language?",font=F(44),fill="white"); d.text((40,84),"1. Zipf curves: common units on the left, rare on the right. Grey = whole words of eight real-language books.",font=F(26),fill=g)
show=[("sign pairs","pairs of signs"),("middles","middles of words"),("whole words","whole words"),("word pairs","word pairs")]; import math
C={"VOYNICH A (scribe 1)":(238,107,166),"VOYNICH B (scribe 2)":(90,205,102),"fake: letter chain":(255,190,60)}
for q,(l,t) in enumerate(show):
    x0,y0,w,h=40+q*490,175,450,420; d.rectangle((x0,y0,x0+w,y0+h),fill=(30,30,36)); d.text((x0+4,y0-36),t,font=F(27),fill="white")
    def line(c,col,wd):
        n=sum(c); p=[(x0+w*math.log(r+1)/math.log(5000),y0+h*(-math.log10(v/n))/4.1) for r,v in enumerate(c) if r<60 or r%25==0]; d.line(p,fill=col,width=wd)
    for b in J["LANG"]: line(J["curves"][b]["whole words"],(110,110,118),3)
    for b,col in C.items(): line(J["curves"][b][l],col,4)
x=40
for t,col in(("real languages, whole words",(110,110,118)),("Voynich A",C["VOYNICH A (scribe 1)"]),("Voynich B",C["VOYNICH B (scribe 2)"]),("meaningless fake (letter chain)",C["fake: letter chain"])): d.line((x,625,x+40,625),fill=col,width=7); d.text((x+50,608),t,font=F(24),fill="white"); x+=95+int(d.textlength(t,font=F(24)))
y=700; d.text((40,y),"2. Neighbours: does the pattern of who stands next to whom, seen on half the pages, come back on the other half?",font=F(26),fill=g); d.text((40,y+34),"Bright = yes, strongly. Dark = no.",font=F(26),fill=g)
cols=LV[2:]; X=520;cw=205;rh=52;y+=130
for j,l in enumerate(cols): d.text((X+j*cw+cw/2,y-12),{"minus beginning":"no beginning","minus ending":"no ending"}.get(l,l),font=F(23),fill="white",anchor="mb")
st=[(16,18,30),(25,60,120),(40,140,190),(150,225,220),(245,255,250)]
def ramp(t):
    t=max(0,min(.999,t))*4;i=int(t);return tuple(int(a+(b-a)*(t-i)) for a,b in zip(st[i],st[i+1]))
order=J["LANG"]+[None]+[t for t in J["T"] if t.startswith("hidden")]+[None]+[t for t in J["T"] if t.startswith("VOY")]+[None]+[t for t in J["T"] if t.startswith("fake")]
for t in order:
    if t is None: y+=22; continue
    d.text((X-16,y+rh/2),t.replace("VOYNICH","Voynich").replace("fake: ","fake, ").replace("hidden: ","hidden test, "),font=F(24),fill="white",anchor="rm")
    for j in range(len(cols)):
        v=R[t][j+2]; c=ramp(v/3.6); d.rectangle((X+j*cw,y,X+(j+1)*cw-3,y+rh-3),fill=c); d.text((X+j*cw+cw/2,y+rh/2-2),f"{abs(v) if abs(v)<.05 else v:.1f}",font=F(22),fill=(10,10,14) if sum(c)>380 else "white",anchor="mm")
    y+=rh
im=im.crop((0,0,W,y+30)); im.save("levels/layers.png"); print(im.size)
