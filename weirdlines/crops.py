import os; from PIL import Image,ImageDraw,ImageFont
F=lambda n:ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf",n)
def big(p):
    for d in("touch/native/","data/raw/beinecke/"):
        if os.path.exists(d+p+".jpg"): return Image.open(d+p+".jpg").convert("RGB")
    return Image.open(f"data/raw/beinecke_half/{p}.jpg").convert("RGB")
def strip(p,x0,x1,y0,y1,w=1500):
    im=big(p); s=im.width/1400; c=im.crop(tuple(int(v*s) for v in(x0,y0,x1,y1))); return c.resize((w,int(c.height*w/c.width)))
C=[("f111v.33","f111v",300,1300,1010,1110),("f113v.22","f113v",240,1290,725,825),("f114r.14","f114r",110,1240,510,630),("f75r.38","f75r",190,850,1290,1390),("f108v.40","f108v",330,1300,1270,1360),("f84r.15","f84r",125,1190,455,555),("f84r.22","f84r",125,1200,655,745),("f105r.36","f105r",200,1310,1480,1590)]
if __name__=="__main__":
    o=[]
    for n,*a in C: o.append((n,strip(*a)))
    for k in(0,4):
        q=o[k:k+4]; H=sum(i.height+40 for _,i in q); im=Image.new("RGB",(1500,H),"white"); d=ImageDraw.Draw(im); y=0
        for n,i in q: d.text((10,y),n,font=F(28),fill="black"); im.paste(i,(0,y+40)); y+=i.height+40
        im.save(f"weirdlines/scans{k//4+1}.jpg",quality=88)
