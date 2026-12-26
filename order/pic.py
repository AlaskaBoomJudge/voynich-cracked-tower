from PIL import Image,ImageDraw,ImageFont
F=lambda s,b=0:ImageFont.truetype("C:/Windows/Fonts/"+("segoeuib.ttf" if b else "segoeui.ttf"),s); I=Image.new("RGB",(1500,1130),"#fcfcfb"); d=ImageDraw.Draw(I); T="#0b0b0b"; S="#52514e"
d.text((50,34),"Can the words tell us the page order?",font=F(42,1),fill=T); d.text((50,94),"Each box is one folded sheet. Neighbors have the most similar spelling.",font=F(26),fill=S)
def row(y,t,a,c,note):
    d.text((50,y),t,font=F(28,1),fill=T)
    for i,x in enumerate(a):
        X=50+i*175; d.rounded_rectangle((X,y+46,X+155,y+106),8,fill=c,outline="#fcfcfb"); w=d.textlength(x,font=F(26,1)); d.text((X+77-w/2,y+58),x,font=F(26,1),fill="#ffffff")
    d.text((1115,y+46),note,font=F(23),fill=S)
row(160,"Star section, as bound",["103|116","104|115","105|114","106|113","107|112","108|111"],"#8a8984","outer sheet to\ninner sheet")
row(290,"Star section, sorted by us",["103|116","108|111","107|112","106|113","104|115","105|114"],"#2a78d6","same order as Layfield\nand Davis (2026), reversed")
row(440,"Bathing section, as bound",["75|84","76|83","77|82","78|81","79|80"],"#8a8984","outer sheet to inner sheet")
row(570,"Bathing section, sorted by us",["76|83","77|82","79|80","75|84","78|81"],"#2a78d6","same as Layfield and\nDavis's second choice")
d.text((50,735),"But how far can we trust it? Same method on normal books with a known order",font=F(30,1),fill=T); d.text((50,776),"How many true neighbors the method finds (light: by pure luck)",font=F(24),fill=S)
for k,(n,v,c) in enumerate((("Shaped like the star section",67,33),("Shaped like the bathing section",62,40),("Copied text with no meaning, star shape",30,33))):
    y=830+k*78; d.text((50,y+4),n,font=F(25),fill=T); X=560; d.rounded_rectangle((X,y,X+v*7,y+24),4,fill="#2a78d6"); d.rounded_rectangle((X,y+28,X+c*7,y+44),4,fill="#c3c2b7"); d.text((X+v*7+12,y-6),f"{v}%",font=F(25,1),fill=T)
d.text((50,1072),"Good for finding likely neighbors. Not good enough to give the book's true order.",font=F(26,1),fill=T); I.save("order/order.png")
