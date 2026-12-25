"""battle/round1.png: the winner board by kind of test"""
from report import *; from ring import C1,CT,C2
from PIL import Image,ImageDraw,ImageFont
Fo=lambda n,b=0:ImageFont.truetype("C:/Windows/Fonts/"+("segoeuib.ttf" if b else "segoeui.ttf"),n)
W=1480; ink=(20,20,20); mut=(82,82,80); bg=(252,252,251); im=Image.new("RGB",(W,2200),bg); d=ImageDraw.Draw(im); X0=440; cw=118; tw=150; K7=list(range(1,8)); K5=K7[:5]; rh=64
H=["Signs in\nwords","Stock of\nwords","Close\nwords\nalike","Joins at\nspaces","Line\nstarts,\nends","Para-\ngraph\ntops","Page to\npage"]
SH={"Markelov":"Markelov's copier","Markelov + repairs (our change)":"Markelov, repaired by us","Big wheel":"Big wheel (ours)","Stream + position":"Sign stream (ours)","Echo wheel":"Echo wheel (ours)","Drift wheel":"Drift wheel (ours)","Letter chain":"Letter chain","Shuffled words":"Shuffled real words","REAL other half":"Real book, other half","CONTROL photocopier":"Reprints real pages","CONTROL line thief":"Deals out real lines","Self-citation text":"Self-citation (remake)","Naibbe cipher text":"Naibbe cipher"}
def col(v): # one hue, light to dark
    t=max(0,min(1,v/100)); a,b=(233,240,250),(16,72,150); return tuple(int(x+(y-x)*t) for x,y in zip(a,b))
def row(y,n,kinds,place="",gray=False,note=None):
    d.text((40,y+rh/2),place,font=Fo(30,1),fill=ink,anchor="lm"); d.text((84,y+rh/2),SH[n],font=Fo(29,place in("1","1=")),fill=mut if gray else ink,anchor="lm")
    for i in K7:
        x=X0+(i-1)*cw
        if i in kinds:
            v=np.mean([Q[r][n]["kinds"][str(i)] for r in RS]); c=col(v); c=tuple([int(sum(c)/3)]*3) if gray else c; d.rounded_rectangle((x+3,y+4,x+cw-3,y+rh-4),6,fill=c); d.text((x+cw/2,y+rh/2),f"{v:.0f}",font=Fo(30,1),fill="white" if sum(c)<390 else ink,anchor="mm")
        else: d.text((x+cw/2,y+rh/2),"-",font=Fo(30),fill=mut,anchor="mm")
    x=X0+7*cw+tw/2+8
    if note: d.text((x,y+rh/2),note,font=Fo(32,1),fill=(180,40,25),anchor="mm")
    else: d.text((x,y+rh/2),f"{tot(n,RS,kinds):.0f}",font=Fo(40,1),fill=ink,anchor="mm")
def head(y,t): d.text((40,y),t,font=Fo(30,1),fill=ink); return y+48
R=rank(C1,RS,K7); y=30
top=[R[0]]+[n for n in R[1:] if ahead(R[0],n,RS,K7)[0]<.95]; print("tied with the leader:",top)
d.text((40,y),"Battle of the fakes, round one",font=Fo(54,1),fill=ink); y+=78
TITLE=sys.argv[1:] or ["(title lines)"]
for t in TITLE: d.text((40,y),t,font=Fo(30),fill=mut); y+=42
y+=16
for i,h in enumerate(H): d.multiline_text((X0+i*cw+cw/2,y+108),h,font=Fo(27),fill=ink,anchor="md",align="center",spacing=2)
d.text((X0+7*cw+tw/2+8,y+108),"Score",font=Fo(30,1),fill=ink,anchor="md"); y+=120
row(y,"REAL other half",K7); y+=rh+18; y=head(y,"Programs that learned from real sheets")
for i,n in enumerate(R): row(y,n,K7,"1=" if n in top and len(top)>1 else str(i+1)); y+=rh
y+=20; y=head(y,"Cheaters, thrown out by the copying check")
for n in CT: row(y,n,K7,gray=True,note="OUT"); y+=rh
y+=20; y=head(y,"Finished texts, judged on five kinds only, not ranked with the others")
for n in rank(C2,RS,K5): row(y,n,K5); y+=rh
y+=24
for t in ("100 = off by no more than two real halves of the book usually are. 0 = far off.","Average of four matches on unseen sheets: plant pages and star list, each both ways.","1= means the test cannot separate these two. Places 3 to 7 are not firmly settled either.","22 of the 34 tests, and four of the fakes, are ours. Markelov’s words come from one","real sheet, ours from all learning sheets. On his own 12 measures he wins, 84 to 72.","The best outside rivals have not played yet. This says nothing about meaning."): d.text((40,y),t,font=Fo(28),fill=mut); y+=40
im.crop((0,0,W,y+24)).save(B/"round1.png")
