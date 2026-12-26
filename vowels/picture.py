import json; from PIL import Image,ImageDraw,ImageFont
F=lambda n,b=0:ImageFont.truetype("C:/Windows/Fonts/"+("segoeuib.ttf" if b else "segoeui.ttf"),n)
R=json.load(open("vowels/find.json")); W=1400; ink=(20,20,20); mut=(82,82,80); bg=(252,252,251); im=Image.new("RGB",(W,1900),bg); d=ImageDraw.Draw(im)
d.text((40,26),"Does having “vowels” prove a language?",font=F(54,1),fill=ink); d.text((40,106),"No. Ciphers and made-up words show a vowel-like group too.",font=F(32),fill=mut)
G=[("Real languages",["Latin herbal","Latin, Macer (verse)","Italian cookbook","Castilian herbal","German"],(42,120,214)),("Latin in cipher",["two or three signs per letter","letter = row sign + column sign","Naibbe (uses Voynich words)","changing key of 5","letter = random pair of signs","letters in ABC order","letters shuffled in the word"],(120,120,116)),("Made up, never saw the Voynich",["38 people's gibberish"]+[f"slot machine {k}" for k in(6,5,4,1,3,2)],(120,120,116)),("Built from Voynich words",["Timm and Schinner copier","skribe"],(120,120,116)),("The Voynich",["style A","style B"],(235,104,52))]
X=lambda v:560+max(0,v)/.9*760; y=170; d.text((560,y),"How strongly the group takes turns with the rest",font=F(28),fill=mut); y+=46
a,b=sorted(R[k]["alt"] for k in("style A","style B")); top=y
rows=[]
for g,ks,c in G:
    rows.append((y,g,None,c)); y+=48
    for k in ks: rows.append((y,k,R[k]["alt"],c)); y+=46
    y+=16
d.rectangle((X(a)-6,top,X(b)+6,y-10),fill=(253,232,220))
for yy,k,v,c in rows:
    if v is None: d.text((40,yy),k,font=F(32,1),fill=ink); continue
    d.text((70,yy+20),k,font=F(28),fill=ink,anchor="lm"); d.rounded_rectangle((560,yy+6,max(X(v),568),yy+34),4,fill=c); d.text((X(v)+14,yy+20),f"{max(0,100*v):.0f}%",font=F(28,1),fill=ink,anchor="lm")
for s in("Orange band = the Voynich. Three ciphers and one slot machine reach or pass it too.","In nearly every text the group holds 43 to 59% of the signs, so 45% means nothing special.","0% = letters in random order inside words. One run each; not attacked yet."): d.text((40,y+6),s,font=F(28),fill=mut); y+=40
im.crop((0,0,W,y+30)).save("vowels/vowels.png"); print(y)
