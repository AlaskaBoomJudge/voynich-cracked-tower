import re
from PIL import Image,ImageDraw,ImageFont
F=lambda n:ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf",n); R={}
for l in open("parts/result.txt",encoding="utf8").read().split("BLIND")[0].splitlines()[2:]:
    if len(l)>60: R[l[:22].strip()]=[float(x) for x in l[22:].split()]
S=["Voynich A","Voynich B","Fake: letter chain","Fake: self-copying","Latin medicine","Latin herbal","Italian","Castilian","German","Old Turkish"]
im=Image.new("RGB",(2050,1130),(18,18,20)); d=ImageDraw.Draw(im); g=(190,190,200); d.text((40,18),"How one word is wired to the next",font=F(44),fill="white"); d.text((40,80),"Left: this word. Right: the next word. Thicker line = that piece tells you more about that piece of the next word.",font=F(26),fill=g)
C=[(120,210,140),(200,150,240),(245,180,100)]
for q,t in enumerate(S):
    x0,y0=60+(q%5)*395,190+(q//5)*470; d.rounded_rectangle((x0-20,y0-50,x0+345,y0+385),16,fill=(29,29,34)); d.text((x0,y0-42),t,font=F(28),fill="white"); v=R[t][3:]
    X=(x0+62,x0+262); Y=[y0+70,y0+190,y0+310]
    for i,k in sorted(enumerate(v),key=lambda z:z[1]):
        a,b=divmod(i,3)
        if k>=1: d.line((X[0],Y[a],X[1],Y[b]),fill=C[a] if k>=7 else tuple(c//3+20 for c in C[a]),width=max(1,round(k*.62)))
    for s in(0,1):
        for a in range(3): d.ellipse((X[s]-36,Y[a]-30,X[s]+36,Y[a]+30),fill=(18,18,20),outline=C[a],width=3); d.text((X[s],Y[a]),("start","mid","end")[a],font=F(21),fill="white",anchor="mm")
im.save("parts/wiring.png")
