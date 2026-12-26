from PIL import Image,ImageDraw,ImageFont
F=lambda s,b=0:ImageFont.truetype("C:/Windows/Fonts/"+("segoeuib.ttf" if b else "segoeui.ttf"),s); I=Image.new("RGB",(1400,1180),"#fcfcfb"); d=ImageDraw.Draw(I); T="#0b0b0b"; S="#52514e"
d.text((50,30),"How close can simple rules get to the real pages?",font=F(42,1),fill=T); d.text((50,90),"Score on 34 habits of the real text. Real unseen pages get 96.",font=F(26),fill=S)
for i,(n,v,c) in enumerate((("Real pages",96,"#8a8984"),("Kestrel (Astra's program)",88.7,"#c3c2b7"),("The skribe",84.1,"#c3c2b7"),("Simple rules, new",77.3,"#2a78d6"),("Our best wheel",67,"#c3c2b7"),("Jackdaw, by the rules",65.8,"#c3c2b7"))):
    y=145+i*62; d.text((50,y+4),n,font=F(27,c=="#2a78d6"),fill=T); d.rounded_rectangle((430,y,430+v*8,y+42),4,fill=c); d.text((442+v*8,y+2),f"{v:.0f}",font=F(27,1),fill=T)
d.text((50,560),"Take one rule away: how many points are lost?",font=F(34,1),fill=T)
for i,(n,v) in enumerate((("Special first words of paragraphs, p and f on top",14.5),("Own lists for the first and last word of a line",14.4),("Pick a word that joins well with the one before",4.6),("Keep rare word parts in the lists",4.3),("A small stack of cards for each page",2.6),("Look back and change a word on the page",1.8))):
    y=625+i*72; d.text((50,y+3),n,font=F(25),fill=T); d.rounded_rectangle((720,y,720+v*36,y+42),4,fill="#eb6834"); d.text((732+v*36,y+2),f"{v:.0f}",font=F(27,1),fill=T)
d.text((50,1085),"Knowing where you are on the page matters most. Still, a trained detective",font=F(25),fill=S); d.text((50,1118),"tells these pages from real ones 95% of the time.",font=F(25),fill=S); I.save("pen/pen.png")
