"""battle/round2/round2.png from board.json"""
import json; from pathlib import Path; from PIL import Image,ImageDraw,ImageFont
H=Path(__file__).resolve().parent; D=json.load(open(H/"board.json"))
Fo=lambda n,b=0:ImageFont.truetype("C:/Windows/Fonts/"+("segoeuib.ttf" if b else "segoeui.ttf"),n)
W=1400; ink=(20,20,20); mut=(82,82,80); bg=(252,252,251); im=Image.new("RGB",(W,3000),bg); d=ImageDraw.Draw(im); BL=(16,72,150); LT=(225,234,247); X=[470,790,1090]; CW=280; rh=60
N={"skribe":"Skribe (Quadrada)","drift":"Drift wheel (ours)","echo":"Echo wheel (ours)","big":"Big wheel (ours)","stream":"Sign stream (ours)","e3":"E3 (Beyer)","markelov":"Copier (Markelov)","markelov_rep":"Copier, repaired by us","chain":"Letter chain","syll":"Syllables (SachekDenis)","shuffled":"Shuffled real words"}
def t(x,y,s,n=28,b=0,f=ink,a="la"):
    assert n>=26; d.text((x,y),s,font=Fo(n,b),fill=f,anchor=a); q=d.textbbox((x,y),s,font=Fo(n,b),anchor=a); assert q[0]>=0 and q[2]<=W-20,(s,q); return q
y=30; t(40,y,"Battle of the fakes, round two",54,1); y+=78
t(40,y,"The skribe wins our checklist clearly. The other two boards are too close",30); y+=40; t(40,y,"to call. And the detective still spots every fake most of the time.",30); y+=66
for x,h,s in zip(X,(("Checklist","34 tests"),("Other people's","tests"),("Detective","picks the real page")),("100 = like the book","average place, 1 = best","50% = cannot tell")): 
    for k,q in enumerate(h): t(x+CW/2-14,y+k*36,q,30,1,a="ma")
    t(x+CW/2-14,y+76,s,26,0,mut,"ma")
y+=122
def cell(x,y,txt,share,win=False,gray=False):
    d.text((x+84,y+rh/2),txt,font=Fo(30,1),fill=mut if gray else ink,anchor="rm"); x+=98; w=CW-28-98; d.rounded_rectangle((x,y+12,x+w,y+rh-12),6,fill=(232,232,230) if gray else LT); k=max(0,min(1,share))
    if k>.03: d.rounded_rectangle((x,y+12,x+max(12,w*k),y+rh-12),6,fill=(120,120,120) if gray else BL if win else (120,160,215))
def row(y,name,a,b,c,win=(0,0,0),gray=False):
    d.text((40,y+rh/2),name,font=Fo(30,1 if any(win) else 0),fill=mut if gray else ink,anchor="lm"); assert d.textlength(name,font=Fo(30,1))<X[0]-50
    cell(X[0],y,f"{a:.0f}",a/100,win[0],gray)
    if b is None: d.text((X[1]+84,y+rh/2),"-",font=Fo(30),fill=mut,anchor="rm")
    else: cell(X[1],y,f"{b:.1f}",(11.5-b)/10.5,win[1],gray)
    cell(X[2],y,f"{c:.0f}%",(100-c)/60,win[2],gray)
row(y,"Real book, other half",D["j1"]["REAL"],None,D["det"]["REAL"],gray=True); y+=rh+10; d.line((40,y,W-40,y),fill=(200,200,198),width=2); y+=10
for i in D["o1"]: row(y,N[i],D["j1"][i],D["rank"][i],D["det"][i],(i=="skribe",i in("big","drift","stream","skribe"),i in("drift","skribe"))); y+=rh
y+=16
for s in ("Longer bar = better fake. Dark blue = first, or too close to first to call.","Average of four matches; no program had learned words from the judged sheets.","Most of the skribe's checklist lead comes from paragraph tops.","The detective's numbers hold for this deal of sheets only: in other deals the","real half got 8 to 84%. But fakes were always caught more often than real pages."): t(40,y,s,28,0,mut); y+=38
y+=30; d.line((40,y,W-40,y),fill=(200,200,198),width=2); y+=22; t(40,y,"What all 11 ranked fakes still get wrong",44,1); y+=70
XB,XF=820,1110; t(XB,y,"The book",30,1); t(XF,y,"All 11 fakes",30,1); y+=46
for a,s,b,c in (("A paragraph's first word is long","length against other words","1.4 times","1.0 to 1.2 times"),("Lower lines rarely end in a word with p","share with p, star list","0.3 to 1.6%","2.8 to 5.9%"),("Second word of a line starts with sh","star list; inner words: 8%","17%","5 to 11%"),("Second word of a line avoids t","star list; inner words: 13 to 16%","5 to 7%","13 to 19%"),("Words two apart look alike","star list, above chance","10 to 13%","0 to 4%")):
    if a: t(40,y,a,30,1); y+=38
    t(40,y,s,28,0,mut); yy=y-(19 if a else 0); t(XB,yy,b,32,1,BL); t(XF,yy,c,32); y+=54
y+=6
for s in ("Found after our first, strict search came back empty, so treat them as leads. The","long first word and the sh habit also show on scribe 2's pages, outside the battle.","Next line alike, page-to-page change: some fakes come close, none in all four matches.","A good fake shows that habits can be copied. It does not show the book is meaningless."): t(40,y,s,28,0,mut); y+=38
im.crop((0,0,W,y+24)).save(H/"round2.png"); print(im.size,y)
