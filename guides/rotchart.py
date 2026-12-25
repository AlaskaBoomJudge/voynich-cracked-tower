import re
from PIL import Image,ImageDraw,ImageFont
F=lambda n,b=0:ImageFont.truetype("C:/Windows/Fonts/"+("seguisb.ttf" if b else "segoeui.ttf"),n)
R={}
for l in open("rotate.txt",encoding="utf-8"):
    m=re.match(r"(.+?)\s+0\.\d+ \| 0\.\d+ \| ([+-][\d.]+) ",l)
    if m: R[m[1]]=float(m[2])
grp=[("Real languages",["Italian gospels","Spanish gospels","Hungarian gospels","Korean gospels","German gospels","Columella (Latin farming)","English gospels","Latin gospels","Turkish gospels","Livy (Latin history)"],"#9c9c9c"),("Voynich",["Voynich ZL scribe 1","Voynich ZL 23","Voynich IT 23"],"#257de0"),("Damaged or made-up text",["self-copying 2","seam book 2","self-copying 1","Columella, 2 spellings","Naibbe cipher","Columella, words shuffled","seam book 3","seam book 1","Voynich, words shuffled"],"#9c9c9c")]
NM={"Voynich ZL scribe 1":"Voynich, scribe 1","Voynich ZL 23":"Voynich, scribes 2 and 3","Voynich IT 23":"Same, second transcription","self-copying 1":"Self-copying program 1","self-copying 2":"Self-copying program 2","seam book 1":"Scrambled Voynich 1","seam book 2":"Scrambled Voynich 2","seam book 3":"Scrambled Voynich 3","Columella, 2 spellings":"Latin with two spellings","Columella, words shuffled":"Latin, words shuffled","Naibbe cipher":"Naibbe cipher (Latin)","Columella (Latin farming)":"Latin farming book","Livy (Latin history)":"Latin history book"}
W,H=1500,1560; im=Image.new("RGB",(W,H),"#ffffff"); d=ImageDraw.Draw(im); INK="#191919";SEC="#666666"
d.text((60,36),"Rotated onto languages, the Voynich fits like its look-alikes",font=F(46,1),fill=INK)
d.text((60,112),"How much better each word map fits real languages than a shapeless blob does,",font=F(30),fill=SEC); d.text((60,150),"after the best rotation onto eight guide languages. Further right is a better fit.",font=F(30),fill=SEC)
x0,x1=560,1420; X=lambda v:x0+v/.05*(x1-x0); y=230; top=y; bot=H-150
for v in(0,.01,.02,.03,.04,.05): d.line((X(v),top,X(v),bot),fill="#e3e3e3",width=2); t="same as blob" if v==0 else f"+{v:.2f}"; d.text((X(v)-d.textlength(t,font=F(26))/2,bot+12),t,font=F(26),fill=SEC)
for g,ks,c in grp:
    d.text((60,y),g,font=F(30,1),fill=INK); y+=46
    for k in sorted(ks,key=lambda k:-R[k]): t=NM.get(k,k); d.text((90,y-2),t,font=F(28),fill=INK); d.ellipse((X(R[k])-11,y+8,X(R[k])+11,y+30),fill=c); y+=42
    y+=20
d.text((60,H-70),"Average over the guides. 120 commonest words, about 20,000 words of text. One run can be off by about 0.005.",font=F(26),fill=SEC); print(y,bot,len(R)); im.save("figures/rotation_fit.png")
