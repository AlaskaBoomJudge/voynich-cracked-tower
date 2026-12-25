import sys; sys.path.insert(0,"weirdlines"); from crops import *
import math
B=lambda n:ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf",n); M=lambda n:ImageFont.truetype("C:/Windows/Fonts/consolab.ttf",n)
W=1400; X=50; im=Image.new("RGB",(W,4200),"white"); d=ImageDraw.Draw(im); INK=(25,25,25); GR=(95,95,95); HI=(255,205,95)
def level(p,x0,yl,x1,yr,h,w=W-2*X):
    """cut out one slanting line, made level; coordinates on a 1400-wide page"""
    a=big(p); s=a.width/1400; th=math.degrees(math.atan2(yr-yl,x1-x0)); cx,cy=(x0+x1)/2*s,(yl+yr)/2*s; a=a.rotate(th,center=(cx,cy),resample=Image.BICUBIC); L=math.hypot(x1-x0,yr-yl)*s/2
    c=a.crop((int(cx-L),int(cy-h*s/2),int(cx+L),int(cy+h*s/2))); return c.resize((w,int(c.height*w/c.width)),Image.LANCZOS)
def wrap(t,f,w):
    o=[];l=""
    for q in t.split():
        if d.textlength(l+" "+q,font=f)>w: o.append(l); l=q
        else: l=(l+" "+q).strip()
    return o+[l]
def text(t,y,f,c=INK,x=X,w=W-2*X,lh=1.32):
    for l in wrap(t,f,w): d.text((x,y),l,font=f,fill=c); y+=int(f.size*lh)
    return y
def line(words,hot,y,f):
    x=X
    for i,w in enumerate(words):
        n=d.textlength(w,font=f)
        if x+n>W-X: x=X; y+=int(f.size*1.55)
        if i in hot:
            a,b=hot[i] if isinstance(hot,dict) else (0,len(w)); x0=x+d.textlength(w[:a],font=f); d.rounded_rectangle((x0-4,y-3,x+d.textlength(w[:b],font=f)+4,y+f.size+8),7,fill=HI)
        d.text((x,y),w,font=f,fill=INK); x+=n+d.textlength(" ",font=f)*1.15
    return y+int(f.size*1.6)
y=30; y=text("Five strange lines in the Voynich",y,B(56)); y=text("Out of 3,627 lines of running text. The spelling below is the usual letter code for the signs, not a reading. Orange marks the strange part. We looked for seven kinds of odd, so only number 1 stands well on its own.",y+4,F(30),GR)+18
P=[("1","f111v, line 33","star pages",("f111v",320,1026,1140,1063,50),"y sheeil ?oair ain okan sheain y qokan chan aman cheal char",{4:(2,4),7:(3,5),8:(2,4),9:(2,4)},"Four words end in “an”. That ending is rare: 24 of about 10,700 words in this scribe’s star pages, and four of them are here.","About 1 book in 240"),
("2","f113v, line 22","star pages",("f113v",240,782,1290,746,54),"okaiin okaiin cheeky raiin olal okaiin cheody okaiin okaiin otar aly",{0:(0,6),1:(0,6),5:(0,6),7:(0,6),8:(0,6)},"One word five times in a single line, twice as a pair.","About 1 book in 9"),
("3","f114r, line 14","star pages",("f114r",118,560,1225,526,80),"solpchd oiin chcthdy qodair ol daldy qopdain opdaiin opdairody opdaildo ary",{6:(1,4),7:(0,3),8:(0,3),9:(0,3)},"Four words in a row share “opd”, found in only 11 words of the running text.","About 1 book in 17"),
("4","f75r, line 38","bathing pages",("f75r",198,1330,838,1337,42),"qokeedy qokeedy qokedy qokedy qokeedy ldy",{0:(0,7),1:(0,7),2:(0,6),3:(0,6),4:(0,7)},"Five near-twins in a row, then a short word. This one is well known.","About 1 book in 7"),
("5","f102r2, line 3","jar pages",None,"ycheor olaiin olsho qokol olaiin oldam",{1:(0,2),2:(0,2),3:(3,5),4:(0,2),5:(0,2)},"Five of six words begin or end with “ol”. Shaky: 1 in 3 if words are shuffled only inside the page. No photo of this page on disk.","About 1 book in 14")]
for n,w,sec,c,t,h,why,odds in P:
    d.line((X,y,W-X,y),fill=(205,205,205),width=2); y+=14
    d.text((X,y),f"{n}.  {w}",font=B(38),fill=INK); q=d.textlength(f"{n}.  {w}",font=B(38)); d.text((X+q+22,y+8),sec,font=F(30),fill=GR); d.text((W-X-d.textlength(odds,font=B(30)),y+8),odds,font=B(30),fill=(150,70,0)); y+=62
    if c: s=level(*c); im.paste(s,(X,y)); y+=s.height+14
    y=line(t.split(),h,y,M(32)); y=text(why,y+2,F(32))+20
d.line((X,y,W-X,y),fill=(205,205,205),width=2); y+=14
d.text((X,y),"And the most ordinary line",font=B(38),fill=INK); q=d.textlength("And the most ordinary line",font=B(38)); d.text((X+q+22,y+8),"f112v, line 27, star pages",font=F(30),fill=GR); y+=62
y=line("pchodain aiin teeedy qoeey okeedy qokeear al okedal olkeedy qotedy".split(),{},y,M(32)); y=text("Nothing in it stands out on any of the seven checks.",y+2,F(32))+24
d.line((X,y,W-X,y),fill=(205,205,205),width=2); y+=14
y=text("Where they are in the book",y,B(38))+50
from firm import get; Z=get()[0]["L"]; ids=[x["id"] for x in Z]; x0,x1=X,W-X; d.rectangle((x0,y,x1,y+34),fill=(225,225,225)); N=len(ids)
sec=[("Plants",0),("Bathing",next(i for i,x in enumerate(Z) if x["page"]=="f75r")),("",next(i for i,x in enumerate(Z) if x["page"][:3] in("f85","f86"))),("Stars",next(i for i,x in enumerate(Z) if x["page"]=="f103r"))]
for i,(a,b) in enumerate(sec):
    e=sec[i+1][1] if i<3 else N; q0=x0+(x1-x0)*b/N; d.line((q0,y,q0,y+34),fill="white",width=4); d.text((q0+6,y+42),a,font=F(28),fill=GR)
d.text((x0+(x1-x0)*sec[2][1]/N+6,y+42),"Mixed",font=F(28),fill=GR)
last=-99
for n,k in sorted([("1","f111v.33"),("2","f113v.22"),("3","f114r.14"),("4","f75r.38"),("5","f102r2.3")],key=lambda z:ids.index(z[1])):
    q=x0+(x1-x0)*ids.index(k)/N; d.line((q,y-6,q,y+34),fill=(190,80,0),width=6); tx=max(q-9,last+26); d.text((tx,y-48),n,font=B(34),fill=(190,80,0)); last=tx
y+=100
y=text("“1 book in 9” means: shuffle the words among nearby lines, and a line this odd in that way turns up in about 1 of 9 shuffled books. With seven kinds of odd tried, each is about seven times less special than that. As a group, there are still more odd lines than luck gives.",y,F(29),GR)+24
im.crop((0,0,W,y)).save("weirdlines/lines.png"); print(y)
