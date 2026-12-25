import json,re
h=open("cube/page.html",encoding="utf8").read().replace("/*DATA*/0",open("cube/data.json",encoding="utf8").read().replace("</","<\\/")); open("voynich_word_cube.html","w",encoding="utf8").write(h); print(len(h))
from PIL import Image,ImageDraw,ImageFont
import numpy as np
J=json.load(open("cube/data.json",encoding="utf8")); F=lambda n:ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf",n)
sh=["Voynich A","Voynich B","Fake: letter chain","Latin medicine","Italian"]; W=2300; im=Image.new("RGB",(W,1530),(20,20,23)); d=ImageDraw.Draw(im); g=(190,190,200)
d.text((40,18),"The word cube, seen flat from three sides",font=F(44),fill="white"); d.text((40,78),"Bigger dot = used more. Orange = that pair of pieces goes together more than luck, blue = less, dark = never together. Commonest pieces at top left.",font=F(25),fill=g)
def col(l): t=min(1,abs(l)/3); b=(240,120,50) if l>0 else (60,145,240); return tuple(int(165+(x-165)*t) for x in b)
for r,(a,b,n) in enumerate(((0,2,"beginning across, ending down"),(0,1,"beginning across, middle down"),(1,2,"middle across, ending down"))):
    y0=190+r*445; d.text((40,y0-46),n,font=F(25),fill=(240,210,150))
    for q,t in enumerate(sh):
        x0=95+q*442; A,B_=18,14; m=np.zeros((40,40)); 
        for p in J[t]["pts"]: m[p[a],p[b]]+=p[3]
        e=m.sum(1,keepdims=True)*m.sum(0,keepdims=True)/m.sum(); s=20.5
        if r==0: d.text((x0,y0-78),t,font=F(28),fill="white")
        d.rectangle((x0,y0,x0+A*s,y0+B_*s*1.25),fill=(30,30,35))
        for i in range(A):
            if i<len(J[t]["ax"][a]): 
                tx=Image.new("RGBA",(70,24),(0,0,0,0)); ImageDraw.Draw(tx).text((69,11),J[t]["ax"][a][i] or "none",font=F(16),fill=(200,200,210),anchor="rm"); tx=tx.rotate(90,expand=1); im.paste(tx,(int(x0+i*s-2),int(y0+B_*s*1.25+3)),tx)
            for j in range(B_):
                n=m[i,j]
                if n: R=min(s*.62,max(1.6,np.sqrt(n)*.62)); cx,cy=x0+(i+.5)*s,y0+(j+.5)*s*1.25; d.ellipse((cx-R,cy-R,cx+R,cy+R),fill=col(np.log2((n+.5)/(e[i,j]+.5))))
        for j in range(B_):
            if j<len(J[t]["ax"][b]): d.text((x0-5,y0+(j+.5)*s*1.25),J[t]["ax"][b][j] or "none",font=F(16),fill=(200,200,210),anchor="rm")
im.save("cube/cube_flat.png")
