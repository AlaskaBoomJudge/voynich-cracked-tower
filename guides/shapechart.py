import re,math
from PIL import Image,ImageDraw,ImageFont
F=lambda n,b=0:ImageFont.truetype("C:/Windows/Fonts/"+("seguisb.ttf" if b else "segoeui.ttf"),n)
D={}
for l in open("reshape.txt",encoding="utf-8"):
    m=re.match(r"(\w+)\s+(\d+) words.*centred, equal length (\d+)/(\d+)",l)
    if m: D.setdefault(m[1],{})[int(m[2])]=int(m[4])
print(D); W,H=1500,1250; im=Image.new("RGB",(W,H),"#ffffff"); d=ImageDraw.Draw(im); INK="#191919";SEC="#666666"
d.text((60,40),"More text brings languages into line",font=F(56,1),fill=INK); d.text((60,120),"How often the true translation is among the 10 nearest words, after rotating",font=F(32),fill=SEC); d.text((60,160),"one word map onto the other (known word pairs guide the rotation)",font=F(32),fill=SEC)
x0,x1,y0,y1=130,1130,260,1080; X=lambda n:x0+(math.log(n)-math.log(10000))/(math.log(200000)-math.log(10000))*(x1-x0); Y=lambda v:y1-v/100*(y1-y0)
d.rectangle((X(20000),y0,X(30000),y1),fill="#f0f0f0"); d.text((X(20000)-8,y0-46),"Voynich size",font=F(28),fill=SEC)
for v in(0,25,50,75,100): d.line((x0,Y(v),x1,Y(v)),fill="#dddddd",width=2); t=f"{v}%"; d.text((x0-16-d.textlength(t,font=F(28)),Y(v)-20),t,font=F(28),fill=SEC)
for n in(10000,20000,40000,200000): t=f"{n:,}"; d.text((X(n)-d.textlength(t,font=F(28))/2,y1+16),t,font=F(28),fill=SEC)
t="Words of text on each side"; d.text(((x0+x1)/2-d.textlength(t,font=F(30))/2,y1+62),t,font=F(30),fill=SEC)
def line(v,c,w):
    p=[(X(n),Y(q)) for n,q in sorted(v.items())]; d.line(p,fill=c,width=w,joint="curve")
    for a,b in p: d.ellipse((a-9,b-9,a+9,b+9),fill=c,outline="#ffffff",width=2)
O=[k for k in D if k!="Latin"]
for k in O: line(D[k],"#9c9c9c",5)
line(D["Latin"],"#257de0",7)
ends=sorted(((D[k][200000],k) for k in O),reverse=True); y=None
for v,k in ends:
    yy=Y(v)-20; yy=yy if y is None or yy>=y+38 else y+38; y=yy; d.text((x1+24,yy),f"{k} to Latin",font=F(30),fill=INK)
d.text((x1+24,Y(D["Latin"][200000])-20),"Latin to Latin",font=F(30,1),fill=INK); d.text((60,H-54),"Bible texts, different books on each side, 300 commonest words. Pure guessing would score about 3 to 7%.",font=F(26),fill=SEC); im.save("figures/shape_and_size.png")
