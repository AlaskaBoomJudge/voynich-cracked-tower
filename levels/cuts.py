import json,math
from PIL import Image,ImageDraw,ImageFont
J=json.load(open("levels/levels.json")); F=lambda n:ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf",n); C=J["curves"]; D=J["D"]["ZIPF"]; LV=J["LV"]
im=Image.new("RGB",(2000,1010),(18,18,20)); d=ImageDraw.Draw(im); g=(195,195,200)
d.text((40,20),"Cut the front or the back off: Zipf curves",font=F(44),fill="white"); d.text((40,82),"Common units on the left, rare on the right. Grey = the same cut made on eight real-language books.",font=F(27),fill=g)
col={"VOYNICH A (scribe 1)":(238,107,166),"VOYNICH B (scribe 2)":(90,205,102),"fake: letter chain":(255,190,60)}
for q,(l,t) in enumerate((("whole words","whole words"),("minus beginning","front cut off"),("minus ending","back cut off"),("middles","both cut off"))):
    x0,y0,w,h=40+q*490,190,450,560; d.rectangle((x0,y0,x0+w,y0+h),fill=(30,30,36)); d.text((x0+4,y0-40),t,font=F(29),fill="white")
    def line(c,co,wd): n=sum(c); d.line([(x0+w*math.log(r+1)/math.log(5000),y0+h*(-math.log10(v/n))/4.1) for r,v in enumerate(c) if r<60 or r%25==0],fill=co,width=wd)
    for b in J["LANG"]: line(C[b][l],(110,110,118),3)
    for b,co in col.items(): line(C[b][l],co,4)
    i=LV.index(l); v=[D[b][i] for b in col]; r=[D[b][i] for b in J["LANG"]]
    d.text((x0+4,y0+h+14),"distance from real words:",font=F(23),fill=g)
    for k,(s,co) in enumerate(((f"A {v[0]:.1f}   B {v[1]:.1f}","white"),(f"fake {v[2]:.1f}","white"),(f"real books {min(r):.1f} to {max(r):.1f}","white"))): d.text((x0+4,y0+h+46+k*32),s,font=F(25),fill=co)
    print(l,{b:round(D[b][i],1) for b in D}, {b:len(C[b][l]) for b in D})
x=40
for t,co in(("real books",(110,110,118)),("Voynich A",(238,107,166)),("Voynich B (scribe 2)",(90,205,102)),("meaningless fake (letter chain)",(255,190,60))): d.line((x,965,x+40,965),fill=co,width=7); d.text((x+50,948),t,font=F(25),fill="white"); x+=100+int(d.textlength(t,font=F(25)))
im.save("levels/cuts.png")
