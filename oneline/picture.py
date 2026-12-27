import json; from PIL import Image,ImageDraw,ImageFont
D=json.load(open("oneline/sheets.json")); W,H=1080,1300; im=Image.new("RGB",(W,H),"#fcfcfb"); d=ImageDraw.Draw(im); f=lambda s,b=0:ImageFont.truetype("C:/Windows/Fonts/"+("segoeuib.ttf" if b else "segoeui.ttf"),s)
ink="#222222"; mut="#6b6a66"; d.text((50,36),"Every folded sheet on one spelling line",font=f(44,1),fill=ink); d.text((50,96),"Each dot is one sheet. Further right = spelled more like the bathing pages.",font=f(27),fill=mut)
R=[("Plants, style A","A-plants",None),("Jars, style A","A-jars",None),("Star leaf 58, style A","A-stars",None),("Foldout, style B","B-other T",None),("Plants, style B","B-plants",None),("Stars, last section","B-stars",None),("Bathing, style B","B-bathing",None)]
col={"1":"#2a78d6","2":"#eb6834","3":"#8a8984","5":"#8a8984"}; x=lambda v:70+(v+.15)/1.25*(W-140); y=190
for t,g,_ in R:
    d.text((50,y),t,font=f(28,1),fill=ink); yy=y+(98 if g=="A-plants" else 72); d.line((x(-.13),yy,x(1.08),yy),fill="#e2e1dc",width=2); last=-9; row=0
    pl=[]
    for s in sorted((s for s in D if s["g"]==g),key=lambda s:s["an"]):
        X=x(s["an"]); lv=next(k for k in (0,-1,1,-2,2,-3,3) if all(abs(X-a)>=17 or b!=k for a,b in pl)); pl.append((X,lv)); Y=yy+lv*17; r=8; d.ellipse((X-r,Y-r,X+r,Y+r),fill=col[s["H"]])
        q={105:None,104:"104–106",106:None}.get(s["fol"][0],str(s["fol"][0])) if g=="B-stars" else None
        if q: d.text((X+{"103":-8,"108":8}.get(q,0),yy+26),q,font=f(22),fill=mut,anchor="ma")
    y+=126+(40 if g=="A-plants" else 0)
d.line((x(0),y+20,x(1),y+20),fill=mut,width=2); d.text((x(0),y+28),"like A plants",font=f(24),fill=mut,anchor="ma"); d.text((x(1),y+28),"like bathing",font=f(24),fill=mut,anchor="ma")
X=50
for c,t in (("#2a78d6","scribe label 1"),("#eb6834","scribe label 2"),("#8a8984","labels 3 and 5")): d.ellipse((X,y+88,X+22,y+110),fill=c); d.text((X+32,y+80),t,font=f(25),fill=ink); X+=290
im.save("oneline/oneline.png")
