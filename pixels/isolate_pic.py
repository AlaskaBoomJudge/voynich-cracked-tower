import numpy as np
from PIL import Image,ImageDraw,ImageFont
z=np.load("pixels/isolate.npz"); G=[("The two spelling styles, A and B",[1]),("Where in the book: section, quire, slow drift",[2,3,4]),("The sheet or leaf",[5,6]),("The single page on its own",[7]),("The scribe, beyond all that",[0])]
sh=lambda v:100*v/v.sum(); r=sh(z["real"]); B=np.array([sh(b) for b in z["bs"]]); F=lambda n:ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf",n)
im=Image.new("RGB",(1700,860),(18,18,20)); d=ImageDraw.Draw(im); d.text((40,24),"What makes one Voynich page spelled differently from another?",font=F(40),fill="white"); d.text((40,82),"Share of the page-to-page difference. The thin line is the likely range.",font=F(25),fill=(190,190,195))
x0=640;s=15
for i,(t,k) in enumerate(G):
    v=r[k].sum(); lo,hi=np.percentile(B[:,k].sum(1),[2.5,97.5]); y=160+i*125; print(t,round(v),round(lo),round(hi))
    d.text((x0-20,y+38),t,font=F(27),fill="white",anchor="rm"); d.rounded_rectangle((x0,y+8,x0+max(3,v*s),y+68),6,fill=(57,135,229)); d.line((x0+lo*s,y+84,x0+hi*s,y+84),fill=(150,150,158),width=4); d.text((x0+max(v*s,0)+16,y+38),f"{v:.0f}%",font=F(32),fill="white",anchor="lm")
d.text((40,800),"\"Where in the book\" is one bar because the test cannot separate its three parts: they change together.",font=F(24),fill=(190,190,195))
im.save("pixels/what_level.png")
