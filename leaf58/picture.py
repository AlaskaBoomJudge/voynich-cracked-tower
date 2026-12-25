from base import *
from PIL import Image,ImageDraw,ImageFont
F=lambda n,b=0:ImageFont.truetype("C:/Windows/Fonts/segoeui%s.ttf"%("b" if b else ""),n)
b=Bk("ZL"); W,H=1400,1900; im=Image.new("RGB",(W,2200),"white"); d=ImageDraw.Draw(im); O=(217,95,2); G=(203,208,214); K=(25,25,30); M=(85,90,98); B=(47,102,170)
d.text((50,26),"Leaf 58 is packed with “al”",font=F(62,1),fill=K)
d.text((50,112),"Each box is a word. Orange words contain al.",font=F(34),fill=M)
sh=lambda n:100*np.mean(["al" in w for w in b.pg[n]])
S=[n for n in b.pg if grp(n)=="S3" and len(b.L[n])<=46]; med=np.median([sh(n) for n in b.pg if grp(n)=="S3"]); typ=min(S,key=lambda n:(abs(sh(n)-med),-len(b.pg[n]))); print("typical star page",typ,sh(typ),med)
for i,(n,t) in enumerate((("f58r","Leaf 58, front"),("f58v","Leaf 58, back"),(typ,"Usual star-list page"))):
    x0=50+i*445; d.text((x0,176),t,font=F(34,1),fill=K); d.text((x0,220),f"{sh(n):.0f}% with al",font=F(32),fill=O if i<2 else M)
    for r,(q,_,_) in enumerate(b.L[n]):
        x=x0
        for w in q:
            ww=6*len(w)
            if x+ww>x0+425: break
            d.rectangle((x,275+r*17,x+ww-1,275+r*17+12),fill=O if "al" in w else G); x+=ww+5
y=275+46*17+10
d.line((50,y,1350,y),fill=(215,215,220),width=2)
d.text((50,y+18),"Does undoing one letter swap fix it? No",font=F(46,1),fill=K)
d.text((50,y+84),"Distance from normal text, by neighboring letters. We picked the best single",font=F(30),fill=M); d.text((50,y+122),"swap on one side of the leaf and tested it on the other side.",font=F(30),fill=M)
x0,x1=470,1330; X=lambda v:x0+(x1-x0)*v/.15; yy=y+185
rows=[("Compared with scribe 1",None,.078),("Front",(.127,.096),0),("Back",(.139,.115),0),("Test: planted swaps",(None,.056),0),("Compared with star list",None,.065),("Front",(.136,.104),0),("Back",(.109,.087),0),("Test: planted swaps",(None,.048),0)]
p=yy; band=None
for t,v,q in rows:
    if v is None:
        d.rectangle((x0,p+2,X(q),p+44*4+12),fill=(222,236,222)); d.text((50,p+2),t,font=F(32,1),fill=K); d.text((x0+12,p+4),"ordinary text",font=F(28),fill=(40,110,50)); p+=50; continue
    d.text((80,p),t,font=F(30),fill=K); c=p+21
    if v[0]: d.line((X(v[1]),c,X(v[0]),c),fill=O,width=5); d.ellipse((X(v[0])-12,c-12,X(v[0])+12,c+12),fill=O); d.ellipse((X(v[1])-12,c-12,X(v[1])+12,c+12),fill="white",outline=O,width=5)
    else: d.ellipse((X(v[1])-12,c-12,X(v[1])+12,c+12),fill="white",outline=B,width=5)
    p+=44
    if t.startswith("Test"): p+=20
d.line((x0,p-6,x1,p-6),fill=M,width=2); d.text((x0,p),"like normal text",font=F(28),fill=M); d.text((x1,p),"very different",font=F(28),fill=M,anchor="ra")
p+=52
d.ellipse((50,p+8,74,p+32),fill=O); d.text((84,p),"as written",font=F(30),fill=K); d.ellipse((270,p+8,294,p+32),fill="white",outline=O,width=5); d.text((304,p),"after the best swap",font=F(30),fill=K); d.ellipse((620,p+8,644,p+32),fill="white",outline=B,width=5); d.text((654,p),"planted swaps, middle result",font=F(30),fill=K)
p+=66
for t in("Closest by spelling: some of scribe 4’s circle pages.","They also use a lot of al. We cannot tell why. This is not a reading.","Green: where 9 in 10 ordinary stretches of text fall.","Other starting texts also failed, but one swap (edy to al) came close."): d.text((50,p),t,font=F(34,1) if t[0]=="C" else F(30),fill=K); p+=50
im=im.crop((0,0,W,p+24)); im.save("leaf58/leaf.png"); print(im.size)
