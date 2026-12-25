import json; from PIL import Image,ImageDraw,ImageFont
from core import ORDER
T=json.load(open("weirdpages/pages.json")); T.sort(key=lambda t:ORDER[t["page"]]); F=lambda n,b=0:ImageFont.truetype("C:/Windows/Fonts/segoeui%s.ttf"%("b" if b else ""),n)
R={"f24r":"many words end in -m","f33v":"dy ten times, tiny words","f58r":"full of -al; a quarter\nof words found only here","f70r2":"-al everywhere","f76r":"no drawing, spelled\nlike a bathing page","f90r1":"almost no -aiin; like its\nlate neighbours","f93r":"s stands alone 12 times","f96v":"half its words are\nnowhere else","f105v":"full of -aiin and -air","f116r":"ain, not aiin"}
O,Y,B,G=(230,90,35),(240,195,130),(57,135,229),(98,98,104); W=1500; BG=(18,18,20); ink=(255,255,255); ink2=(200,200,205)
rows=[("f1r","f24v","Plants"),("f25r","f49v","Plants"),("f50r","f79v","Plants, stars, circles, baths"),("f80r","f96v","Baths, foldouts, jars, plants"),("f99r","f116r","Jars, then the star list")]
ix={t["page"]:i for i,t in enumerate(T)}; H=2590; im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im)
d.text((40,22),"The odd pages of the Voynich",font=F(66,1),fill=ink)
d.text((40,112),"One bar per page, in book order. Taller = less like the rest.",font=F(38),fill=ink2)
for x,y,c,s in((40,170,O,"firmly odd"),(300,170,Y,"maybe odd"),(560,170,B,"looks explained"),(890,170,G,"other pages")): d.rounded_rectangle((x,y+10,x+30,y+40),5,fill=c); d.text((x+42,y),s,font=F(34),fill=ink)
top=250; rh=440; mx=2.5; bh=230
for k,(a,b,lab) in enumerate(rows):
    S=T[ix[a]:ix[b]+1]; w=(W-80)/len(S); base=top+k*rh+rh-62; d.line((40,base+1,W-40,base+1),fill=(80,80,84),width=2)
    L=[]
    for i,t in enumerate(S):
        x=40+i*w; h=max(3,bh*max(0,t["score"])/mx); n=t["page"]; c=G if n not in R else O if n in("f58r","f105v") else B if n in("f76r","f90r1","f33v") else Y; d.rounded_rectangle((x+1,base-h,x+w-2,base),4,fill=c)
        if n in R: L.append((x+w/2,base-h,n))
    d.text((40,base+8),a,font=F(32),fill=ink2); e=S[-1]["page"]; d.text((W-40,base+8),e,font=F(32),fill=ink2,anchor="ra"); d.text((W/2,base+8),lab,font=F(32),fill=ink2,anchor="ma")
    m=len(L); 
    for j,(x,y,n) in enumerate(L):
        lines=R[n].split("\n"); wd=max([d.textlength(s,font=F(33)) for s in lines]+[d.textlength(n,font=F(42,1))]); lo,hi=40+j*(W-80)/m,40+(j+1)*(W-80)/m
        X=min(max(x-wd/2,lo),max(lo,hi-wd-20)); X={"f70r2":830,"f76r":1150,"f58r":420,"f90r1":420,"f93r":800}.get(n,X); y0=top+k*rh+8; d.text((X,y0),n,font=F(42,1),fill=ink)
        for q,s in enumerate(lines): d.text((X,y0+50+q*38),s,font=F(33),fill=ink)
        yb=y0+50+38*len(lines)+10; xx=min(max(x,X+6),X+wd-6); d.line((xx,yb,x,yb+14,x,y-5) if y-5>yb+14 else (xx,yb,x,y-4),fill=ink2,width=3)
d.text((40,H-100),"207 pages with running text. The order is rough: other ways of measuring\nshuffle it. Pages below average are drawn flat.",font=F(32),fill=ink2)
im.save("weirdpages/weird.png")
