"""copying/scorecard.png: tests as rows, page groups as columns; shape, letter and shade all say the same thing."""
from score import *
# After the attack: the chain column now uses the chain that saw ONE sheet, like the program (attack/ablate.txt); the o/qo row is left out (it cannot judge taking turns).
KEYS=[k for k in KEYS if k!="o_qo"]
def one():
    L=open(HERE/"attack"/"ablate.txt",encoding="utf8").read().splitlines(); i=[n for n,l in enumerate(L) if l.startswith(" "*20) and "chain, model" in l][0]; o={}
    for l in L[i+1:]:
        if l.strip() and "drop_first" not in l[:12]: o[l[:20].strip()]=(0,0,0,0,float(l[20:].split()[14]))
        elif l.strip(): o["drop_first"]=(0,0,0,0,-0.1)
    o.pop("o_qo",None); return o
from PIL import Image,ImageDraw,ImageFont
Fo=lambda n,b=0:ImageFont.truetype("C:/Windows/Fonts/"+("segoeuib.ttf" if b else "segoeui.ttf"),n)
H=load("home")["cols"]; G={g:load(f"groups_his_{g}") for g in("bath","s2plants","stars","jars")}; R={g:load(f"groups_refit_{g}") for g in("bath","s2plants","stars")}
COL=[("Book, other half",H["book's other half"]),("The program",H["program"]),("Letter chain",one()),None,
("Bathing",G["bath"]["his, all other"]),("Plants,\nscribe 2",G["s2plants"]["his, all other"]),("Star\nlist",G["stars"]["his, all other"]),("Jars",G["jars"]["his, all other"]),None,
("Bathing",R["bath"]["refitted"]),("Plants,\nscribe 2",R["s2plants"]["refitted"]),("Star\nlist",R["stars"]["refitted"])]
ROW=[("Words close together",["near2_5","near6_20","two_apart","next_line","open_changes","rare_page"]),("Stock of words",["growth","cover_half","valid_once","drop_in"]),("Which word follows which",["join_kind","middles","loop_l"]),("Line starts",["second_sign","bare_bench","drop_first"]),("Program has no rule for:",["page_turn","top_pf","above","order"])]
NM=dict(near2_5="Words 2 to 5 apart are alike",near6_20="Words 6 to 20 apart are alike",two_apart="Two apart in a line alike",next_line="Next line is the most alike",open_changes="Start changes, rest stays",rare_page="Rare words keep to one page",growth="New words keep coming",cover_half="Words that make half the text",valid_once="Once-only words look usual",drop_in="Rare words minus first sign",join_kind="Same signs meet at spaces",middles="Tie between word middles",loop_l="t rare after l",second_sign="Second sign of the first word",bare_bench="Few plain ch, sh words",drop_first="First words minus first sign",page_turn="Spelling jumps at the page turn",top_pf="p, f all along the top line",above="Avoids first sign of line above",o_qo="o and qo take turns",order="Order of first signs")
W=1110; X0=446; cw=61; gap=17; rh=58; ink=(20,20,20); mut=(90,90,88); im=Image.new("RGB",(W,2500),(252,252,251)); d=ImageDraw.Draw(im)
d.text((40,28),"Can a copying program write\nlike the Voynich?",font=Fo(46,1),fill=ink)
d.multiline_text((40,158),"Andrey Markelov's program (2026) matches all 19 features he chose\nfor scribe 1's plant pages. Here are 20 others he did not fit.",font=Fo(28),fill=mut)
TELL=[k for k in KEYS if max(abs(H['letter chain'][k][4]),abs(H['shuffled'][k][4]))>=3]
def up(x,yb,t,b):
    f=Fo(28,b); w=int(f.getlength(t))+6; q=Image.new('RGB',(w,40),(226,235,248) if b else (252,252,251)); ImageDraw.Draw(q).text((2,0),t,font=f,fill=ink); q=q.rotate(90,expand=True); im.paste(q,(int(x-20),yb-w))
def mark(cx,cy,z,r=20):
    a=abs(z)
    if a<2: d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(32,96,190)); d.line([(cx-9,cy+1),(cx-3,cy+8),(cx+10,cy-8)],fill="white",width=5,joint="curve")
    elif a<3: d.rounded_rectangle((cx-r+1,cy-r+1,cx+r-1,cy+r-1),6,outline=(150,110,0),width=4,fill=(255,240,196)); d.line([(cx-10,cy),(cx+10,cy)],fill=(110,80,0),width=5)
    else: d.polygon([(cx,cy-r-4),(cx+r+4,cy),(cx,cy+r+4),(cx-r-4,cy)],fill=(190,50,30)); d.line([(cx-7,cy-7),(cx+7,cy+7)],fill="white",width=5); d.line([(cx-7,cy+7),(cx+7,cy-7)],fill="white",width=5)
y=262
for x,z,t in((60,0,"match"),(230,2.5,"near"),(385,5,"miss")): mark(x,y+4,z); d.text((x+34,y-14),t,font=Fo(28),fill=ink)
xs=[];x=X0+cw//2
for c in COL:
    if c is None: x+=gap; xs.append(None); continue
    xs.append(x); x+=cw
heads=[(0,2,"Scribe 1\nplants"),(4,7,"Other pages,\nhis settings"),(9,11,"Other pages,\nrefitted")]
for a,b,t in heads:
    d.multiline_text(((xs[a]+xs[b])/2,312),t,font=Fo(27,1),fill=ink,anchor="ma",align="center"); d.line((xs[a]-cw/2+6,390,xs[b]+cw/2-6,390),fill=mut,width=2)
y=616; d.rectangle((xs[1]-cw/2+2,400,xs[1]+cw/2-2,y+rh*20+44*5+122),fill=(226,235,248))
for c,x in zip(COL,xs):
    if c: up(x,604,c[0].replace("\n"," "),c is COL[1])
for t,K in ROW:
    d.text((40,y+4),t,font=Fo(26,1),fill=ink); y+=44
    for k in K:
        d.line((40,y,W-30,y),fill=(226,226,222),width=1); d.text((40,y+11),NM[k],font=Fo(27),fill=ink)
        for c,x in zip(COL,xs):
            if c is None: continue
            if k in c[1]: mark(x,y+rh/2,c[1][k][4])
            else: d.ellipse((x-4,y+rh/2-4,x+4,y+rh/2+4),fill=mut)
        y+=rh
d.line((40,y+4,W-30,y+4),fill=ink,width=2); d.text((40,y+20),"Matches out of 20",font=Fo(27,1),fill=ink)
for c,x in zip(COL,xs):
    if c: d.text((x,y+20),str(sum(abs(c[1][k][4])<2 for k in KEYS if k in c[1])),font=Fo(30,1),fill=ink,anchor="ma")
d.text((40,y+62),"His own 19",font=Fo(27),fill=ink)
for c,x in zip(COL,xs):
    if c: d.text((x,y+62),str(sum(abs(v[4])<2 for k,v in c[1].items() if k not in KEYS and k!="o_qo")),font=Fo(30),fill=ink,anchor="ma")
y+=128
for t in ("A big miss, found later: 75% of the program's lines start with y, d, s or t.","In the book's test pages it is 36%.","The program and the letter chain each learned from one real sheet.","Match: within 2 error widths (his own rule). Near: 2 to 3. Miss: 3 or more.","Jars, scribe 2 plants and the last three columns rest on little text,","so a match there proves less.","This says nothing about whether the book has meaning."): d.text((40,y),t,font=Fo(26),fill=mut); y+=38
im.crop((0,0,W,y+24)).save(HERE/"scorecard.png")

