import json,score
from score import *
from PIL import Image,ImageDraw,ImageFont
score.R.update(json.load(open("shorthand/run2.json")))
F=lambda s,b=0:ImageFont.truetype("C:/Windows/Fonts/"+("segoeuib.ttf" if b else "segoeui.ttf"),s)
m1=lambda n:med(n); m2=lambda p,n:med(n,CHOOSE,p)
ROWS=[("THE REAL THING",None),*[(f"Voynich scribe {i+1}, judged by the other two",("v",i)) for i in range(3)],
("REAL SHORTENED LATIN",None),("Vienna 4135, 15th century, real marks",v("S|Vienna 4135 (Latin, real marks)")),
("SHORTENED BY RULE (middle of 3 Latin works, 1 Italian)",None),("Not shortened",m1("Unshortened"))]+[(t,m1(n)) for t,n in (("Scribal marks, always used","Marks 100%"),("Endings cut, 4 letters kept","Cut to 4 letters"),("Endings cut, 2 letters kept","Cut to 2 letters"),("Middle cut, first and last letter kept","First + last"),("Vowels dropped","No vowels"),("One sign for each of 100 common words","100 word signs"),("Signs for 60 common syllables","60 syllable signs"),("Marks, but only 3 shapes for all","Marks, 3 shapes only"),("Marks + letter shapes by place","Marks + shapes by place"),("Marks + four free shapes per letter","Marks + 4 free shapes"),("Marks + 30 word signs + cuts (joint best)","Marks + 30 words + cuts"),("Everything at once","Everything at once"))]+[
("WITH NON-LATIN STEPS ADDED ON PURPOSE",None)]+[(t,m2(*n)) for t,n in (("100 word signs + 30% copied words",("X","100 word signs + 30% copied words")),("100 word signs + whole package*",("X","100 word signs + build-up, copy, join, edges")),("Endings cut to 3 + whole package*",("Y","Cut to 3 letters + package")))]+[
("NO MESSAGE AT ALL",None),("Self-copying program (middle of 3 runs)",np.median([v(f"F|Self-copying program|{i}") for i in(1,2,3)],0)),("Letter chain learned from scribe 3",v("F|Letter chain 3|3")),("Copy-and-change learned from scribe 2",v("F|Copy-and-change|2"))]
L=["surprise of the next sign","signs keep to own places","word length","spread of lengths","how many different words","words used once","ten commonest words","lookalike neighbours","identical neighbours","starts x ends in use","tie of start to end","rare word like a common","word end to next start","word pairs come back","same, join held","pairs two words apart","ending families","odd line starts","odd line ends","common words drift","signs drift"]
c=46; rh=40; x0=560; y0=350; W=x0+21*c+170; H=y0+len(ROWS)*rh+235; im=Image.new("RGB",(W,H),"white"); d=ImageDraw.Draw(im)
d.text((40,24),"Can shortened Latin look like the Voynich? Not closely",font=F(36,1),fill="black")
d.text((40,76),"One row = one way of writing. One column = one measured fact. Real Voynich scribes reach 13 to 16 of 21.",font=F(22),fill=(60,60,60))
INK=(22,70,120); MID=(188,208,228)
def cell(x,y,m,s):
    b=(x+3,y+3,x+c-4,y+rh-4); cx=x+c/2-.5; cy=y+rh/2-.5; up=s=="+"
    if m==2: d.rectangle(b,fill=INK)
    elif m==1:
        d.rectangle(b,fill=MID); q=6; d.polygon([(cx-q,cy+(q-1 if up else 1-q)),(cx+q,cy+(q-1 if up else 1-q)),(cx,cy-(q if up else -q))],fill=INK)
    elif m==0:
        d.rectangle(b,outline=(170,170,170)); q=11; d.polygon([(cx-q,cy+(q-1 if up else 1-q)),(cx+q,cy+(q-1 if up else 1-q)),(cx,cy-(q if up else -q))],fill=(200,72,10))
    else: d.text((cx-6,cy-14),"?",font=F(20),fill="black")
# legend
y=124
for i,(m,s,t) in enumerate(((2," ","inside the Voynich range"),(1,"+","near, too high"),(1,"-","near, too low"),(0,"+","outside, too high"),(0,"-","outside, too low"))):
    x=40+(0,320,540,750,990)[i]; cell(x,y,m,s); d.text((x+c+4,y+5),t,font=F(20),fill="black")
for j,t in enumerate(L): # slanted headings
    q=Image.new("RGBA",(300,34),(255,255,255,0)); ImageDraw.Draw(q).text((0,0),t,font=F(21),fill=(0,0,0,255)); q=q.rotate(38,expand=True,resample=Image.BICUBIC); im.paste(q,(x0+j*c+8,y0-q.height+4),q)
d.text((x0+21*c+14,y0-32),"inside",font=F(20,1),fill="black")
y=y0; sec=""
for n,x in ROWS:
    if x is None: sec=n; d.text((40,y+9),n,font=F(20,1),fill=(90,90,90)); d.line((40,y+rh-3,x0+21*c+90,y+rh-3),fill=(200,200,200)); y+=rh; continue
    ex=None
    if isinstance(x,tuple): ex=x[1]; x=np.nanmean(VO[ex],0)
    m=mark(x,ex); s=side(x,ex); d.text((52,y+6),n,font=F(21),fill="black")
    grey=sec.startswith("SHORTENED") or n.startswith("100 word signs + 30%")
    for j in range(21):
        if grey and j in(17,18): d.rectangle((x0+j*c+3,y+3,x0+j*c+c-4,y+rh-4),fill=(225,225,225)); d.line((x0+j*c+16,y+rh/2,x0+j*c+c-18,y+rh/2),fill=(130,130,130),width=2)
        else: cell(x0+j*c,y,int(m[j]),s[j])
    d.text((x0+21*c+18,y+5),f"{(m==2).sum()} of 21",font=F(21,1),fill="black"); y+=rh
for i,t in enumerate(("*Package = each sign drawn as two strokes, 30% of words copied and changed from just before, a joining rule between words, odd signs at both line edges.",
"These steps were put in to imitate the Voynich, so passes there show what has to be added. They are not evidence.",
"Grey = cannot be judged: these books were poured into Voynich lines, so they have no line edges of their own. Vienna 4135 does.",
"The letter chain and copy-and-change rows were built from the Voynich itself, so they had a head start. The self-copying program was designed to imitate it.",
"Each scribe is judged by the other two, everything else by all three. Two samples of 5,000 words per text. All 44 recipes: shorthand/score_main.txt.")): d.text((40,y+16+i*32),t,font=F(20),fill=(60,60,60))
im.save("shorthand/facts.png"); print(im.size)
