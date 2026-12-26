from final import *
from PIL import Image,ImageDraw,ImageFont
F=lambda s,b=False:ImageFont.truetype("C:/Windows/Fonts/"+("arialbd.ttf" if b else "arial.ttf"),s)
W=1400; im=Image.new("RGB",(W,3600),"white"); d=ImageDraw.Draw(im); INK=(25,25,30); GR=(95,95,100); BL=(30,95,180); OR=(205,85,15); GN=(20,125,90); PU=(120,60,150)
y=36; d.text((50,y),"Same letter drawn two ways, or two letters?",font=F(50,True),fill=INK); y+=80
def para(t,y,f=28,c=GR):
    line=""
    for w in t.split():
        if d.textlength(line+" "+w,font=F(f))>W-100: d.text((50,y),line,font=F(f),fill=c); y+=f+10; line=w
        else: line=(line+" "+w).strip()
    d.text((50,y),line,font=F(f),fill=c); return y+f+10
rng=np.random.default_rng(1); X0,X1=70,1330; X=lambda v:X0+(X1-X0)*min(max(v,0),100)/100
def strip(y,title,vals,col,h=84):
    d.text((50,y),title,font=F(30,True),fill=col); y+=46; d.rectangle((X0,y,X1,y+h),fill=(244,244,246))
    for t in range(0,101,25): d.line((X(t),y,X(t),y+h),fill=(210,210,214),width=2)
    for v in vals: a=y+10+rng.random()*(h-20); x=X(v); d.ellipse((x-7,a-7,x+7,a+7),fill=col,outline="white")
    return y+h+20
def named(y,title,it,col):
    """labelled dots, each on its own line of a small table when crowded"""
    d.text((50,y),title,font=F(30,True),fill=col); y+=46; h=40*len(it)+16; d.rectangle((X0,y,X1,y+h),fill=(244,244,246))
    for t in range(0,101,25): d.line((X(t),y,X(t),y+h),fill=(210,210,214),width=2)
    for i,(v,n) in enumerate(it):
        a=y+28+40*i; x=X(v); d.ellipse((x-10,a-10,x+10,a+10),fill=col); right=x<900; w=d.textlength(n,font=F(27)); tx=x+20 if right else x-20-w; d.rectangle((tx-3,a-17,tx+w+3,a+17),fill=(244,244,246)); d.text((tx,a-17),n,font=F(27),fill=INK)
    return y+h+20
def axis(y,a,b):
    for t in range(0,101,25): s=str(t); w=d.textlength(s,font=F(27)); d.text((X(t)-w/2,y-10),s,font=F(27),fill=INK)
    d.text((X0,y+24),a,font=F(27),fill=GR); w=d.textlength(b,font=F(27)); d.text((X1-w,y+24),b,font=F(27),fill=GR); return y+84
big=("C/S all","k/t all","l/r all"); tw=[r for r in P if r["cfg"] in big and r["twin"]]; le=[r for r in P if r["cfg"] in big and not r["twin"] and r["open"]>=.15]
bk=[r for r in V if r["kind"]=="back" and r["text"]=="ZL" and r["sub"]=="all" and r["S"] is not None and set(r["pair"].replace("/","")) not in [set(x) for x in("CS","kt","pf","TK","PF","mg","lr")]]
mn={r["pair"]:r for r in V if r["kind"]=="main" and r["text"]=="ZL" and r["sub"]=="all"}; rs=[r for r in S if r["twin"] and r["text"]!="chirino"]
SN=lambda r:{"ſ":"long s","ꝛ":"round r"}
def rn(r): 
    a=r["pair"].replace("ſ","long s").replace("ꝛ","round r").replace("/"," / "); return a+", "+{"frederick":"German 1480s","salamanca":"Castilian","vienna":"German"}[r["text"]]
y=para("1. Does the rest of the word tell which of the two signs stands there? Each dot is a pair of signs. 0 = no help at all, 100 = tells it fully. Place, neighbor signs, page and scribe are already allowed for.",y)+14
y=strip(y,"One letter split in two by us, in three old books",[r["S"] for r in tw],GN)
y=named(y,"Real scribes who drew one letter two ways",[(r["S"],rn(r)) for r in sorted([r for r in rs if r["open"]>=.15],key=lambda r:r["S"])],GN)
y=strip(y,"Two different letters, in the same three books",[r["S"] for r in le],BL)
y=named(y,"The owner's Voynich pairs",[(mn[p]["S"],nm(p)) for p in("C/S","k/t","p/f","T/K","l/r","m/g","P/F")],OR)
y=strip(y,"All other Voynich pairs, such as o/a or d/k",[r["S"] for r in bk if r["open"]>=.15],PU)
y=axis(y,"like one letter","like two letters")
y=para("The owner's pairs sit where one letter should. But no Voynich pair at all sits where two letters should, and they can hardly all be one letter. So this scale alone cannot decide.",y,30,INK)+26
y=para("2. How much of the choice stays a coin toss after all clues, place and neighbors included? (Added after looking.)",y)+14
y=strip(y,"One letter split in two by us",[left(r) for r in tw],GN)
y=strip(y,"Two different letters, in the three books",[left(r) for r in P if r["cfg"] in big and not r["twin"]],BL)
y=named(y,"The owner's Voynich pairs",[(left(mn[p]),nm(p)) for p in("C/S","k/t","p/f","T/K","l/r","m/g","P/F")],OR)
y=strip(y,"All other Voynich pairs",[left(r) for r in bk],PU)
FK={(r["text"],r["pair"]):r for r in json.load(open(D+"/fakes.json"))}
y=named(y,"The same pairs in two Voynich look-alikes",[(left(FK[t,p]),nm(p)+", "+n) for t,n in(("selfcopy_1","nonsense made by copying"),("naibbe","cipher hiding Latin")) for p in("C/S","k/t")],INK)
y=axis(y,"fully fixed","pure coin toss")
y=para("Here ch/sh, k/t, p/f, cth/ckh and l/r stand apart: no other Voynich pair trades places so freely. That fits one letter in two shapes. But two look-alikes, one nonsense and one cipher, do the same. cph/cfh is too rare to count.",y,30,INK)+30
im.crop((0,0,W,y)).save(D+"/twins.png"); print(y)
