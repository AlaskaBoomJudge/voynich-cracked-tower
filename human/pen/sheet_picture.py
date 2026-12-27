from PIL import Image,ImageDraw,ImageFont
F=lambda s,b=False:ImageFont.truetype("C:/Windows/Fonts/"+("segoeuib.ttf" if b else "segoeui.ttf"),s)
im=Image.new("RGB",(1500,900),"#fcfcfb"); d=ImageDraw.Draw(im); ink="#0b0b0b"; mut="#52514e"
d.text((50,30),"Two leaves of one folded sheet share a pen angle",font=F(36,True),fill=ink)
d.text((50,82),"Average difference in pen angle between two leaves. Shorter bar = more alike. Written words only.",font=F(22),fill=mut)
# folded sheet drawing
def sheet(x,y,c1,c2,cap,sub):
    d.polygon([(x,y),(x+95,y+22),(x+95,y+172),(x,y+150)],fill=c1,outline=ink); d.polygon([(x+190,y),(x+95,y+22),(x+95,y+172),(x+190,y+150)],fill=c2,outline=ink); d.text((x+240,y+48),cap,font=F(26,True),fill=ink); d.text((x+240,y+86),sub,font=F(20),fill=mut)
rows=[("Same folded sheet","often far apart in the bound book",3.40,"#2a78d6","#2a78d6"),("Other sheets, same section of the book","same quire, same handwriting label",7.10,"#2a78d6","#d9d8d3"),("The very next leaf, on another sheet","neighbors in the bound book",8.09,"#2a78d6","#d9d8d3")]
for i,(a,b,v,c1,c2) in enumerate(rows):
    y=150+i*215; sheet(60,y,c1,c2,a,b); X=790; w=v*68; d.rounded_rectangle((X,y+55,X+w,y+105),6,fill="#2a78d6" if i==0 else "#8a8984"); d.rectangle((X,y+55,X+8,y+105),fill="#2a78d6" if i==0 else "#8a8984"); d.text((X+w+14,y+60),f"{v:.1f}°",font=F(28,True),fill=ink)
d.line((790,150,790,760),fill="#c9c8c3",width=2)
d.text((50,810),"39 pairs of leaves. Shuffling the sheets never matched this gap in 4,000 tries.",font=F(20),fill=mut); d.text((50,842),"It fits sheets written loose, one at a time. A shared piece of skin might also play a part.",font=F(20),fill=mut); im.save("human/pen/folded_sheet.png")
