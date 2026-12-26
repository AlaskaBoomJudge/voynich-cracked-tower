from final import *
from PIL import Image,ImageDraw,ImageFont
F=lambda s,b=False:ImageFont.truetype("C:/Windows/Fonts/"+("arialbd.ttf" if b else "arial.ttf"),s)
W=1400; im=Image.new("RGB",(W,2600),"white"); d=ImageDraw.Draw(im); INK=(25,25,30); GR=(95,95,100); BL=(30,95,180); OR=(205,85,15); GN=(20,125,90); PU=(120,60,150)
y=36; d.text((50,y),"Same letter drawn two ways, or two letters?",font=F(50,True),fill=INK); y+=80
def para(t,y,f=32,c=GR):
    line=""
    for w in t.split():
        if d.textlength(line+" "+w,font=F(f))>W-100: d.text((50,y),line,font=F(f),fill=c); y+=f+10; line=w
        else: line=(line+" "+w).strip()
    d.text((50,y),line,font=F(f),fill=c); return y+f+10
rng=np.random.default_rng(1); X0,X1=70,1330; X=lambda v:X0+(X1-X0)*min(max(v,0),100)/100
def strip(y,title,vals,col,h=84):
    d.text((50,y),title,font=F(34,True),fill=col); y+=50; d.rectangle((X0,y,X1,y+h),fill=(244,244,246))
    for t in range(0,101,25): d.line((X(t),y,X(t),y+h),fill=(210,210,214),width=2)
    for v in vals: a=y+10+rng.random()*(h-20); x=X(v); d.ellipse((x-7,a-7,x+7,a+7),fill=col,outline="white")
    return y+h+20
def named(y,title,it,col):
    """labelled dots, each on its own line of a small table when crowded"""
    d.text((50,y),title,font=F(34,True),fill=col); y+=46; h=46*len(it)+16; d.rectangle((X0,y,X1,y+h),fill=(244,244,246))
    for t in range(0,101,25): d.line((X(t),y,X(t),y+h),fill=(210,210,214),width=2)
    for i,(v,n) in enumerate(it):
        a=y+30+46*i; x=X(v); d.ellipse((x-10,a-10,x+10,a+10),fill=col); right=x<900; w=d.textlength(n,font=F(31)); tx=x+20 if right else x-20-w; d.rectangle((tx-3,a-19,tx+w+3,a+19),fill=(244,244,246)); d.text((tx,a-19),n,font=F(31),fill=INK)
    return y+h+20
def axis(y,a,b):
    for t in range(0,101,25): s=str(t); w=d.textlength(s,font=F(31)); d.text((X(t)-w/2,y-10),s,font=F(31),fill=INK)
    d.text((X0,y+24),a,font=F(31),fill=GR); w=d.textlength(b,font=F(31)); d.text((X1-w,y+24),b,font=F(31),fill=GR); return y+96
big=("C/S all","k/t all","l/r all"); tw=[r for r in P if r["cfg"] in big and r["twin"]]; le=[r for r in P if r["cfg"] in big and not r["twin"] and r["open"]>=.15]
bk=[r for r in V if r["kind"]=="back" and r["text"]=="ZL" and r["sub"]=="all" and r["S"] is not None and set(r["pair"].replace("/","")) not in [set(x) for x in("CS","kt","pf","TK","PF","mg","lr")]]
mn={r["pair"]:r for r in V if r["kind"]=="main" and r["text"]=="ZL" and r["sub"]=="all"}; rs=[r for r in S if r["twin"] and r["text"]!="chirino"]
SN=lambda r:{"ſ":"long s","ꝛ":"round r"}
def rn(r): 
    a=r["pair"].replace("ſ","long s").replace("ꝛ","round r").replace("/"," / "); return a+", "+{"frederick":"German 1480s","salamanca":"Castilian","vienna":"German"}[r["text"]]

y=para("Hide the letter: _edy. Does the rest of the word tell you if it was ch or sh? 0 = no help. 100 = it always tells you. Each dot is a pair of letters.",y)+16
y=strip(y,"One letter that we split in two (old books)",[r["S"] for r in tw],GN,100)
y=strip(y,"Two different letters (same old books)",[r["S"] for r in le],BL,100)
y=named(y,"The Voynich pairs",[(mn[p]["S"],nm(p)) for p in("C/S","k/t","p/f","T/K","l/r")],OR)
y=named(y,"Two different letters, in made-up words",[(0.0,"t / k, words built from slots"),(0.0,"ch / sh, words built from slots"),(0.0,"e / i, each letter picked from the one before"),(0.0,"a / o, each letter picked from the one before")],INK)
y=axis(y,"like one letter","like two letters")+14
y=para("The Voynich pairs sit with the split letters. But so do truly different letters when the words are built by simple rules. So this cannot tell us which it is.",y,36,INK)+12
y=para("Left out: m/g and cph/cfh, too few to judge. Made-up rows: twins/attack/fakes.txt.",y,28)+20
im.crop((0,0,W,y)).save(D+"/twins.png"); print(y)
