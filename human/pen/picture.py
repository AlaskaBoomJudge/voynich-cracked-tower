import json,re,math,numpy as np; from PIL import Image,ImageDraw,ImageFont
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open("human/pen/compare2.py",encoding="utf8").read().split("for lim in")[0])
F=lambda s,b=False:ImageFont.truetype("C:/Windows/Fonts/"+("segoeuib.ttf" if b else "segoeui.ttf"),s)
W,Hh=1500,1010; im=Image.new("RGB",(W,Hh),"#fcfcfb"); d=ImageDraw.Draw(im); ink="#0b0b0b"; mut="#52514e"
d.text((50,30),"The groups lean a little differently, but they overlap a lot",font=F(36,True),fill=ink)
d.text((50,82),"Each dot is one page. The angle is the direction of the thinnest strokes: 0 = flat, 90 = straight up.",font=F(22),fill=mut)
G=[("Label 1, plants","1","H","#2a78d6"),("Label 2, plants","2","H","#eb6834"),("Label 2, bathing","2","B","#eb6834"),("Label 3, stars","3","S","#8a8984")]
x0,x1,y0=330,1130,190; X=lambda a:x0+(a-10)/(80-10)*(x1-x0); rng=np.random.default_rng(3); bot=y0+4*165
for a in range(10,81,10): d.line((X(a),y0-20,X(a),bot),fill="#e6e5e1",width=1); d.text((X(a),bot+8),f"{a}°",font=F(20),fill=mut,anchor="ma")
d.text(((x0+x1)//2,bot+42),"pen angle",font=F(22),fill=mut,anchor="ma"); d.text((1190,y0-42),"average hold",font=F(20),fill=mut); out=0
for i,(t,h,k,c) in enumerate(G):
    q=[p for p in R if ok(p) and I[p]["H"]==h and I[p].get("I")==k and R[p]["contrast"]>=1.25]; a=np.array([R[p]["angle"] for p in q]); m=mean(a); y=y0+i*165+65
    d.text((50,y-28),t,font=F(24,True),fill=ink); d.text((50,y+4),f"{len(q)} pages",font=F(20),fill=mut)
    for v in a:
        if not 10<=v<=80: out+=1; continue
        yy=y+rng.uniform(-32,32); d.ellipse((X(v)-7,yy-7,X(v)+7,yy+7),fill=c,outline="#fcfcfb",width=2)
    d.line((X(m),y-48,X(m),y+48),fill=ink,width=3); d.text((X(m),y-74),f"{m:.0f}°",font=F(20,True),fill=ink,anchor="ma")
    cx,cy=1260,y; r=62; al=math.radians(m); d.line((cx-r,cy,cx+r,cy),fill="#d0cfca",width=2); d.line((cx-r*math.cos(al),cy+r*math.sin(al),cx+r*math.cos(al),cy-r*math.sin(al)),fill=c,width=9)
d.text((50,Hh-78),f"Only pages whose strokes clearly vary in width; {out} page{'s' if out!=1 else ''} off the scale not drawn. Two pages under the same label usually differ by about 8°.",font=F(20),fill=mut)
d.text((50,Hh-48),"Labels are one expert's reading of the handwriting. The same hold does not prove one person: schools taught one hold.",font=F(20),fill=mut); im.save("human/pen/pen_angle.png")
