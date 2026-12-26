from PIL import Image,ImageDraw,ImageFont
F=lambda n,b=0:ImageFont.truetype("C:/Windows/Fonts/"+("segoeuib.ttf" if b else "segoeui.ttf"),n); W=1400; im=Image.new("RGB",(W,1500),(252,252,251)); d=ImageDraw.Draw(im); ink,mut=(20,20,20),(82,82,80)
d.text((40,26),"Do neighboring word endings match?",font=F(54,1),fill=ink); d.text((40,104),"Grammar makes endings go together, as in herba viridis (green plant).",font=F(30),fill=mut); y=180
for g,c,R in(("Real languages",(42,120,214),(("Castilian",221),("Italian",146),("Latin herbal",139),("Latin medicine",111),("German",73),("Latin verse",63))),("The Voynich",(235,104,52),(("whole book",14),)),("Fakes",(140,140,136),(("skribe",13),("Timm copier",6))),("Real Latin hidden in a cipher",(120,80,170),(("Naibbe",6),))):
    d.text((40,y),g,font=F(32,1),fill=ink); y+=48
    for n,v in R: d.text((70,y+20),n,font=F(30),fill=ink,anchor="lm"); d.rounded_rectangle((400,y+4,400+v*3.9,y+36),4,fill=c); d.text((414+v*3.9,y+20),str(v),font=F(30,1),fill=ink,anchor="lm"); y+=48
    y+=18
for s in("How much one ending helps guess a different ending on the next word","(thousandths of a bit; 0 = no help). Checked on pages not used for learning.","The cipher row shows that a low score does not rule out a hidden text."): d.text((40,y),s,font=F(28),fill=mut); y+=40
im.crop((0,0,W,y+24)).save("endings/endings.png")
