import sys; sys.path.insert(0,"pixels")
from dig import PG,meta
from collections import Counter
from PIL import Image,ImageDraw,ImageFont
F=lambda n,b=0:ImageFont.truetype("C:/Windows/Fonts/segoeui%s.ttf"%("b" if b else ""),n)
COL=dict(y=(57,135,229),d=(230,120,40),s=(60,175,110),t=(215,85,130),o=(235,190,60),p=(150,115,225)); NO=(70,70,76)
P=[]
for n,L in PG:
    if (meta.get(n) or {}).get("H") not in("1","2","3"): continue
    c=[]
    for l,t,e in L:
        if t or not l or "?" in l[0]: continue
        w=l[0]
        if w[0] in "CS" and len(w)>1: c.append("")
        elif len(w)>2 and w[0] in COL and w[1] in "CS": c.append(w[0])
    if c: P.append((n,c))
cnt=Counter(x for n,c in P for x in c); N=sum(cnt.values()); print(len(P),N,cnt,max(len(c) for n,c in P))
W=1500; per=36; q=(W-80)/per; rows=[P[i:i+per] for i in range(0,len(P),per)]; hs=[max(len(c) for n,c in r)*q+70 for r in rows]; H=int(330+sum(hs)+110); im=Image.new("RGB",(W,H),(18,18,20)); d=ImageDraw.Draw(im); g=(200,200,205)
d.text((40,20),"The extra letter at line starts",font=F(60,1),fill="white")
d.text((40,102),"One column per page, in book order. Each square is a line whose first word is built\non ch or sh. A color means one more letter stands in front.",font=F(32),fill=g)
x=40
for k,t in [(k,k) for k in sorted(COL,key=lambda k:-cnt[k])]+[("","none")]:
    d.rounded_rectangle((x,212,x+44,256),6,fill=COL.get(k,NO)); d.text((x+22,232),k,font=F(32,1),fill=(15,15,18),anchor="mm"); s=(t+" " if not k else "")+f"{100*cnt[k]/N:.0f}%"; d.text((x+54,212),s,font=F(30),fill="white"); x+=54+d.textlength(s,font=F(30))+38
y=300
for r,h in zip(rows,hs):
    for i,(n,c) in enumerate(r):
        for j,k in enumerate(c):
            a,b=40+i*q,y+j*q; d.rounded_rectangle((a+1,b+1,a+q-2,b+q-2),5,fill=COL.get(k,NO)); 
            if k: d.text((a+q/2,b+q/2-2),k,font=F(26,1),fill=(15,15,18),anchor="mm")
    b=y+h-62; d.text((40,b),r[0][0],font=F(28),fill=g); d.text((40+len(r)*q,b),r[-1][0],font=F(28),fill=g,anchor="ra"); y+=h
d.text((40,H-92),"Other lines are left out, so stacked squares are not always neighboring lines.",font=F(30),fill="white"); d.text((40,H-50),"Scribes 1 to 3, no paragraph openings. Added letter or picked word? Not known.",font=F(27),fill=g)
im.save("choice/starts.png")
